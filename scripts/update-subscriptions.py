"""发布前更新公开 RSS 的文章索引，源不可用时保留已有条目。"""
import json
import sys
from datetime import timedelta, timezone
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree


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
    if not articles:
        raise ValueError("没有可展示的 RSS 条目")
    return sorted(articles.values(), key=lambda entry: entry["date"], reverse=True)


def refresh(sources, previous):
    cached = {source["feed"]: source["articles"] for source in previous}
    for source in sources:
        try:
            with urlopen(source["feed"], timeout=12) as response:
                source["articles"] = articles_from(response.read(4 * 1024 * 1024))
        except (OSError, HTTPException, ElementTree.ParseError, ValueError) as error:
            # 定时任务每次都从 main 检出，已发布的文章可能比仓库内的更新。
            source["articles"] = cached.get(source["feed"], source["articles"])
            print(f'{source["name"]} 更新失败，使用已有数据。{error}')


if __name__ == "__main__":
    sources = json.loads(INDEX.read_text(encoding="utf-8"))
    previous = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    published = json.loads(previous.read_text(encoding="utf-8")) if previous and previous.is_file() else []
    refresh(sources, published)
    INDEX.write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
