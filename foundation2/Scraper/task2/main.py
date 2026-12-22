import json
import csv
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

url = "https://www.zhihu.com/topic/19554298/top-answers"

# 获取20个不同的问题
def get_questions(page):
    questions = []
    visited = set()

    for i in range(30):
        page_text = page.content()
        soup = BeautifulSoup(page_text, "html.parser")

        items = soup.find_all("div", class_="TopicFeedItem")

        for item in items:
            h2 = item.find("h2", class_="ContentItem-title")
            if h2 is None:
                continue
            title = h2.text.strip()
            meta = item.find("meta", itemprop="url")
            if meta is None:
                continue
            link = str(meta["content"])
            link = link.split("/answer/")[0]

            if link in visited:
                continue

            if "/question/" not in link:# 因为出现了爬取别人个人主页的情况
                continue

            visited.add(link)

            data = {
                "标题": title,
                "链接": link
            }

            questions.append(data)

            if len(questions) == 20:
                return questions

        page.mouse.wheel(0, 1000)
        page.wait_for_timeout(2000)

    return questions

# 提取问题标题和描述
def parse_question(soup):
    h1 = soup.find("h1", class_="QuestionHeader-title")
    if h1 is None:
        title = ""
    else:
        title = h1.text.strip()

    div = soup.find("div", class_="QuestionRichText")

    if div is None:
        content = ""
    else:
        span = div.find("span", class_="RichText")
        if span is None:
            content = ""
        else:
            content = span.get_text(separator="\n", strip=True)

    return title, content

# 提取当前HTML中的回答
def parse_answers(soup):
    answers = []

    items = soup.find_all("div", class_="AnswerItem")

    for item in items:
        answer_id = item["name"]

        span = item.find("span", class_="RichText")
        content = span.get_text(separator="\n", strip=True)

        data = {
            "编号": answer_id,
            "内容": content
        }

        answers.append(data)

    return answers

# 获取一个问题的详细信息，返回title，content，answer，分到两个接口去实现
def get_detail(page, link):
    page.goto(link)
    page.wait_for_timeout(2000)

    page_text = page.content()
    soup = BeautifulSoup(page_text, "html.parser")

    title, content = parse_question(soup)
    if title is None:
        print("问题解析失败：", page.url)
        return None, None, []
    
    answers = []
    visited = set()

    for i in range(20):
        current_answers = parse_answers(soup)

        for answer in current_answers:
            answer_id = answer["编号"]

            if answer_id in visited:
                continue

            visited.add(answer_id)
            answers.append(answer["内容"])

            if len(answers) == 10:
                return title, content, answers

        page.mouse.wheel(0, 1000)
        page.wait_for_timeout(2000)

        page_text = page.content()
        soup = BeautifulSoup(page_text, "html.parser")

    return title, content, answers

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)

        with open("cookies.json", "r", encoding="utf-8") as f:
            cookies = json.load(f)

        context.add_cookies(cookies)

        page = context.new_page()
        page.goto(url)
        page.wait_for_timeout(2000)

        questions = get_questions(page)

        print("已获取问题数量：", len(questions))

        fields = [
            "问题名称",
            "问题链接",
            "问题内容",
            "回答序号",
            "回答内容"
        ]

        total = 0
        # utf-8-sig 相比 utf-8 更不易中文乱码，newline自行管理换行
        with open("zhihu.csv", "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()

            for question in questions:
                link = question["链接"]

                title, content, answers = get_detail(page, link)
                if title is None:
                    continue

                for i in range(len(answers)):
                    data = {
                        "问题名称": title,
                        "问题链接": link,
                        "问题内容": content,
                        "回答序号": i+1,
                        "回答内容": answers[i]
                    }

                    writer.writerow(data)
                    f.flush()

                    total += 1

                print(title, "已获取回答：", len(answers))

        print("回答总数：", total)

        browser.close()