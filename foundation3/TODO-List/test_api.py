"""以真实 HTTP 请求测试临时 Uvicorn 实例，绝不连接用户的服务。"""
import json
import socket
import tempfile
import threading
import time
import unittest
from contextlib import closing
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import ProxyHandler, Request, build_opener

import uvicorn
import main


class TodoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory(dir=main.ROOT)
        cls.addClassCleanup(temp.cleanup)
        original = main.DB
        cls.addClassCleanup(setattr, main, "DB", original)
        main.DB = main.ROOT / temp.name / "test.data"
        sock = socket.socket()
        cls.addClassCleanup(sock.close)
        sock.bind(("127.0.0.1", 0))
        cls.origin = f"http://127.0.0.1:{sock.getsockname()[1]}"
        server = uvicorn.Server(uvicorn.Config(main.app, log_level="error"))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        thread.start()
        cls.addClassCleanup(thread.join, 5)
        cls.addClassCleanup(setattr, server, "should_exit", True)
        for _ in range(200):
            if server.started:
                return
            time.sleep(0.05)
        raise RuntimeError("测试服务启动失败")

    def setUp(self):
        self.client = build_opener(ProxyHandler({}))
        self.call("DELETE", "?status=all")

    def call(self, method="GET", path="", body=None, code=200):
        data = None if body is None else json.dumps(body).encode()
        req = Request(self.origin + "/api/todos" + path, method=method,
                      data=data, headers={"Content-Type": "application/json"})
        try:
            response = self.client.open(req, timeout=5)
        except HTTPError as error:
            response = error
        with closing(response):
            payload = json.load(response)
            self.assertEqual(response.status, code, payload)
            return payload

    def add(self, title="读书", tag="学习"):
        return self.call("POST", "", dict(title=title, tag=tag), 201)

    def test_assets(self):
        for path, token in [("/", "一页待办"), ("/static/app.js", "createApp"),
                            ("/static/style.css", "body"), ("/static/vue.global.prod.js", "3.5.13"),
                            ("/openapi.json", "/api/todos")]:
            with self.client.open(self.origin + path, timeout=5) as response:
                self.assertIn(token, response.read().decode())

    def test_single(self):
        todo = self.add("  读书  ")
        path = "/" + str(todo["id"])
        self.assertEqual(self.call("GET", path), dict(todo, title="读书", done=False))
        self.assertTrue(self.call("PATCH", path, {"done": True})["done"])
        result = self.call("PATCH", path, {"done": False, "tag": "紧急"})
        self.assertEqual(result, dict(todo, tag="紧急"))
        self.assertEqual(self.call("PATCH", path, {"tag": ""})["tag"], "")

    def test_filters_and_pages(self):
        first = self.add("复习 Python")
        self.add("复习 PYTHON")
        self.add("复习 Python", "其他")
        self.add("100%_完成")
        params = dict(status="pending", tag="学习", q="python", size=1, page=2)
        page = self.call("GET", "?" + urlencode(params))
        self.assertEqual(page, dict(total=2, size=1, page=2, items=[first]))
        self.assertEqual(self.call("GET", "?q=%25_")["total"], 1)
        self.assertEqual(self.call("GET", "?page=3&size=2")["items"], [])
        self.assertEqual(self.call("GET", "?status=done")["total"], 0)

    def test_deleted_is_immutable(self):
        todo = self.add("隐藏行", "旧标签")
        path = "/" + str(todo["id"])
        self.add("保留行", "生活")
        self.assertEqual(self.call("DELETE", path)["affected"], 1)
        self.call("GET", path, code=404)
        self.call("PATCH", path, {"done": True, "tag": "新标签"}, 404)
        self.call("DELETE", path, code=404)
        for query in [dict(tag="旧标签"), dict(q="隐藏行")]:
            self.assertEqual(self.call("GET", "?" + urlencode(query))["total"], 0)
        self.assertEqual(self.call("PATCH", "", {"done": True})["affected"], 1)
        with main.database() as db:
            row = db.execute("SELECT deleted,done,tag FROM todos WHERE id=?", (todo["id"],)).fetchone()
            self.assertEqual(tuple(row), (1, 0, "旧标签"))
        self.assertEqual(self.call("PATCH", "", {"done": True})["affected"], 0)
        self.assertEqual(self.call("PATCH", "", {"done": False})["affected"], 1)
        self.assertEqual(self.call()["total"], 1)

    def test_group_deletion(self):
        for scope in ["done", "pending"]:
            a, b = self.add(), self.add()
            self.call("PATCH", "/" + str(a["id"]), {"done": True})
            self.assertEqual(self.call("DELETE", "?status=" + scope)["affected"], 1)
            self.assertEqual(self.call()["items"][0]["id"], (b if scope == "done" else a)["id"])
            self.assertEqual(self.call("DELETE", "?status=all")["affected"], 1)
            self.assertEqual(self.call()["total"], 0)

    def test_restore_skips_deleted_done_items(self):
        hidden = self.add("已归档", "学习")
        visible = self.add("进行中", "学习")
        path = "/" + str(hidden["id"])
        self.call("PATCH", path, {"done": True})
        self.assertEqual(self.call("DELETE", "?status=done")["affected"], 1)
        self.assertEqual(self.call("DELETE", "?status=done")["affected"], 0)
        self.call("GET", path, code=404)
        self.assertEqual(self.call("PATCH", "", {"done": True})["affected"], 1)
        page = self.call("GET", "?status=done&size=1&page=1")
        self.assertEqual(page["total"], 1)
        self.assertEqual(page["items"], [dict(visible, done=True)])
        self.assertEqual(self.call("PATCH", "", {"done": False})["affected"], 1)
        self.assertEqual(self.call("GET", "?status=pending")["items"], [visible])
        with main.database() as db:
            row = db.execute("SELECT deleted, done FROM todos WHERE id=?", (hidden["id"],)).fetchone()
            self.assertEqual(tuple(row), (1, 1))

    def test_invalid(self):
        for path in ["?size=101", "?page=0", "?status=no", "/0", "/9999999999999999999999"]:
            self.call("GET", path, code=422)
        self.call("POST", "", {"title": "   "}, 422)
        self.call("POST", "", {"title": "a", "tag": "a" * 25}, 422)
        for body in [{}, {"done": "false"}, {"deleted": 1}, {"tag": None}]:
            self.call("PATCH", "/1", body, 422)
        self.call("DELETE", "", code=422)


if __name__ == "__main__":
    unittest.main(verbosity=2)
