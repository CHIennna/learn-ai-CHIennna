# Python 学习笔记

范围：Python 基础、数据容器、函数与文件、异常和模块、正则表达式、列表推导式、类型注释、装饰器、生成器、可视化、面向对象、MySQL。

## 学习路线

1. **基础语法**：变量、类型、输入输出、分支与循环。
2. **数据容器**：列表、元组、字符串、集合、字典及其转换。
3. **函数与文件**：传参、返回值、匿名函数、读写文件。
4. **工程基础**：异常、模块、包、第三方库。
5. **应用方向**：JSON、pyecharts、面向对象、数据库。
6. **进阶基础**：正则表达式、列表推导式、类型注释、装饰器、生成器与常见容器复杂度。

# Python 基础

## 变量、类型与转换

Python 常见基本类型：

| 类型       | 示例            | 说明               |
| ---------- | --------------- | ------------------ |
| `int`      | `12`            | 整数               |
| `float`    | `14.514`        | 浮点数             |
| `str`      | `"hello"`       | 字符串             |
| `bool`     | `True`、`False` | 布尔值，首字母大写 |
| `NoneType` | `None`          | 表示“没有值”       |

```python
a = str(11)          # "11"
b = int(14.514)      # 14：直接转 int 会截断小数部分
c = round(14.514)    # 15：舍入到最近整数，恰好居中时通常取偶数

print(type(a), type(b), c)
```

常用转换：`int(x)`、`float(x)`、`str(x)`、`bool(x)`。

## 运算符与字符串

```python
print(7 // 2)   # 整除
print(7 % 2)    # 取余
print(2 ** 3)   # 幂运算
```

- 字符串可用单引号或双引号包裹；若内容含一种引号，可使用另一种包裹。
- 转义字符使用**反斜杠** `\`，例如 `\n`（换行）、`\t`（制表符）。
- 字符串不能直接和数字用 `+` 拼接，应先转换：`"age=" + str(18)`。

### 字符串格式化

旧式占位：

```python
name1, name2 = "ichima", "hachimi"
message = "学 IT 就来 %s 和 %s" % (name1, name2)
price = 11.345
print("%7.2f" % price)  # 总宽度至少 7，保留 2 位小数
```

推荐使用 f-string：

```python
name, year, price = "基米", 1999, 9.99
print(f"我是{name}，成立于 {year} 年，股价为 {price:.2f}")
print(f"1 + 1 = {1 + 1}")
```

## 输入、输出与流程控制

```python
name = input("请输入姓名：")  # input 的结果始终是 str
age = int(input("请输入年龄："))
print(f"你好，{name}", end=" ")  # end 控制结尾字符
print("下一段内容")
```

```python
if age >= 18:
    print("成年")
elif age >= 0:
    print("未成年")
else:
    print("年龄输入有误")
```

```python
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(5, 10, 2): # 5, 7, 9
    print(i)

i = 0
while i < 3:
    i += 1
```

随机整数：

```python
import random
num = random.randint(1, 10)  # 含两端
```

# 数据容器与字符串

## 五类容器

| 容器    | 字面量示例 | 有序/可下标 | 可重复     | 可修改 | 典型用途               |
| ------- | ---------- | ----------- | ---------- | ------ | ---------------------- |
| `list`  | `[1, 2]`   | 是          | 是         | 是     | 一组可变数据           |
| `tuple` | `(1, 2)`   | 是          | 是         | 否     | 固定记录、函数多返回值 |
| `str`   | `"abc"`    | 是          | 是         | 否     | 文本                   |
| `set`   | `{1, 2}`   | 否          | 否         | 是     | 去重、集合运算         |
| `dict`  | `{"a": 1}` | 按键访问    | 键不可重复 | 是     | 键值映射               |

**Python 与 C++ STL 容器对照**

| C++ STL          | Python                | 主要用途       |
| ---------------- | --------------------- | -------------- |
| `vector`         | `list`                | 动态数组       |
| `pair`           | `tuple`               | 二元组、多元组 |
| `stack`          | `list`                | 栈             |
| `queue`          | `deque`               | 队列           |
| `deque`          | `deque`               | 双端队列       |
| `unordered_map`  | `dict`                | 哈希映射       |
| `unordered_set`  | `set`                 | 哈希集合       |
| `priority_queue` | `heapq`               | 优先队列       |
| `map`            | 无直接对应内置容器    | 有序映射       |
| `list`           | 无直接对应内置容器    | 双向链表       |
| `multiset`       | `Counter`（部分功能） | 重复元素计数   |
| `lower_bound`    | `bisect_left`         | 二分查找       |
| `upper_bound`    | `bisect_right`        | 二分查找       |

## 列表 `list`/ 栈 / 队列

```python
names = ["itheima", 666, True]
names[0] = "tudou"          # 修改
names.insert(1, "new")      # 按下标插入
names.append([4, 5])         # 将整个对象作为一个元素追加
names.extend([6, 7])         # 逐个追加多个元素
first = names.pop(0)         # 删除并返回指定位置元素
names.remove(True)           # 删除第一个匹配元素
names.clear()                # 清空
```

常用查询：`lst.index(x)`、`lst.count(x)`、`len(lst)`。

排序区别：

```python
nums = [3, 1, 2]
nums.sort()                  # 原地排序，返回 None
new_nums = sorted(nums)      # 返回新列表，原列表不变
desc = sorted(nums, reverse=True)
```

### 列表的下标、删除与复制

列表可以理解为 C++ 中的 `vector`，不过 Python 列表允许不同类型的元素共存。下标从 0 开始，负下标从末尾开始计算。

```python
a = [10, 20, 30, 40]
print(a[-1])       # 40
print(a[1:3])      # [20, 30]，左闭右开
x = a.pop(1)       # x = 20，a = [10, 30, 40]
```

`pop(i)` 按下标删除并返回元素，`remove(x)` 按数值删除第一次出现的 x，找不到会报错。删除过程中列表长度和下标都会改变，因此不要一边正序遍历一边删除。

```python
a = [3, "hello", 1, "world", 2]
ans = []
for x in a:
    if type(x) == int:
        ans.append(x)
