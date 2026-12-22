"""发布前更新公开 RSS 的文章索引，源不可用时保留已有条目。"""
import json
import re
import sys
from datetime import timedelta, timezone
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree

from translate_titles import translate_titles


INDEX = Path(__file__).resolve().parents[1] / "docs/.vuepress/subscriptions.json"


def articles_from(xml):
    articles = {}
    for item in ElementTree.fromstring(xml).findall("./channel/item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        url = urlsplit(link)
        if not title or url.scheme not in ("http", "https") or not url.hostname:
            continue
        try:
            date = parsedate_to_datetime(item.findtext("pubDate", ""))
        except (TypeError, ValueError):
            continue
        if url.hostname == "www.ruanyifeng.com":
            link = url._replace(scheme="https").geturl()
        articles[link] = {
            "title": title,
            "link": link,
            "date": date.astimezone(timezone(timedelta(hours=8))).date().isoformat(),
        }
        discussion = item.findtext("comments", "").strip()
        if re.fullmatch(r"https://news\.ycombinator\.com/item\?id=\d+", discussion):
            articles[link]["comments"] = discussion
    if not articles:
        raise ValueError("没有可展示的 RSS 条目")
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
            with urlopen(source["feed"], timeout=12) as response:
                source["articles"] = articles_from(response.read(4 * 1024 * 1024))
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
