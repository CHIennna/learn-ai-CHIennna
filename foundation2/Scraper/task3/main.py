import requests
import json

url = "https://summer.ospp.ac.cn/api/getProList"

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

if __name__ == "__main__":
    data = get_projects(1)
    total = data["total"]
    projects = data["rows"]

    for page in range(2, 3):
        data = get_projects(page)
        projects.extend(data["rows"])

    print("项目总数：", len(projects))

    for project in projects:
        name = project["programName"]
        difficulty = project["difficulty"]
        tags = json.loads(project["techTag"])

        tech = []

        for tag in tags:
            tech.append(tag[1])

        tech_text = ",".join(tech)

        print(name, difficulty, tech_text)