ans.sort()
print(ans)         # [1, 2, 3]
```

如果必须原地删除，则可以从后向前遍历。输出列表用 `print(ans)`，输出空格分隔的元素用 `print(*ans)`。

```python
a = [1, 2, 3]
b = a              # 只是让 b 指向同一个列表
c = a.copy()       # 创建新的外层列表
b.append(4)
print(a)           # [1, 2, 3, 4]
print(c)           # [1, 2, 3]
```

`copy()` 和 `a[:]` 都是浅复制。

**初始化二维列表**时尤其要注意：

```python
n, m = 3, 4
a = [[0]*m for _ in range(n)]
a[0][0] = 1        # 只修改第一行
```

不能用 `[[0]*m]*n` 来创建需要独立修改的各行，因为它重复的是同一个内部列表的引用。

常见复杂度：按下标访问 O(1)，尾部 append 均摊 O(1)，中间插入或删除 O(n)，成员查找 O(n)，排序 O(n log n)。

下表是C++和Py的输入对照。

| 场景           | C++              | Python                                 |
| -------------- | ---------------- | -------------------------------------- |
| 输入一个整数   | `cin>>n;`        | `n = int(input())`                     |
| 输入两个整数   | `cin>>n>>m;`     | `n,m = map(int,input().split())`       |
| 输入整数数组   | 循环 `cin>>a[i]` | `a = list(map(int,input().split()))`   |
| 输入浮点数数组 | 循环读取         | `a = list(map(float,input().split()))` |
| 输入字符串数组 | 循环读取         | `a = input().split()`                  |

### 列表推导式（List Comprehension）

列表推导式是将创建列表、循环、筛选和添加元素合并起来的写法。先理解普通循环，再进行简化。

```python
ans = []
for x in range(1, 6):
    if x % 2 == 0:
        ans.append(x*x)

# 等价写法
ans = [x*x for x in range(1, 6) if x % 2 == 0]
print(ans)         # [4, 16]
```

基本结构为 `[表达式 for 变量 in 可迭代对象 if 条件]`。末尾的 if 用于筛选，可省略。若需要对每个元素二选一，则使用条件表达式放在 for 前面：

```python
a = [-2, 3, -1, 4]
b = [x if x >= 0 else 0 for x in a]  # [0, 3, 0, 4]
```

常见应用是读取数组、初始化二维数组、筛选元素。

初始化二维 DP、邻接表、二维访问数组，都使用列表推导式。

```py
g = [[] for _ in range(n + 1)]

vis = [[False] * m for _ in range(n)]

dp = [[float('-inf')] * (m + 1) for _ in range(n + 1)]
```

### 栈

```py
st=[]
st.append(10)
st.append(20)
print(st[-1])
st.pop()
```

### 队列

```py
from collections import deque
q=deque()
q.append(10)
q.append(20)
print(q[0])
q.popleft()
```

不要使用 `list.pop(0)` 模拟普通队列，因为其时间复杂度为 O(n)。

## 元组tuple、字符串str与序列切片[]

```python
t = (1, 2, 3)
one_item = ("hello",)  # 单元素元组必须有逗号
empty = ()
```

元组和字符串不可直接修改。

元组中嵌套的可变对象可修改。

字符串常用方法：

```python
s = "  ha ji mi  "
print(s.strip())               # 去首尾空白
print("a-b-c".split("-"))    # ['a', 'b', 'c']
print("hello".replace("l", "L"))  # 返回新字符串
print("banana".count("an"))
```

`strip(chars)` 删除的是首尾出现的**任意字符集合**，而非完整子串：`"123421".strip("12")` 的结果为 `"34"`。

列表、元组、字符串都是序列，可切片：

```python
s = "0123456"
print(s[1:5])    # 1234，不含结束下标 5
print(s[::2])    # 0246
print(s[::-1])   # 倒序
```

切片产生新对象，不会修改原序列。

## 集合set与字典dict

### 集合 `set`

```python
a = {1, 2, 3}
b = {2, 3, 4}
a.add(5)
a.remove(5)              # 不存在5会报 KeyError
item = a.pop()           # 移除并返回任意一个元素（不是随机抽样接口）
print(a.difference(b))   # 差集：a 有、b 没有
a.difference_update(b)   # 原地移除与 b 重合的元素
print(a.union(b))        # 并集
```

集合没有固定顺序，通常用 `for` 遍历。

### 字典 `dict`

哈希表

```python
scores = {"周": {"语文": 90, "数学": 95}}
print(scores["周"]["语文"])

scores["李"] = 88       # 新增
scores["李"] = 91       # 更新
value = scores.pop("李") # 删除并返回值

for key, value in scores.items():
    print(key, value)
```

常用方法：`d.keys()`、`d.values()`、`d.items()`、`d.clear()`、`len(d)`。

### 字典的频次统计与排序

字典类似 C++ 的 `unordered_map`，但访问一个不存在的键不会自动初始化，而是抛出 `KeyError`。

统计频次时可以先判断键是否存在：

```python
a = [1, 2, 2, 3, 1]
cnt = {}
for x in a:
    if x not in cnt:
        cnt[x] = 0
    cnt[x] += 1
print(cnt)         # {1: 2, 2: 2, 3: 1}
```

也可以用 `cnt[x] = cnt.get(x, 0) + 1`，其中 get 的第二个参数是找不到键时的默认返回值，并不会自动插入该键。`in` 默认检查键，不是值。

```python
for k, v in cnt.items():
    print(k, v)

for k in sorted(cnt):
    print(k, cnt[k])
```

字典保留插入顺序，而不是按键值排序。`sorted(cnt)` 返回排序后的键列表。

字典的键必须可哈希，例如整数、字符串、由可哈希对象组成的元组；列表不能作为键。

查找、插入和删除平均为 O(1)，遍历为 O(n)。

### 优先队列

C++ 默认是大根堆，Python 的 `heapq` 默认是小根堆。

```py
import heapq

q=[]

heapq.heappush(q,10)
heapq.heappush(q,20)
heapq.heappush(q,5)

print(q[0])             # 5
print(heapq.heappop(q)) # 5
```



## 常见类型转换与通用操作

```python
s = "hello"
chars = list(s)            # ['h', 'e', 'l', 'l', 'o']
words = "a b c".split()   # ['a', 'b', 'c']

