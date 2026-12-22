"""Run python scripts/test_journal.py <VuePress output> after building, with Playwright and Chrome."""

from datetime import timezone
from email.utils import parsedate_to_datetime
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from sys import argv
from threading import Thread
from urllib.parse import urlsplit
import json
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright
from test_breathing import Handler


def check_feed(root):
    items = ET.parse(root / "rss.xml").findall("channel/item")
    assert len(items) > 0
    dates = []
    links = set()
    for item in items:
        link = item.findtext("link")
        assert item.findtext("title") and item.findtext("guid") == link
        assert link.startswith("https://justice996.github.io/") and link not in links
        assert "/skill/ai/ai.html" not in link
        links.add(link)
        assert (root / urlsplit(link).path.lstrip("/")).exists()
        dates.append(parsedate_to_datetime(item.findtext("pubDate")).astimezone(timezone.utc))
    assert dates == sorted(dates, reverse=True)
    sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
    assert "/skill/ai/ai.html" not in sitemap
    assert not (root / "skill/ai/ai.html").exists()
    assert not any((root / "assets").glob("Aspose.Words.128e7452-*.png"))
    for slug in ["archive", "thoughts", "years", "books", "projects", "index"]:
        html = (root / f"{slug}.html").read_text(encoding="utf-8")
        assert html.count('rel="canonical"') == 1
        assert 'type="application/rss+xml"' in html
        assert 'name="description"' in html
        if slug != "index":
            assert f"https://justice996.github.io/{slug}.html" in sitemap
    print("PASS RSS, metadata and sitemap", len(items))


def check_pages(page, base, root):
    page.set_default_timeout(8000)
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    def visit(path):
        page.goto(base + path)
        page.locator("main.journal").wait_for()

    def click(label):
        page.locator("main").get_by_text(label, exact=True).first.click()

    visit("")
    assert "bgImg/bg.png" in page.locator(".j-hero").get_attribute("style")
    assert page.locator(".j-list li").count() == 5
    click("文章时间轴")
    page.wait_for_url("**/archive.html")
    links = page.locator(".j-list a").evaluate_all("els => els.map(a => a.pathname)")
    assert page.locator(".j-list a[href='/english/list1.html'] time").get_attribute("datetime") == "2023-07-26"
    assert not page.locator(".j-list time[datetime^='0000']").count()
    assert len(links) > 50 and len(links) == len(set(links))
    assert all((root / p.lstrip("/")).exists() for p in links)
    assert "/skill/ai/ai.html" not in links
    assert not any("strayCat" in p or "catpoop" in p for p in links)
    page.get_by_label("搜索文章", exact=True).fill("没有这个标题")
    assert page.locator(".j-list li").count() == 0
    assert page.get_by_role("button", name="随机阅读").is_disabled()
    click("清除筛选")
    page.get_by_label("年份", exact=True).select_option("2026")
    page.get_by_label("分类", exact=True).select_option("技术")
    page.get_by_label("搜索文章", exact=True).fill("递归")
    assert page.locator(".j-list li").count() == 1
    click("随机阅读")
    page.wait_for_url("**/skill/recursive/recursiveLog.html")

    visit("thoughts.html")
    page.locator("summary").click()
    page.get_by_label("碎碎念内容").fill("本地测试记录")
    click("保存到本机")
    page.reload()
    page.get_by_text("本地测试记录").wait_for()
    page.locator("summary").click()
    with page.expect_download() as export:
        click("导出 JSON")
    assert any(item["text"] == "本地测试记录" for item in json.loads(export.value.path().read_text(encoding="utf-8")))

    visit("years.html")
    click("2024")
    page.locator(".j-recap .j-heading a").click()
    page.wait_for_url("**/archive.html?year=2024")
    assert page.locator(".j-year").count() == 1
    visit("years.html")
    page.locator("summary").click()
    page.get_by_label("总结年份").fill("2022")
    page.get_by_label("年度标题").fill("本地年度回顾")
    page.get_by_label("年度总结正文").fill("在这里写一行文字")
    click("保存到本机")
    page.reload()
    click("2022")
    page.get_by_text("本地年度回顾").wait_for()

    visit("books.html")
    book = page.locator(".j-books article").first
    book.get_by_role("combobox").first.select_option("在读")
    book.get_by_role("combobox").last.select_option("4")
    page.reload()
    click("在读")
    assert book.get_by_role("combobox").last.input_value() == "4"
    page.locator("summary").click()
    page.get_by_label("书名", exact=True).fill("新书测试")
    click("保存到本机")
    click("想读")
    page.get_by_role("heading", name="新书测试").wait_for()

    visit("projects.html")
    for link in page.locator(".j-projects a").all():
        assert (root / link.get_attribute("href").lstrip("/")).is_file()
    assert not errors, errors
    print("PASS archive, random, local drafts, export, year filter, shelf and projects")


def check_directory_nav(page, base):
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    page.goto(base)
    for width in (1440, 1041, 960, 881, 820, 720, 390):
        page.set_viewport_size({"width": width, "height": 820})
        mobile = width < 720
        if mobile:
            page.locator(".vp-toggle-navbar-button").click()
        nav = page.locator("#nav-screen" if mobile else "#navbar")
        link = nav.get_by_role("link", name="文章目录", exact=True)
        link.wait_for()
        assert link.get_attribute("href") == "/guide/"
        if not mobile:
            assert nav.evaluate("el => el.scrollWidth <= el.clientWidth + 1"), width
            assert link.evaluate("el => el.getBoundingClientRect().left >= document.querySelector('.vp-brand').getBoundingClientRect().right"), width
        if width in (1440, 390):
            link.click()
            page.wait_for_url("**/guide/")
            page.locator("#comment.giscus-wrapper").wait_for(state="attached")
            page.goto(base)
    page.locator(".j-foot").get_by_role("link", name="文章目录").click()
    page.wait_for_url("**/guide/")
    page.locator("#comment.giscus-wrapper").wait_for(state="attached")
    print("PASS desktop and mobile article directory, original comment section")


if __name__ == "__main__":
    root = Path(argv[1] if len(argv) > 1 else "docs/.vuepress/dist").resolve()
    check_feed(root)
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(root))) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(channel="chrome")
        try:
            base = f"http://127.0.0.1:{server.server_port}/"
            check_directory_nav(browser.new_page(), base)
            check_pages(browser.new_page(), base, root)
        finally:
            browser.close()
            server.shutdown()
