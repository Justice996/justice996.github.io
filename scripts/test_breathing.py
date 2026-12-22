"""Build the blog, then run python scripts/test_breathing.py [build directory].

Requires Python Playwright >= 1.45 and Chrome.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from sys import argv
from threading import Thread

from playwright.sync_api import sync_playwright


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_timer(page):
    page.clock.install(time="2025-01-01T12:00:00Z")
    page.clock.pause_at("2025-01-01T12:00:05Z")
    main = page.get_by_role("region", name="腹式呼吸练习")

    def click(label):
        main.get_by_role("button", name=label, exact=True).click()

    def check(*values, beat=None):
        content = main.inner_text()
        for value in values:
            assert value in content, (value, content)
        if beat is not None:
            assert main.locator("strong").inner_text() == str(beat), content

    check("01:00", "共 6 轮")
    click("开始练习")
    check("吸气", "第 1 / 6 轮", beat=1)
    page.clock.fast_forward(3900)
    check("吸气", "00:57", beat=4)
    click("暂停")
    page.clock.fast_forward(9000)
    check("已暂停", "00:57")
    click("继续")
    page.clock.fast_forward(100)
    check("呼气", "00:56", beat=1)
    page.clock.fast_forward(5900)
    check("呼气", "00:51", beat=6)
    page.clock.fast_forward(100)
    check("吸气", "第 2 / 6 轮", beat=1)
    page.clock.fast_forward(49900)
    check("呼气", "第 6 / 6 轮", "00:01")
    page.clock.fast_forward(100)
    check("练习完成")
    click("再练一次")
    check("吸气", "第 1 / 6 轮")
    click("重置")
    click("3 分钟")
    check("03:00", "共 18 轮")
    click("5 分钟")
    check("05:00", "共 30 轮")
    click("吸 3 秒 · 呼 4 秒")
    check("05:01", "共 43 轮")
    click("约 3 分钟")
    check("03:02", "共 26 轮")
    click("约 1 分钟")
    check("01:03", "共 9 轮")
    click("开始练习")
    page.clock.fast_forward(3000)
    check("呼气", "01:00")
    page.clock.fast_forward(4000)
    check("吸气", "第 2 / 9 轮")
    page.clock.fast_forward(56000)
    check("练习完成")


def open_practice(page, url, mobile=False):
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(url) else r.abort())
    page.goto(url)
    if mobile:
        page.locator(".vp-toggle-navbar-button").click()
        page.locator("#nav-screen").get_by_role("button", name="工具箱").click()
    else:
        page.locator("#navbar").get_by_role("button", name="工具箱").hover()
    links = page.locator("#nav-screen" if mobile else "#navbar").get_by_role("link")
    entry = links.filter(has_text="腹式呼吸")
    entry.wait_for()
    if not mobile:
        labels = links.all_inner_texts()
        assert labels[-2:] == ["今天吃什么", "腹式呼吸"], labels
    entry.click()
    page.wait_for_url("**/breathing.html")
    page.get_by_role("button", name="开始练习").wait_for()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


if __name__ == "__main__":
    root = Path(argv[1] if len(argv) > 1 else "docs/.vuepress/dist").resolve()
    handler = partial(Handler, directory=str(root))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/"
        browser = pw.chromium.launch(channel="chrome")
        try:
            desktop = browser.new_page()
            open_practice(desktop, url)
            check_timer(desktop)
            phone = browser.new_page(viewport={"width": 320, "height": 640}, is_mobile=True)
            open_practice(phone, url, mobile=True)
        finally:
            browser.close()
            server.shutdown()
        print("PASS: desktop and mobile nav, breathing cycles, pause, resume, restart and reset")