"".join(chars)            # 'hello'：join 是字符串的方法
tuple([1, 2, 3])
set([1, 1, 2])             # {1, 2}
dict([("a", 1), ("b", 2)])
```

`max()`、`min()`、`len()`、`sorted()` 可用于合适的可迭代对象。`sorted()` 总是返回列表；字符串比较遵循 Unicode 编码顺序。

---

## 正则表达式 re

普通字符串方法适合匹配固定内容，而正则表达式适合匹配具有共同规律的文本。例如从 `"H12O6"` 中找出所有数字，不必提前知道数字具体是什么，只需要描述“一个或多个数字”的规律。

```python
import re
s = "H12O6"
print(re.findall(r"\d+", s))  # ['12', '6']
```

字符串前加 r 表示原始字符串，避免 Python 字符串转义与正则表达式的反斜杠混淆。

| 表达式   | 含义                               |
| -------- | ---------------------------------- |
| `\d`     | 数字字符                           |
| `\w`     | 字母、数字、下划线等单词字符       |
| `\s`     | 空白字符                           |
| `.`      | 默认匹配除换行外任意字符           |
| `[A-Z]`  | 一个大写英文字母                   |
| `[^0-9]` | 一个非 ASCII 数字字符              |
| `*`      | 前一项重复零次或多次               |
| `+`      | 前一项重复一次或多次               |
| `?`      | 前一项重复零次或一次               |
| `{n,m}`  | 前一项重复 n 到 m 次               |
| `^`、`$` | 字符串起始、结束位置（受模式影响） |
| `()`     | 分组并捕获                         |
| `a\|b`   | 匹配 a 或 b                        |

re常用的五个函数：

findall 找到所有匹配内容

search 寻找第一个匹配内容

match 从字符串开头匹配

fullmatch 整个字符串必须符合规则

sub 替换匹配内容

常用接口：

```python
import re
s = "abc123 def45"
print(re.findall(r"\d+", s))     # ['123', '45']
print(re.search(r"\d+", s).group())  # 123
print(re.match(r"\d+", s))       # None，只从开头匹配
print(re.fullmatch(r"\d+", "123") is not None)  # True
print(re.sub(r"\d+", "X", s))    # abcX defX
print(re.split(r"\s+", s))       # ['abc123', 'def45']
```

search、match、fullmatch 找不到时返回 None，所以应先判断结果是否存在，再调用 group()。例如化学式中不含括号的部分可以用捕获组解析：

```python
import re
s = "C6H12O6"
for element, number in re.findall(r"([CHO])([0-9]*)", s):
    count = int(number) if number else 1
    print(element, count)
```

这里第一组匹配元素，第二组匹配其后的数字，数字为空时默认数量为 1。

- **为什么正则表达式前面经常有 r**

`r` 表示原始字符串（Raw String）。

# 函数、文件与工程基础

## 函数

```python
def test_return():
    return 1, "hello"

x, text = test_return()  # 多返回值实际为元组解包
```

### 参数类型

```python
def user_info(name, age, gender="男"):  # 位置参数、关键字参数、默认参数
    print(name, age, gender)

user_info("小米", age=20)

def collect_args(*args):       # 不定长位置参数：元组
    print(args)

def collect_kwargs(**kwargs):  # 不定长关键字参数：字典
    print(kwargs)
```

默认参数必须放在非默认参数之后。函数无显式 `return` 时，默认返回 `None`。

### `global`

```python
num = 100

def change_num():
    global num
    num = 500

def compute(func):
    return func(1, 2)

print(compute(lambda x, y: x + y))
```

`global` 会使函数内赋值修改全局变量，应谨慎使用；优先通过参数和返回值传递数据。`lambda` 适合短小的单表达式函数。

## 文件读写

```python
from pathlib import Path

path = Path("data.txt")
with path.open("r", encoding="utf-8") as f:
    content = f.read()       # 文本模式下 num 通常是字符数
    # lines = f.readlines()  # 所有行组成的列表
    # line = f.readline()    # 读取一行
```

推荐使用 `with`，离开代码块后文件会自动关闭。

```python
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")     # w：覆盖写入；原文件内容会清空

with open("data.txt", "a", encoding="utf-8") as f:
    f.write("追加的一行\n") # a：追加写入
```

写入会先进入缓冲区；`close()` 会自动刷新。通常用 `with` 即可，无须手动 `flush()`。

## 异常处理

```python
try:
    value = 1 / 0
except ZeroDivisionError as exc:
    print(f"除零错误：{exc}")
except (TypeError, ValueError) as exc:
    print(f"输入错误：{exc}")
except Exception as exc:
    print(f"未预期错误：{exc}")
else:
    print("没有异常时执行")
finally:
    print("无论是否异常都会执行")
```

异常会沿调用栈向上传递。只捕获能处理的异常；不要用空的 `except:` 静默吞掉错误。

## 模块、包

```python
import time
time.sleep(1)

from time import sleep
sleep(1)

import math as m
print(m.sqrt(9))
```

- **模块**：一个 `.py` 文件。
- **包**：用于组织模块的目录。现代 Python 支持命名空间包，但常规项目仍会放置 `__init__.py`。
- `from module import *` 不推荐；它会污染命名空间。若使用，可用模块内 `__all__` 限制可导出的名称。

```python
def main():
    print("仅在直接运行此文件时执行")

if __name__ == "__main__":
    main()
```

## Type Hint 类型注释

### 基础类型注解

类型注释的意义是说明变量、参数以及返回值预期属于什么类型，让代码更容易阅读，也方便编辑器发现潜在的类型错误。它不会像 C++ 的变量声明那样自动限制变量的类型。

Python 的类型注释默认不会强制执行运行时类型检查。

```
def add(a: int,b: int) -> int:
    return a+b

print(add("Hello","World"))
```

仍然可以输出：

```
HelloWorld
```

尽管这不符合类型注释所表达的接口约定。

### **容器类型注释**

可以直接对照 C++ STL。

| C++                   | Python            |
| --------------------- | ----------------- |
| `vector<int>`         | `list[int]`       |
| `vector<string>`      | `list[str]`       |
| `map<string,int>`     | `dict[str,int]`   |
| `set<int>`            | `set[int]`        |
| `pair<int,string>`    | `tuple[int,str]`  |
| `vector<vector<int>>` | `list[list[int]]` |

### **Optional 与 Union**

 Union。

```py
from typing import Union
def show(value: Union[int,str]) -> None:
    print(value)
