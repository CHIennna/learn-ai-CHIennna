import requests
import json
import csv
from bs4 import BeautifulSoup

url = "https://summer.ospp.ac.cn/api/getProList"
detail_url = "https://summer.ospp.ac.cn/api/getProDetail"

headers = {
    "User-Agent": "Mozilla/5.0",
}

def get_projects(page):
    params = {
        "completionTime": [],
        "difficulty": [],
        "lang": "zh",
        "orgName": [],
        "pageNum": str(page),
        "pageSize": "50",
        "programName": "",
        "programType": 1,
        "programmingLanguageTag": [],
        "supportLanguage": [],
        "techTag": []
    }

    response = requests.post(url, headers=headers, json=params)
    data = response.json()

    return data

def get_detail(program_code):
    params = {
        "programId": program_code,
        "type": "org"
    }

    response = requests.post(detail_url, headers=headers, json=params)
    data = response.json()

    return data

if __name__ == "__main__":
    data = get_projects(1)
    total = data["total"]
    projects = data["rows"]
    pages = (total+49) // 50

    for page in range(2, pages + 1):
        data = get_projects(page)
        projects.extend(data["rows"])#使用extend合并不使用append

    fields = [
        "项目名称",
        "项目难度",
        "技术领域标签",
        "项目简述",
        "项目产出要求"
    ]

    with open("projects.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for project in projects:
            name = project["programName"]
            difficulty = project["difficulty"]
            program_code = project["programCode"]

            # 技术领域标签
            tags = json.loads(project["techTag"])
            tech = []

            for tag in tags:
                tech.append(tag[1])

            tech_text = ",".join(tech)

            # 获取项目详情
            detail = get_detail(program_code)

            # 项目简述
            html = detail["programDesc"]
            soup = BeautifulSoup(html, "html.parser")
            description = soup.get_text(separator="\n", strip=True)

            # 项目产出要求
            requirements = detail["outputRequirement"]
            outputs = []

            for requirement in requirements:
                if requirement is None:
                    continue

                title = requirement["title"]

                if title == "":
                    continue

                outputs.append(title)

            output_text = "\n".join(outputs)

            # 保存 CSV
            row = {
                "项目名称": name,
                "项目难度": difficulty,
                "技术领域标签": tech_text,
                "项目简述": description,
                "项目产出要求": output_text
            }

            writer.writerow(row)
            f.flush()