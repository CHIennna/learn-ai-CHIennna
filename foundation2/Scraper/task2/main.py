from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

url = "https://www.zhihu.com/topic/19554298/top-answers"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto(url)

    input("完成登录后按回车")

    for i in range(5):
        page.mouse.wheel(0, 1000)
        page.wait_for_timeout(1000)

    page_text = page.content()
    soup = BeautifulSoup(page_text, "html.parser")

    print(soup.title.text)

    input("按回车关闭浏览器")

    browser.close()