```

表示 value 可以是 int，也可以是 str。

**Optional**

Optional 表示某个值可以是指定类型，也可以是 None。

```py
from typing import Optional
def find_student(id: int) -> Optional[str]:
    if id==1:
        return "Tom"
    return None
```

以下三种类型表达等价：

```py
Optional[str]
Union[str,None]
str | None
```

### **Literal：限定具体取值**

Literal 不只是限定类型，而是限定允许的具体值。

```py
from typing import Literal
def set_status(
    status: Literal["Normal","Poison","Burn"]
) -> None:
    print(status)
```

表示静态类型检查时，期望 status 是三个指定字符串之一。对照 C++，这与使用 enum 限定取值范围的设计目的有些相似，但 Literal 本身不会在运行时创建枚举类型，也不会自动拒绝非法值。

### **Callable：函数的类型注释**

函数也是对象，因此函数参数也可以进行类型注释。

```
from typing import Callable

def calculate(
    func: Callable[[int,int],int],
    a: int,
    b: int
) -> int:

    return func(a,b)
```

其中：

```
Callable[[int,int],int]
```

表示一个接收两个 int 参数，并返回 int 的可调用对象。

使用：

```
def add(a: int,b: int) -> int:
    return a+b

print(calculate(add,3,4))
```

输出7。

### **TypeVar：类似 C++ 函数模板**

```py
from typing import TypeVar

T=TypeVar("T")

def first(a: list[T]) -> T:
    return a[0]
```

### **前向引用与 future annotations**

```py
from __future__ import annotations
```

## **闭包（Closure）**

闭包是理解装饰器的基础。

```py
def outer(x):

    def inner(y):
        return x+y

    return inner
```

调用：

```py
add10=outer(10)
add20=outer(20)

print(add10(5))
print(add20(5))
```

输出：

```py
15
25
```

outer 已经执行结束，但 inner 仍然能够访问外层函数中的 x。

这就是**闭包**：内部函数引用了外层函数作用域中的变量，并在外层函数结束后仍能使用这些变量。

### **nonlocal 的作用**

如果内部函数需要重新绑定外层函数的变量，就需要使用 nonlocal。

```
def counter():
    count=0

    def add():
        nonlocal count
        count+=1
        return count

    return add

f=counter()

print(f())
print(f())
print(f())
```

输出：

```
1
2
3
```

| 关键字     | 作用                       |
| ---------- | -------------------------- |
| global     | 使用模块全局作用域中的变量 |
| nonlocal   | 使用外层函数作用域中的变量 |
| 无特殊声明 | 普通赋值默认绑定局部变量   |

## *args 与 **kwargs

### `*args`**：接收任意数量的位置参数**

```
def add(*args):
    print(args)
    return sum(args)

print(add(1,2,3,4))
```

输出：

```
(1, 2, 3, 4)
10
```

args 是一个元组。

### `**kwargs`**：接收任意数量的关键字参数**

```py
def show(**kwargs):
    print(kwargs)

show(name="Pikachu",hp=100,attack=30)
```

输出：

```py
{'name': 'Pikachu', 'hp': 100, 'attack': 30}
```

kwargs 是一个字典。

两者可以同时使用：

```py
def test(*args,**kwargs):
    print(args)
    print(kwargs)

test(1,2,3,name="Tom",age=18)
```

输出：

```py
(1, 2, 3)
{'name': 'Tom', 'age': 18}
```

### **参数解包**

定义函数时，星号用于收集参数；调用函数时，星号可以用于展开参数。

```
def add(a,b):
    return a+b

nums=[3,4]

print(add(*nums))
```

相当于：

```
add(3,4)
```

字典同理：

```
data={"a":3,"b":4}

print(add(**data))
```

相当于：

```
add(a=3,b=4)
```

| 写法              | 作用           |
| ----------------- | -------------- |
| `def f(*args)`    | 收集位置参数   |
| `def f(**kwargs)` | 收集关键字参数 |
| `f(*items)`       | 展开位置参数   |
| `f(**data)`       | 展开关键字参数 |

## Decorator 装饰器

装饰器本质上是一种对函数进行包装的机制。

完整版本通常这样编写：

```
from functools import wraps

def decorator(func):

    @wraps(func)
    def wrapper(*args,**kwargs):

        print("开始执行")

        result=func(*args,**kwargs)

        print("执行结束")

        return result

    return wrapper
```

使用：

```
@decorator
def add(a,b):
    return a+b

print(add(3,4))
```

输出：

```
开始执行
执行结束
7
```

这里最重要的三部分：

```
def wrapper(*args,**kwargs):
```

接收原函数所需要的各种参数。

```
result=func(*args,**kwargs)
```

将所有参数转发给原函数。

```
return result
```

保留原函数的返回值。



## Generator 生成器与 yield

普通函数执行到 return 时结束，而生成器函数执行到 yield 时会暂时停止，将一个值交给调用者，并保留当前执行位置和局部变量。下一次请求数据时从暂停处继续执行。

```python
def numbers(n):
    for i in range(n):
        yield i

g = numbers(3)
print(next(g))     # 0
print(next(g))     # 1
print(next(g))     # 2
# 再 next(g) 会抛出 StopIteration
```

调用 `numbers(3)` 时得到的是生成器对象，而不是列表，函数体也尚未开始执行。for 循环会自动获取下一个值，并在生成器耗尽时结束循环。

```python
for x in numbers(3):
    print(x)
```

生成器表达式与列表推导式的区别：

```python
a = [x*x for x in range(5)]  # 一次性生成列表
b = (x*x for x in range(5))  # 生成器，按需产生数据
print(list(b))               # [0, 1, 4, 9, 16]
print(list(b))               # []，已经耗尽
```

生成器适合逐个处理大量数据，例如逐行读文件、产生序列。它不支持普通列表的下标访问，也通常不能直接使用 len。

## lambda

```py
lambda 参数列表: 返回表达式
```

### 不同参数的lambda

```py
# 无参数
f = lambda: 10
print(f())  # 10

# 单个参数
f = lambda x: x*x
print(f(3))  # 9

# 多个参数
f = lambda x,y: x+y
print(f(3,5))  # 8

