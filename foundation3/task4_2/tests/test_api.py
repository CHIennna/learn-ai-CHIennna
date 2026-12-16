"""TODO List API 测试脚本。

用法：
1. 先启动后端：``uvicorn app.main:app``
2. 再运行本脚本：``python tests/test_api.py``

脚本会依次验证所有增删改查接口，并在最后输出汇总结果。
"""

import sys

# 强制使用 UTF-8 输出，避免 Windows 控制台中文乱码
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8")

import requests

BASE = "http://127.0.0.1:8000"
API = BASE + "/api/todos"

passed = 0
failed = 0


def check(name, cond, extra=""):
    global passed, failed
    if cond:
        passed += 1
        print(f"  [PASS] {name}")
    else:
        failed += 1
        print(f"  [FAIL] {name} {extra}")


def call(method, path, **kw):
    """发送请求，返回 (status_code, body)。"""
    url = API + path
    resp = requests.request(method, url, timeout=10, **kw)
    try:
        body = resp.json()
    except Exception:
        body = None
    return resp.status_code, body


def ids_of(items):
    return {it["id"] for it in items}


def main():
    global passed, failed

    print("=" * 60)
    print("TODO List API 测试开始")
    print("=" * 60)

    # 0. 健康检查
    print("\n[0] 服务健康检查")
    try:
        r = requests.get(BASE + "/api/health", timeout=5)
        check("服务可访问 /api/health", r.status_code == 200 and r.json()["code"] == 0)
    except requests.ConnectionError:
        print("  [ERROR] 无法连接后端，请先执行：uvicorn app.main:app")
        sys.exit(2)

    # 清理现场（逻辑删除所有历史数据）
    call("DELETE", "/all")

    # 1. 增：创建 5 条事项
    print("\n[1] 增：创建 5 条事项")
    seeds = [
        ("写作业", "数学作业", "学习"),
        ("买菜", "去超市买蔬菜", "生活"),
        ("复习数学", "准备期中考试", "学习"),
        ("开会", "周一下午例会", "工作"),
        ("交报告", "提交项目周报", "紧急"),
    ]
    created_ids = []
    for title, desc, tag in seeds:
        code, body = call("POST", "", json={"title": title, "description": desc, "tag": tag})
        check(f"创建「{title}」返回 201", code == 201 and body["code"] == 0)
        created_ids.append(body["data"]["id"])
    id1, id2, id3, id4, id5 = created_ids
    check("创建了 5 个不重复 id", len(set(created_ids)) == 5)

    # 2. 查：通过 id 查询
    print("\n[2] 查：通过 id 查询")
    code, body = call("GET", f"/{id1}")
    check("GET /{id} 返回正确", code == 200 and body["data"]["title"] == "写作业")

    # 3. 查：分页列表
    print("\n[3] 查：分页列表")
    code, body = call("GET", "", params={"size": 2, "page": 1})
    data = body["data"]
    check("size=2 时每页 <=2 条", code == 200 and len(data["items"]) <= 2)
    check("total >= 5", data["total"] >= 5)
    check("pages 计算正确", data["pages"] >= 3)

    # 4. 查：按状态筛选
    print("\n[4] 查：按状态筛选（待办/已完成）")
    _, body = call("GET", "", params={"status": "pending"})
    check("所有新事项均为待办", body["data"]["total"] >= 5)
    _, body = call("GET", "", params={"status": "completed"})
    check("初始无已完成事项", body["data"]["total"] == 0)

    # 5. 改：一条设为已完成
    print("\n[5] 改：将一条设为已完成")
    code, body = call("PUT", f"/{id1}/complete")
    check("PUT /{id}/complete", code == 200 and body["data"]["status"] == "completed")
    _, body = call("GET", "", params={"status": "completed"})
    check("已完成列表包含该条", id1 in ids_of(body["data"]["items"]))

    # 6. 改：一条设为待办
    print("\n[6] 改：将一条已完成设为待办")
    code, body = call("PUT", f"/{id1}/pending")
    check("PUT /{id}/pending", code == 200 and body["data"]["status"] == "pending")
    _, body = call("GET", "", params={"status": "pending"})
    check("待办列表包含该条", id1 in ids_of(body["data"]["items"]))

    # 7. 改：所有设为已完成 / 所有设为待办
    print("\n[7] 改：全部设为已完成 / 待办")
    code, body = call("PUT", "/all/complete")
    check("PUT /all/complete 更新条数 >=5", code == 200 and body["data"]["updated"] >= 5)
    _, body = call("GET", "", params={"status": "pending"})
    check("全部完成后无待办", body["data"]["total"] == 0)
    code, body = call("PUT", "/all/pending")
    check("PUT /all/pending 更新条数 >=5", code == 200 and body["data"]["updated"] >= 5)
    _, body = call("GET", "", params={"status": "completed"})
    check("全部设待办后无已完成", body["data"]["total"] == 0)

    # 8. 改：修改标签
    print("\n[8] 改：修改标签")
    code, body = call("PUT", f"/{id2}/tag", json={"tag": "紧急"})
    check("PUT /{id}/tag 修改为紧急", code == 200 and body["data"]["tag"] == "紧急")
    _, body = call("GET", f"/{id2}")
    check("重新查询标签已更新", body["data"]["tag"] == "紧急")

    # 9. 查：关键字搜索
    print("\n[9] 查：关键字搜索")
    _, body = call("GET", "", params={"keyword": "作业"})
    check("关键字「作业」命中", body["data"]["total"] >= 1 and id1 in ids_of(body["data"]["items"]))
    _, body = call("GET", "", params={"keyword": "不存在的关键字xyz"})
    check("无匹配关键字返回 0 条", body["data"]["total"] == 0)

    # 10. 查：按标签筛选
    print("\n[10] 查：按标签筛选")
    _, body = call("GET", "", params={"tag": "学习"})
    check("标签「学习」命中 2 条", body["data"]["total"] == 2 and ids_of(body["data"]["items"]) == {id1, id3})
    _, body = call("GET", "", params={"tag": "紧急"})
    check("标签「紧急」命中 2 条(含改标签后的 id2)", ids_of(body["data"]["items"]) == {id2, id5})

    # 11. 删：删除一条（逻辑删除）
    print("\n[11] 删：删除一条")
    code, body = call("DELETE", f"/{id3}")
    check("DELETE /{id} 返回删除成功", code == 200 and body["data"]["deleted"] == 1)
    code, _ = call("GET", f"/{id3}")
    check("删除后 GET /{id} 返回 404", code == 404)
    _, body = call("GET", "")
    check("列表不再包含已删除项", id3 not in ids_of(body["data"]["items"]))

    # 12. 删：删除所有已完成
    print("\n[12] 删：删除所有已完成")
    call("PUT", f"/{id1}/complete")
    call("PUT", f"/{id4}/complete")
    code, body = call("DELETE", "/all/completed")
    check("DELETE /all/completed 删除 2 条", body["data"]["deleted"] == 2)
    code, _ = call("GET", f"/{id1}")
    check("已完成项 id1 已逻辑删除(404)", code == 404)
    _, body = call("GET", "")
    check("剩余 2 条待办(id2,id5)", ids_of(body["data"]["items"]) == {id2, id5})

    # 13. 删：删除所有待办
    print("\n[13] 删：删除所有待办")
    code, body = call("DELETE", "/all/pending")
    check("DELETE /all/pending 删除 2 条", body["data"]["deleted"] == 2)
    _, body = call("GET", "")
    check("已无任何可见事项", body["data"]["total"] == 0)

    # 14. 删：删除所有
    print("\n[14] 删：删除所有")
    call("POST", "", json={"title": "临时A"})
    call("POST", "", json={"title": "临时B"})
    code, body = call("DELETE", "/all")
    check("DELETE /all 删除 >=2 条", body["data"]["deleted"] >= 2)
    _, body = call("GET", "")
    check("删除所有后列表为空", body["data"]["total"] == 0)

    # 15. 参数校验
    print("\n[15] 参数校验")
    code, _ = call("POST", "", json={"title": ""})
    check("空标题返回 422", code == 422)
    code, _ = call("GET", "", params={"page": 0})
    check("page=0 返回 422", code == 422)

    # 汇总
    print("\n" + "=" * 60)
    print(f"测试完成：通过 {passed} 项，失败 {failed} 项")
    print("=" * 60)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
