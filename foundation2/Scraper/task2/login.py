import json
from playwright.sync_api import sync_playwright

url = "https://www.zhihu.com"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    context = browser.new_context()
    context.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined
        });
    """)
    page = context.new_page()

    page.goto(url)

    input("完成登录后按回车")

    cookies = context.cookies()
    with open("cookies.json", "w", encoding="utf-8") as f:
        json.dump(cookies, f, ensure_ascii=False, indent=4)

    browser.close()