# 默认参数
f = lambda x,y=10: x+y
print(f(5))  # 15
```

### 在自定义排序的使用

C++ 的比较函数告诉程序两个元素谁排在前面，而 Python 的 `key` 告诉程序按照什么值进行排序。

### **按照绝对值排序**

```py
a = [-5, 2, -1, 4, -3]
a.sort(key=lambda x: abs(x))
print(a)
```

输出：

```
[-1, 2, -3, 4, -5]
```

### **对二元组按照第二个元素排序**

相当于 C++ 中的 `vector<pair<int,int>>`。

```py
a = [(1,30), (2,10), (3,20)]
a.sort(key=lambda x: x[1])
print(a)
```

### **多关键字排序**

第一关键字升序，第二关键字降序。降序直接加负号就好。

```py
a = [(2,30), (1,20), (1,50), (2,10)]
a.sort(key=lambda x: (x[0],-x[1]))
print(a)
```

输出：

```
[(1,50), (1,20), (2,30), (2,10)]
```

Python 元组默认按照字典序比较，因此可以直接返回一个元组作为排序依据。

| 排序要求                   | Python 写法                  |
| -------------------------- | ---------------------------- |
| 第一项升序                 | `key=lambda x:x[0]`          |
| 第一项降序                 | `key=lambda x:-x[0]`         |
| 第二项升序                 | `key=lambda x:x[1]`          |
| 先第一项升序，再第二项升序 | `key=lambda x:(x[0],x[1])`   |
| 先第一项升序，再第二项降序 | `key=lambda x:(x[0],-x[1])`  |
| 两项均降序                 | `key=lambda x:(-x[0],-x[1])` |

### **配合 map 使用**

将所有元素平方：

```py
a = [1,2,3,4,5]
b = list(map(lambda x:x*x,a))
print(b)
```

输出：

```
[1,4,9,16,25]
```

等价于列表推导式：

```py
b = [x*x for x in a]
```

甚至可以让 `map` 同时接收两个数组：

```py
a = [1,2,3]b = [4,5,6]c = list(map(lambda x,y:x+y,a,b))print(c)  # [5,7,9]
```

### **配合 filter 使用**

`filter()` 用于筛选满足条件的元素。

例如筛选所有偶数：

```
a = [1,2,3,4,5,6]b = list(filter(lambda x:x%2==0,a))print(b)
```

输出：

```
[2,4,6]
```

等价于：

```
b = [x for x in a if x%2==0]
```

注意两者的区别：

- `map`：对元素进行转换。
- `filter`：对元素进行筛选。

### **配合 max 和 min 使用**

找出第二项最大的元组：

```
a = [(1,30),(2,50),(3,20)]ans = max(a,key=lambda x:x[1])print(ans)  # (2,50)
```

找出绝对值最小的元素：

```
a = [-5,-2,3,4]ans = min(a,key=lambda x:abs(x))print(ans)  # -2
```

注意，返回的是原本的元素，而不是 `key` 计算出的值。

### **Lambda 的局限性**

Python 的 Lambda 只能包含一个表达式，不能像 C++ 一样在函数体中编写多条语句。

例如，下面的 C++ 写法：

```cpp
auto f=[](int x,int y){
    int sum=x+y;
    sum*=2;
    return sum;
};
```

Python 可以简化为：

```py
f = lambda x,y: (x+y)*2
```

但如果逻辑比较复杂，涉及循环、多次赋值等操作，就应该使用 `def` 定义普通函数

# JSON 与可视化

## JSON

JSON 常用于数据交换；JSON 对象的键和值中字符串必须使用双引号。

```python
import json

data = [{"name": "tudou", "age": 16}, {"name": "lihua", "age": 17}]
json_text = json.dumps(data, ensure_ascii=False)
restored = json.loads(json_text)
```

- `json.dumps()`：Python 对象 → JSON 字符串。
- `json.loads()`：JSON 字符串 → Python 对象。

## pyecharts 入门

```python
from pyecharts.charts import Line
from pyecharts.options import LabelOpts, LegendOpts, TitleOpts

line = Line()
line.add_xaxis(["China", "USA", "UK"])
line.add_yaxis("GDP", [30, 20, 10], label_opts=LabelOpts(is_show=False))
line.set_global_opts(
    title_opts=TitleOpts(title="GDP 展示", pos_left="center"),
    legend_opts=LegendOpts(is_show=True),
)
line.render("gdp.html")
```

地图示例：

```python
from pyecharts.charts import Map
from pyecharts.options import VisualMapOpts

data = [("北京", 199), ("福州", 299), ("杭州", 399)]
chart = Map()
chart.add("测试地图", data, "china")
chart.set_global_opts(visualmap_opts=VisualMapOpts(is_show=True))
chart.render("map.html")
```

# 面向对象程序设计

## 类、对象与构造方法

class,self,`__init__`

### 从C++迁移到Python

Python 不需要提前声明成员变量，也不需要书写成员函数的返回类型。

```cpp
class Person{
public:
    string name;
    int age;

    Person(string n,int a)
        :name(n),age(a){}

    void show(){
        cout<<name<<" "<<age;
    }
};

Person p("Tom",18);
p.show();
```

```python
class Person:
    def __init__(self,n,a):
        self.name=n
        self.age=a

    def show(self):
        print(self.name,self.age)

p=Person("Tom",18)
p.show()
```

self 对应 C++ 中的 this 所表达的当前对象，不过 Python 需要显式地将它写在实例方法的参数列表中。

C++ 必须在类中提前声明成员变量，而普通 Python 类可以动态添加属性。先给出init声明了所有变量的代码

```python
class Student:
    def __init__(self, name: str, age: int, tel: str):
        self.name = name
        self.age = age
        self.tel = tel

    def introduce(self) -> str:
        return f"我是 {self.name}，今年 {self.age} 岁"

stu = Student("jay", 31, "请使用脱敏号码")
print(stu.introduce())
```

- **类**是对象的蓝图；**对象**是依据类创建的实例。
- 属性写在 `self.属性名` 上；实例方法第一个参数用于接收当前实例，通常命名为 `self`。
- 调用 `stu.introduce()` 时，不需要手动传入 `self`。

动态添加的代码。通常仍建议在 `__init__` 中统一初始化实例属性，使代码结构更加清晰。

```python
class Person:
    def __init__(self,name):
        self.name=name

