import requests
import csv
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}


# 获取一页通知
def get_notices(url):
    response = requests.get(url=url, headers=headers)
    response.encoding = "utf-8"
    page_text = response.text
    soup = BeautifulSoup(page_text, "html.parser")

    ul = soup.find("ul", class_="list-gl")
    if ul is None:
        return []
    notices = ul.find_all("li")

    return notices


# 提取通知基本信息
def parse_notice(notice):
    span = notice.find("span", class_="doclist_time")
    date = span.text
    date = date.strip()

    a = notice.find("a")
    title = a.text
    title = title.strip()

    link = a["href"]
    link = link.replace("../", "")
    link = "https://jwch.fzu.edu.cn/" + link

    text = notice.text
    left = text.find("【")
    right = text.find("】")
    department = text[left+1:right]

    data = {
        "通知人": department,
        "标题": title,
        "日期": date,
        "链接": link
    }

    return data


# AJAX获取附件下载次数
def get_download_count(file_id):
    url = "https://jwch.fzu.edu.cn/system/resource/code/news/click/clicktimes.jsp"

    params = {
        "wbnewsid": file_id,
        "owner": 1744984858,
        "type": "wbnewsfile",
        "randomid": "nattach"
    }

    response = requests.get(url=url, params=params, headers=headers)

    data = response.json()
    count = data["wbshowtimes"]

    return count


# 提取附件信息
def parse_attachments(soup):
    attachments = []

    main = soup.find("div", class_="xl_main")
    ul = main.find("ul", style="list-style-type:none;")

    if ul is None:
        return []

    items = ul.find_all("li")

    for item in items:
        a = item.find("a")
        span = item.find("span")

        name = a.text
        name = name.strip()

        link = a["href"]
        link = "https://jwch.fzu.edu.cn" + link

        file_id = span["id"]
        file_id = file_id.replace("nattach", "")

        count = get_download_count(file_id)

        attachment = {
            "附件名": name,
            "附件链接": link,
            "下载次数": count
        }

        attachments.append(attachment)

    return attachments


# 获取通知正文和附件
def get_detail(url):
    response = requests.get(url=url, headers=headers)
    response.encoding = "utf-8"
    page_text = response.text
    soup = BeautifulSoup(page_text, "html.parser")

    div = soup.find("div", class_="v_news_content")
    if div is None:
        return "", []
    content = div.text
    content = content.replace("\n", "")
    content = content.replace("\r", "")
    content = content.strip()

    attachments = parse_attachments(soup)

    return content, attachments


if __name__ == "__main__":
    start = 218
    total = 0

    fields = [
        "通知人",
        "标题",
        "日期",
        "链接",
        "正文",
        "附件名",
        "附件链接",
        "附件下载次数"
    ]

    with open("notices.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for i in range(25):
            if i == 0:
                url = "https://jwch.fzu.edu.cn/jxtz.htm"
            else:
                page = start-i
                url = f"https://jwch.fzu.edu.cn/jxtz/{page}.htm"

            notices = get_notices(url)

            for notice in notices:
                data = parse_notice(notice)

                link = data["链接"]
                content, attachments = get_detail(link)

                data["正文"] = content

                names = []
                links = []
                counts = []

                for attachment in attachments:
                    names.append(attachment["附件名"])
                    links.append(attachment["附件链接"])
                    counts.append(str(attachment["下载次数"]))

                data["附件名"] = ";".join(names)
                data["附件链接"] = ";".join(links)
                data["附件下载次数"] = ";".join(counts)

                writer.writerow(data)
                f.flush()

                total += 1

            print("已完成第", i+1, "页")

    print("通知总数：", total)