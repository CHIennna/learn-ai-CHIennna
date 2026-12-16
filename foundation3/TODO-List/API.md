# 一页待办 API

默认地址为 `http://127.0.0.1:8000`。服务启动后可查看 [OpenAPI JSON](http://127.0.0.1:8000/openapi.json) 和 [交互文档](http://127.0.0.1:8000/docs)。交互文档的界面资源需要联网，下面的说明可离线阅读。交互文档中执行的请求会操作当前服务的真实数据。

## 资源与约定

请求体和响应体使用 JSON。发送请求体时设置 `Content-Type: application/json`。成功默认返回 200，新增返回 201。单条事项示例如下。

```json
{"id":1,"title":"复习 Python","tag":"学习","done":false}
```

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| id | 整数 | 数据库生成，单条操作通过路径传入正整数 |
| title | 字符串 | 新增必填，去除首尾空白后 1 至 160 个字符 |
| tag | 字符串 | 去除首尾空白后最多 24 个字符，默认空串，空串表示无标签 |
| done | 布尔值 | 新增默认 false，true 表示完成，false 表示待办 |

数据库内部另有 `deleted` 标志。所有列表、总数、详情、单条修改和批量修改均排除已删除记录。不向调用者开放修改删除标志的接口。

## 接口一览

| 方法 | 路径 | 请求示例或含义 | 成功响应 |
| --- | --- | --- | --- |
| POST | `/api/todos` | `{"title":"复习 Python","tag":"学习"}` | 201，新事项 |
| GET | `/api/todos` | 组合查询见下表 | 分页对象 |
| GET | `/api/todos/1` | 获取编号 1 | 单条事项 |
| PATCH | `/api/todos/1` | `{"done":true}` 完成，`{"done":false}` 恢复 | 修改后的事项 |
| PATCH | `/api/todos/1` | `{"tag":"紧急"}` 改标签，`{"tag":""}` 清除 | 修改后的事项 |
| PATCH | `/api/todos` | `{"done":true}` 全部完成，`{"done":false}` 全部恢复 | 实际改变的数量 |
| DELETE | `/api/todos/1` | 逻辑删除编号 1 | `{"affected":1}` |
| DELETE | `/api/todos?status=done` | 删除所有已完成事项 | 删除数量 |
| DELETE | `/api/todos?status=pending` | 删除所有待办事项 | 删除数量 |
| DELETE | `/api/todos?status=all` | 删除所有可见事项 | 删除数量 |

表中的 1 可换成任意有效编号。单条 PATCH 可以同时传入 `done` 和 `tag`，例如 `{"done":true,"tag":"已交"}`。至少传一个字段，不能使用 null。批量 PATCH 只接受 `done`。请求体不接受未声明字段。

批量操作返回 `{"affected":2}` 这样的对象。再次设为相同状态不会重复计数。批量 DELETE 必须显式传入 status，未指定时返回 422。批量操作**不使用分页、关键词和标签限制**。

## 分页与组合筛选

`GET /api/todos` 按 id 从大到小排序，多个条件取交集。总数先按条件统计，再分页。超出最后一页返回空数组。

| 参数 | 默认值 | 规则 |
| --- | --- | --- |
| status | all | all 全部、pending 待办、done 已完成 |
| q | 空串 | 标题子串匹配，ASCII 字母忽略大小写，% 和 _ 按普通字符处理 |
| tag | 省略 | 精确匹配，省略时不限标签，传空串只查无标签 |
| page | 1 | 页号，1 到 1000000000 |
| size | 10 | 每页 1 到 100 项 |

假设仅有上面的示例记录，调用 `GET /api/todos?status=pending&q=python&tag=学习&page=1&size=8` 后得到以下结果。实际请求中的中文应按 UTF-8 进行 URL 编码。

```json
{
  "items": [{"id":1,"title":"复习 Python","tag":"学习","done":false}],
  "total": 1,
  "page": 1,
  "size": 8
}
```

网页将 `#数字` 解释为按 id 查询，直接调用详情接口。API 的 q 参数始终用于标题搜索。

## 错误处理

- **404** 表示指定编号不存在或已经删除。查询、修改以及重复删除均返回 `{"detail":"事项不存在或已删除"}`。
- **422** 表示参数校验失败。例如标题全是空白、页号为零、状态非法或未指定批量删除范围。响应的 detail 可能是错误说明字符串，也可能是含 loc、msg、type 等字段的校验错误列表。

## PowerShell 调用示例

下面的示例只修改并删除本次新增的记录。若需测试整表操作，运行 `test_api.py`，它使用独立数据库。

```powershell
$url = 'http://127.0.0.1:8000/api/todos'
$json = 'application/json; charset=utf-8'
$body = [Text.Encoding]::UTF8.GetBytes('{"title":"复习 Python","tag":"学习"}')
$item = Invoke-RestMethod -Method Post -Uri $url -ContentType $json -Body $body
$one = "$url/$($item.id)"
Invoke-RestMethod -Method Patch -Uri $one -ContentType $json -Body '{"done":true}'
Invoke-RestMethod -Uri "$($url)?status=done&q=python&page=1&size=8"
Invoke-RestMethod -Method Delete -Uri $one
```