p1=Person("Tom")
p2=Person("Jack")

p1.age=18
```

### **对象引用**

C++ 中：

```
Person p2=p1;
```

通常会创建一个新的对象，并调用拷贝构造函数。

Python 中：

```
p2=p1
```

不会创建新对象，而是让两个变量引用同一个对象。

### **实例属性与类属性**

对应 C++ 中普通数据成员与 static 静态数据成员。

```cpp
class Person{
public:
    static int count;
    int age;

    Person(int a):age(a){
        count++;
    }
};

int Person::count=0;
```

```python
class Person:
    count=0

    def __init__(self,age):
        self.age=age
        Person.count+=1
```

- `count=0`：定义在类内部、方法外部，属于类属性。
- `self.age=age`：定义在实例上，属于实例属性。

#### **self.count+=1 为什么可能是错的？**

假设我们希望统计创建过的对象总数。

```py
class Person:
    count=0

    def __init__(self):
        self.count+=1

p1=Person()
p2=Person()

print(Person.count)
print(p1.count)
print(p2.count)
```

输出：

```
0
1
1
```

并不是预期的2。

因为对于这里的整数属性：

```py
self.count+=1
```

可以理解为：

```py
self.count=self.count+1
```

右侧读取类属性0，左侧却创建了一个值为1的实例属性。

正确写法：

```py
class Person:
    count=0

    def __init__(self):
        Person.count+=1
```

### **可变类型的类属性**

项目考点。

```
class Pokemon:
    skills=[]

    def __init__(self,name):
        self.name=name

    def add_skill(self,skill):
        self.skills.append(skill)

p1=Pokemon("Pikachu")
p2=Pokemon("Charmander")

p1.add_skill("Thunderbolt")
p2.add_skill("Flamethrower")

print(p1.skills)
print(p2.skills)
```

输出：

```
['Thunderbolt', 'Flamethrower']
['Thunderbolt', 'Flamethrower']
```

两个 Pokemon 居然拥有完全相同的技能列表。

因为 skills 是一个类属性，而且 list 是可变对象，两个实例读取到的是同一个列表。

正确写法：

```py
class Pokemon:
    def __init__(self,name):
        self.name=name
        self.skills=[]

    def add_skill(self,skill):
        self.skills.append(skill)
```

每次执行 `__init__` 都会创建一个新的列表。

## **实例方法、类方法与静态方法**

实例方法使用场景：需要读取或修改某个对象自己的属性，例如扣除生命值、释放技能、恢复生命值。

类方法使用 `@classmethod` 修饰，第一个参数通常写成 cls。

```py
class Pokemon:
    count=0

    def __init__(self):
        Pokemon.count+=1

    @classmethod
    def get_count(cls):
        return cls.count
```

调用：

```py
p1=Pokemon()
p2=Pokemon()

print(Pokemon.get_count())
```

输出2。

使用 cls，可以让继承来的类方法自动适配当前调用它的类。

静态方法使用 `@staticmethod` 修饰，不会自动接收 self 或 cls。

```py
class Pokemon:
    count=0

    def __init__(self,hp,attack,defense):
        self.hp=hp
        self.attack=attack
        self.defense=defense
        Pokemon.count+=1

    # 实例方法
    def attack_target(self,target):
        damage=self.calculate_damage(
            self.attack,target.defense
        )
        target.hp=max(0,target.hp-damage)

    # 类方法
    @classmethod
    def get_count(cls):
        return cls.count

    # 静态方法
    @staticmethod
    def calculate_damage(attack,defense):
        return max(1,attack-defense)
```



## **封装、property 与名称改写**

这一章对应 C++ 中的 private、protected、public，以及 getter 和 setter。

### Python 中的三种属性命名

```py
class Person:
    def __init__(self):
        self.name="Tom"
        self._age=18
        self.__salary=5000
```

| 写法            | 含义                                  | 类外直接访问       |
| --------------- | ------------------------------------- | ------------------ |
| `self.name`     | 公有属性                              | 可以               |
| `self._age`     | 非公开属性，类似 protected 的使用约定 | 可以，但不推荐     |
| `self.__salary` | 触发名称改写的属性                    | 原名称不能直接访问 |

### **双下划线与名称改写**

为什么不能直接访问 `__salary`？

实际上 Python 将这个属性的名称进行了改写。

```py
class Person:
    def __init__(self):
        self.__salary=5000

p=Person()

print(p.__dict__)
```

输出：

```py
{'_Person__salary': 5000}
```

下面的写法实际上仍然能够访问这个属性：

```py
print(p._Person__salary)
```

输出5000。

这称为 Name Mangling（名称改写），主要用于避免继承过程中发生意外的属性名称冲突。

### **`@property`**：将方法变成属性访问接口

在保留 getter 和 setter 功能的同时，像访问普通属性一样使用它们。这就是 property。

```py
class Pokemon:
    def __init__(self,hp):
        self._hp=hp

    @property
    def hp(self):
        return self._hp
```

使用：

```py
p=Pokemon(100)
print(p.hp)
```

输出100。注意，不需要写括号。

因为 `@property` 将 hp 定义成了一个受管理的属性。

当访问 `p.hp` 时，Python 会自动执行对应的 getter 方法。

- **`@hp.setter`**：**控制属性修改**

继续完善代码：

```py
class Pokemon:
    def __init__(self,hp):
        self._hp=hp

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self,value):
        self._hp=max(0,value)
```

现在可以直接写：

```py
p=Pokemon(100)
p.hp=-20
print(p.hp)
```

输出0。

注--需要区分对外访问的属性名 hp 与内部实际存储数据的属性名 `_hp`。

## **继承、super() 与 MRO**

Python 不需要指定 public、protected、private 继承方式。

如果派生类暂时不需要添加任何内容，可以使用 pass：

```py
class Person:
    def show(self):
        print("Person")

class Student(Person):
    def study(self):
        print("Studying")
```

### 父类初始化和super

```py
class Person:
    def __init__(self,age):
        self.age=age

class Student(Person):
    def __init__(self,age,score):
        super().__init__(age)
        self.score=score
```

**Python 不会自动调用父类的初始化方法**

```py
class Person:
    def __init__(self):
        self.age=18

class Student(Person):
    def __init__(self):
        self.score=95

