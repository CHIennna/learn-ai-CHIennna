# 一页待办 · TODO List

一个供个人在本机使用的待办清单。FastAPI 同时提供 JSON 接口和 Vue 3 页面，SQLite 保存数据。页面自带 Vue 3.5.13，运行时不需要 Node.js、前端构建或外部 CDN。

[接口文档](API.md) · 首次使用请先按下方“在新电脑部署”创建项目环境。

## 创建环境后启动

在项目目录双击 `start.cmd`，保留终端窗口，浏览器打开 [一页待办](http://127.0.0.1:8000/)。按 Ctrl+C 停止服务。也可以直接在项目目录的 PowerShell 运行以下命令。

```powershell
.\.runtime\Scripts\python.exe -B -m uvicorn main:app --host 127.0.0.1 --port 8000
```

如果端口已占用，将命令中的 8000 换成 8010，浏览器地址同步更改。请通过服务地址访问页面，直接打开 HTML 文件无法调用接口。

## 在新电脑部署

准备 Python 3.12 和 uv。在项目根目录打开 PowerShell。下面的环境变量只影响当前终端，下载缓存、临时目录和虚拟环境均位于项目内。首次安装需要访问 Python 包源。

```powershell
$env:UV_CACHE_DIR = "$PWD\.cache"
$env:TEMP = "$PWD\.tmp"
$env:TMP = $env:TEMP
New-Item -ItemType Directory -Force .tmp | Out-Null
uv venv --python 3.12 --no-python-downloads .runtime
uv pip install --python .runtime -r requirements.txt
.\.runtime\Scripts\python.exe -B test_api.py
.\start.cmd
```

如果 uv 没有找到已安装的 Python，把 `3.12` 换成本机 Python 3.12 可执行文件的完整路径。虚拟环境绑定创建时的解释器，迁移时请从源码重建。无需激活环境。首次启动自动在项目根目录创建 `todos.data`。

## 使用方法

1. 输入标题和可选标签，点击“添加”。新事项默认待办，页面自动清空筛选并显示最新记录。
2. 勾选左侧方框完成事项，再点一次恢复。点击标签可修改或清空标签。每项有一个可自定义的标签。
3. 通过“全部 / 待办 / 已完成”切换范围。输入标题关键词或 `#1` 这样的编号，可同时填写精确标签，点击“查询”。网页每页显示 8 项。
4. 右侧垃圾桶用于删除单项。“批量操作”支持全部完成、全部恢复、按状态删除和全部删除。**批量操作跨越所有页面，忽略搜索和标签条件**，执行前会要求确认。
5. 删除后记录留在表内，应用不再展示或修改它。恢复待办只针对仍可见的已完成事项，无法撤销删除。

## 测试

在项目根目录执行以下命令，无需先启动服务。

```powershell
.\.runtime\Scripts\python.exe -B test_api.py
```

预期末尾出现 `Ran 7 tests` 和 `OK`。脚本用随机本机端口启动 Uvicorn，并在项目内创建临时库，结束时自动清理。即使正式服务已启动也不会访问其数据库。若启动超时，先检查当前运行环境是否允许本机回环连接。

测试会直接检查临时表，确认单条删除后再全部完成、批量删除已完成项后再全部恢复，都不会改动已删除记录的原有状态。

手动验收可添加“复习 Python”和“买牛奶”，分别打上“学习”和“生活”。完成第一项后切到“已完成”，应只剩第一项。改标签后按新标签查询，刷新页面检查数据仍在。删除该项再按编号查询，应显示没有匹配结果。批量删除请仅在可丢弃的数据上试用。

## 提交清单与边界

| 路径 | 用途 |
| --- | --- |
| `main.py`、`requirements.txt`、`start.cmd` | 数据表、接口、服务依赖和启动入口 |
| `static/index.html`、`static/app.js`、`static/style.css` | 页面结构、交互和样式 |
| `static/vue.global.prod.js`、`static/LICENSE` | Vue 发行文件和 MIT 许可证 |
| `test_api.py` | HTTP 自动化测试和数据库断言 |
| `README.md`、`API.md` | 部署和接口说明 |

提交源码时保留整个 `static` 文件夹，排除 `.runtime`、`.cache`、`.tmp` 和 `*.data*`。服务没有账号鉴权，所有访问者共享数据，只适合本机使用。备份时先停服务，再复制 `todos.data`。
