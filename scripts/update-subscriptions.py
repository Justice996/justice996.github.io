"""发布前更新公开 RSS 的文章索引，源不可用时保留已有条目。"""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from translate_titles import translate_titles


INDEX = Path(__file__).resolve().parents[1] / "docs/.vuepress/subscriptions.json"
BEIJING = timezone(timedelta(hours=8))


class DigestLinks(HTMLParser):
    """安妮薇看看的每期都指向首页，正文的标题和「随便看看」列表才有独立链接。"""

    def __init__(self):
        super().__init__()
        self.links = []
        self.container = None
        self.href = None

    def handle_starttag(self, tag, attrs):
        if tag in ("h2", "li"):
            self.container = tag
        elif self.container and tag == "a":
            self.href = dict(attrs).get("href")
            self.text = []

    def handle_data(self, data):
        if self.href:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            self.links.append(("".join(self.text).strip(), self.href.strip()))
            self.href = None
        if tag == self.container:
            self.container = self.href = None


def published_date(value):
    try:
        date = datetime.fromisoformat(value.strip())
    except ValueError:
        date = parsedate_to_datetime(value)
    if date.tzinfo is None:
        date = date.replace(tzinfo=BEIJING)
    return date.astimezone(BEIJING).date().isoformat()


def feed_entries(root, digest_issues):
    for entry in root.findall("{http://www.w3.org/2005/Atom}entry"):
        link = next((a.get("href", "") for a in entry.findall("{*}link")
                     if a.get("rel", "alternate") == "alternate"), "")
        date = entry.findtext("{*}published") or entry.findtext("{*}updated", "")
        yield entry.findtext("{*}title", ""), link, date, ""

    for item in root.findall("./channel/item"):
        date = item.findtext("pubDate", "")
        if digest_issues:
            parser = DigestLinks()
            parser.feed(item.findtext("description", ""))
            parser.close()
            for title, link in parser.links:
                yield title, link, date, ""
            if parser.links:
                digest_issues -= 1
                if not digest_issues:
                    break
        else:
            yield item.findtext("title", ""), item.findtext("link", ""), date, item.findtext("comments", "")


def articles_from(xml, digest_issues=0):
    articles = {}
    for title, link, value, discussion in feed_entries(ElementTree.fromstring(xml), digest_issues):
        title, link = title.strip(), link.strip()
        try:
            url = urlsplit(link)
            date = published_date(value)
        except (TypeError, ValueError):
            continue
        if not title or url.scheme not in ("http", "https") or not url.hostname:
            continue
        if url.hostname == "www.ruanyifeng.com":
            link = url._replace(scheme="https").geturl()
        if link in articles and articles[link]["date"] >= date:
            continue
        articles[link] = {"title": title, "link": link, "date": date}
        discussion = discussion.strip()
        if re.fullmatch(r"https://news\.ycombinator\.com/item\?id=\d+", discussion):
            articles[link]["comments"] = discussion
    if not articles:
        raise ValueError("没有可展示的 RSS 或 Atom 条目")
    return sorted(articles.values(), key=lambda entry: entry["date"], reverse=True)


def add_translations(articles, previous):
    # 标题修改后重新翻译，同一个标题在一次刷新中只处理一次。
    translations = {a["title"]: a["titleZh"] for a in previous if a.get("titleZh")}
    pending = list(dict.fromkeys(a["title"] for a in articles if a["title"] not in translations))
    if pending:
        try:
            translations.update(translate_titles(pending))
        except Exception as error:
            # 模型或依赖暂时不可用时，英文原文仍可正常发布，下次刷新再重试。
            print(f"离线翻译失败，保留英文标题。{error}")
    for entry in articles:
        if translated := translations.get(entry["title"]):
            entry["titleZh"] = translated
    print(f"标题翻译完成 {sum(bool(a.get('titleZh')) for a in articles)}/{len(articles)}，本次待译 {len(pending)}")


def refresh(sources, previous):
    cached = {source["feed"]: source["articles"] for source in previous}
    for source in sources:
        saved = source["articles"]
        published = cached.get(source["feed"], saved)
        try:
            request = Request(source["feed"], headers={"User-Agent": "JusticeRSS/1.0 (+https://justice996.github.io/subscribe.html)"})
            with urlopen(request, timeout=12) as response:
                source["articles"] = articles_from(response.read(4 * 1024 * 1024), source.get("digestIssues", 0))
            print(f'{source["name"]} 收到 {len(source["articles"])} 条')
        except (OSError, HTTPException, ElementTree.ParseError, ValueError) as error:
            # 定时任务每次都从 main 检出，已发布的文章可能比仓库内的更新。
            source["articles"] = published
            print(f'{source["name"]} 更新失败，使用已有数据。{error}')
        if source.get("translate"):
            add_translations(source["articles"], saved + published)


if __name__ == "__main__":
    sources = json.loads(INDEX.read_text(encoding="utf-8"))
    previous = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    published = json.loads(previous.read_text(encoding="utf-8")) if previous and previous.is_file() else []
    refresh(sources, published)
    INDEX.write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