s=Student()

print(s.score)
print(s.age)
```

输出95，随后抛出 AttributeError。

因为 Student 重写了 `__init__`，但没有调用 Person 的 `__init__`，所以 age 从未被创建。

但是，如果子类没有定义自己的初始化方法：

```py
class Student(Person):
    pass

s=Student()

print(s.age)
```

就会继承父类的初始化方法，正常输出18。

### **方法重写（Override）**

在 C++ 中，要实现运行时多态，需要将基类方法声明为 virtual。Python 普通实例方法不需要额外声明 virtual。

```py
class Pokemon:
    def attack(self):
        print("普通攻击")

class Pikachu(Pokemon):
    def attack(self):
        print("十万伏特")

class Charmander(Pokemon):
    def attack(self):
        print("喷射火焰")
```

调用：

```py
pokemons=[Pokemon(),Pikachu(),Charmander()]

for p in pokemons:
    p.attack()
```

输出：

```py
普通攻击
十万伏特
喷射火焰
```

### **重写与复用父类方法**

有时候我们并不希望完全替换父类方法，而是希望在父类行为的基础上增加功能。

```
class Pokemon:
    def attack(self):
        print("准备攻击")

class Pikachu(Pokemon):
    def attack(self):
        super().attack()
        print("释放十万伏特")

p=Pikachu()
p.attack()
```

输出：

```
准备攻击
释放十万伏特
```

在这个场景下：

```
super().attack()
```

类似于 C++ 中的：

```
Pokemon::attack();
```

但涉及多重继承时，两者就不完全等价了。

### **多重继承**

```py
class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C(A,B):
    pass

c=C()
c.show()
```

回忆 C++ 中的情况：

```cpp
class C:public A,public B{};
```

如果 A、B 都有 show()，那么 `c.show()` 会产生二义性。

Python 则会按照既定的方法解析顺序寻找方法，不会仅仅因为两个父类具有同名方法就报二义性错误。

这个顺序称为 MRO。

### **MRO（Method Resolution Order）**

即为方法解析顺序

```py
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B,C):
    pass
```

简单的菱形继承结构。

可以直接查看 D 的 MRO：

```py
print(D.mro())
```

输出：

```py
['D', 'B', 'C', 'A', 'object']
```

注--**super 不一定调用直接父类。**super() 的真正作用是沿当前实例所属类的 MRO，从当前方法所在类之后继续查找，而不是简单地寻找当前类的直接父类。

## **多态、鸭子类型与抽象基类**

Python 普通实例方法默认支持动态分派，因此不需要 virtual。

### **鸭子类型（Duck Typing）**

Python 不要求对象一定属于某个指定的类，只要它具有当前操作需要的行为即可。这种思想称为鸭子类型：

如果一个对象的行为符合需求，就可以使用它，而不必关心它具体属于哪个类。

### **ABC 与 abstractmethod**

Python 使用 abc 模块实现抽象基类。

```
from abc import ABC,abstractmethod

class Skill(ABC):

    @abstractmethod
    def use(self,user,target):
        pass
```

对应 C++：

```
class Skill{
public:
    virtual void use(Pokemon& user,
                     Pokemon& target)=0;
};
```

此时：

```
s=Skill()
```

会抛出 TypeError，因为 Skill 是抽象类。

如果派生类没有实现抽象方法：

```
class FireSkill(Skill):
    pass

s=FireSkill()
```

仍然不能创建对象。

必须完成方法重写：

```
class FireSkill(Skill):

    def use(self,user,target):
        print("释放火焰攻击")
```

现在才能正常创建 FireSkill 对象。

## Magic Methods

这一章直接对应 C++ 的运算符重载，但 Python 的魔法方法不仅可以重载运算符，还可以控制对象的输出、索引访问、迭代、函数调用等行为。所谓魔法方法，就是 Python 在执行特定操作时自动调用的特殊方法，通常以双下划线开头和结尾。

### 魔法方法

| 外部操作   | 自动调用的方法         |
| ---------- | ---------------------- |
| `Person()` | `__new__`、`__init__`  |
| `print(p)` | `__str__`              |
| `repr(p)`  | `__repr__`             |
| `a+b`      | `__add__`              |
| `a-b`      | `__sub__`              |
| `a*b`      | `__mul__`              |
| `a==b`     | `__eq__`               |
| `a<b`      | `__lt__`               |
| `len(a)`   | `__len__`              |
| `a[i]`     | `__getitem__`          |
| `a[i]=x`   | `__setitem__`          |
| `a()`      | `__call__`             |
| `x in a`   | `__contains__`（优先） |
| `iter(a)`  | `__iter__`（优先）     |
| `next(a)`  | `__next__`             |
| `bool(a)`  | `__bool__`（优先）     |

上面的对应关系是常见调用路径，部分操作还存在备用机制。

魔法方法的核心思想是：让自定义对象能够像 Python 内置类型一样使用。

```py
class Student:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self):
        return self.name

    def __lt__(self, other):
        return self.age < other.age

    def __eq__(self, other):
        return isinstance(other, Student) and self.age == other.age
```

写一个自定义排序规则：

```python
class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score

    def __lt__(self,other):
        return self.score<other.score

    def __repr__(self):
        return f"{self.name}:{self.score}"


students=[
    Student("Tom",90),
    Student("Jack",75),
    Student("Alice",85)
]

students.sort()

print(students)
```

### **容器相关魔法方法**

假设我们希望设计一个 PokemonTeam 类，让它能够像 list 一样使用。

```py
class PokemonTeam:
    def __init__(self):
        self.members=[]

    def add(self,pokemon):
        self.members.append(pokemon)

    def __len__(self):
        return len(self.members)

    def __getitem__(self,index):
        return self.members[index]

    def __setitem__(self,index,value):
        self.members[index]=value

    def __contains__(self,pokemon):
        return pokemon in self.members
```

使用：

```py
team=PokemonTeam()

team.add("Pikachu")
team.add("Charmander")
team.add("Squirtle")

print(len(team))
print(team[0])

team[1]="Bulbasaur"

print("Bulbasaur" in team)
```

输出：

```py
3
Pikachu
True
```

对应 C++：

| Python         | C++ 类似机制    |
| -------------- | --------------- |
| `__getitem__`  | operator[] 读取 |
| `__setitem__`  | operator[] 修改 |
| `__len__`      | size()          |
| `__contains__` | 成员查找        |

Python 将下标读取和下标赋值拆分成了两个独立的方法，因此不需要像 C++ 那样通过返回引用支持下标赋值。

| 魔法方法      | 参数形式           | 返回值要求  |
| ------------- | ------------------ | ----------- |
| `__str__`     | self               | str         |
| `__repr__`    | self               | str         |
| `__add__`     | self, other        | 运算结果    |
| `__eq__`      | self, other        | 通常为 bool |
| `__lt__`      | self, other        | 通常为 bool |
| `__len__`     | self               | 非负整数    |
| `__getitem__` | self, index        | 对应元素    |
| `__setitem__` | self, index, value | 通常为 None |
| `__call__`    | self, 自定义参数   | 自定义      |
| `__iter__`    | self               | 迭代器      |
| `__next__`    | self               | 下一个元素  |
| `__bool__`    | self               | bool        |

最重要的是看到外部操作，就能联想到对应的魔法方法。例如 `obj[i]=x` 联想到 `__setitem__`，`obj()` 联想到 `__call__`，`for x in obj` 联想到迭代协议。

## 对象引用与深浅拷贝

### **对象、变量与引用**

Python 中变量可以理解为绑定到对象的名称。

执行 `b=a` 时，两个变量绑定到同一个整数对象10；执行 `b=20` 时，b 重新绑定到整数对象20。

整数对象本身没有发生修改。

### **可变对象与不可变对象**

列表的表现就完全不同？

```
a=[10,20,30]
b=a

b[0]=100

print(a)
print(b)
```

输出：

```
[100, 20, 30]
[100, 20, 30]
```

因为这次并没有让 b 重新绑定其他对象，而是直接修改了共同引用的列表。

| 对象类型         | 是否可变 |
| ---------------- | -------- |
| int              | 不可变   |
| float            | 不可变   |
| bool             | 不可变   |
| str              | 不可变   |
| tuple            | 不可变   |
| list             | 可变     |
| dict             | 可变     |
| set              | 可变     |
| 普通自定义类实例 | 通常可变 |

注意，tuple 本身不可变，但其内部引用的对象仍然可能是可变对象。

```
a=([1,2],3)

a[0].append(4)

print(a)
```

输出：

```
([1, 2, 4], 3)
```

元组保存的引用没有改变，内部列表的内容发生了改变。

### **is、== 与 id()**

```
a=[1,2,3]
b=[1,2,3]
c=a

print(a==b)
print(a is b)
print(a is c)
```

输出：

```
True
False
True
```

| 表达式      | 含义                         |
| ----------- | ---------------------------- |
| `a==b`      | 判断两个对象是否逻辑相等     |
| `a is b`    | 判断是否为同一个对象         |
| `id(a)`     | 获取对象生命周期内的身份标识 |
| `a is None` | 判断对象是否为 None          |

### **三种复制方式**

Python 提供了 copy 模块：

```py
import copy
```

主要区分三种操作：

```py
b=a                  # 引用绑定

b=copy.copy(a)       # 浅拷贝

b=copy.deepcopy(a)   # 深拷贝
```

## OOP 思想与商品类练习

面向过程主要关注任务要按什么步骤完成，面向对象则先确定程序中有哪些对象，每个对象负责保存哪些数据、提供哪些操作。并不是所有程序都需要定义类，简单的算法题使用普通函数就足够了。对象具有自身状态，类可以把有关的数据与操作放在一起，减少外部直接修改内部数据的情况。

```python
class Product:
    def __init__(self, id, name, price, total, remain):
        self.setdata(id, name, price, total, remain)

    def setdata(self, id, name, price, total, remain):
        if price < 0 or total < 0 or not 0 <= remain <= total:
            raise ValueError("商品数据不合法")
        self.__id = id
        self.__name = name
        self.__price = price
        self.__total = total
        self.__remain = remain

    def display(self):
        print(self.__id, self.__name, self.__price,
              self.__total, self.__remain)

    def income(self):
        return (self.__total-self.__remain)*self.__price

p = Product(1, "苹果", 5, 100, 80)
p.display()
print(p.income())  # 100
```

商品信息属于对象的状态，display、income、setdata 属于对象的行为。将初始化和修改统一到 setdata 中，可以让两处共用参数检查逻辑。双下划线属于名称改写机制，不是绝对的访问权限保护。

继承用于表达合理的“是一种”关系，例如 Dog 是一种 Animal；组合则用于表达“拥有”关系，例如购物车拥有商品列表。多态使不同对象可以提供相同的方法接口。

# MySQL 与 Python 连接

## SQL 基础

数据库通常按“数据库 → 表 → 记录”组织。SQL 关键字一般不区分大小写，语句以分号结束。

```sql
SHOW DATABASES;
USE 数据库名;
SHOW TABLES;
SELECT DATABASE();
```

### DDL：定义库和表

```sql
CREATE DATABASE school CHARACTER SET utf8mb4;
DROP DATABASE IF EXISTS school;

CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    created_at TIMESTAMP
);
DROP TABLE IF EXISTS student;
```

### DML：增、删、改

```sql
INSERT INTO student (id, name, age) VALUES (4, 'tudou', 19);
DELETE FROM student WHERE id = 4;
UPDATE student SET age = 20 WHERE id = 4;
```

### DQL：查询、聚合、排序、分页

```sql
SELECT * FROM student WHERE age >= 18;
SELECT age, COUNT(*) FROM student GROUP BY age;
SELECT * FROM student ORDER BY age DESC;
SELECT * FROM student LIMIT 10 OFFSET 0;
```

聚合函数：`SUM()`、`AVG()`、`MIN()`、`MAX()`、`COUNT()`。`GROUP BY` 查询时，`SELECT` 中的非聚合列应出现在分组列中。

## Python 连接 MySQL

安装：`pip install pymysql`。密码不要硬编码，优先使用环境变量：

```python
import os
from pymysql import Connection

conn = Connection(
    host="localhost",
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    port=3306,
    database="test",
    charset="utf8mb4",
)

try:
    with conn.cursor() as cursor:
        cursor.execute("SELECT VERSION()")
        print(cursor.fetchone())
finally:
    conn.close()
```

