# Pandas 学习笔记

Foundation 2 · 数据分析基础

## 第一章 Series 与 DataFrame

Pandas 主要处理带有行索引和列名称的表格数据。NumPy 更侧重数组与数值计算，Pandas 更侧重表格的读取、筛选、清洗与统计。

``` bash
python -m pip install pandas
```

``` python
import pandas as pd
```

### 1. Series

Series 是带有索引的一维数据。

``` python
s = pd.Series([90, 85, 95])
print(s)
```

``` text
0    90
1    85
2    95
dtype: int64
```

默认索引从 0 开始，也可以自定义标签。

``` python
s = pd.Series([90, 85, 95], index=["Tom", "Jack", "Alice"])
print(s["Tom"])  # 90
print(s.iloc[0]) # 90，按整数位置访问
```

| 属性       | 含义                                    |
| ---------- | --------------------------------------- |
| `s.index`  | 索引标签                                |
| `s.values` | 底层数据（普通数值列通常为 NumPy 数组） |
| `s.dtype`  | 数据类型                                |
| `s.size`   | 元素数量                                |
| `s.shape`  | 形状，例如 `(3,)`                       |

### 2. DataFrame

DataFrame 是具有行索引和列名称的二维表格，不同列可以具有不同数据类型。

``` python
data = {
    "name": ["Tom", "Jack", "Alice"],
    "age": [18, 19, 20],
    "score": [90, 85, 95]
}
df = pd.DataFrame(data)
print(df)
```

| index | name  | age  | score |
| ----- | ----- | ---- | ----- |
| 0     | Tom   | 18   | 90    |
| 1     | Jack  | 19   | 85    |
| 2     | Alice | 20   | 95    |

字典的每个 key 对应一列，value 对应该列的数据。各列列表长度必须相同。这种结构与天气 API 返回的字典中存放多个列表的形式相似。

也可以按照行组织数据：

``` python
data = [
    {"name": "Tom", "age": 18, "score": 90},
    {"name": "Jack", "age": 19, "score": 85},
    {"name": "Alice", "age": 20, "score": 95}
]
df = pd.DataFrame(data)
```

两种写法得到相同的表格。前者是字典中存放列表，后者是列表中存放字典。

### 3. 查看数据结构

| 属性或方法      | 含义                         |
| --------------- | ---------------------------- |
| `df.shape`      | (行数, 列数)                 |
| `df.ndim`       | 维度数量，DataFrame 为 2     |
| `df.size`       | 元素总数                     |
| `df.columns`    | 列名称                       |
| `df.index`      | 行索引                       |
| `df.dtypes`     | 各列数据类型                 |
| `df.head(5)`    | 前五行                       |
| `df.tail(5)`    | 后五行                       |
| `df.info()`     | 数据类型、非缺失值数量等信息 |
| `df.describe()` | 默认对数值列进行描述性统计   |

``` python
print(df.shape)  # (3, 3)
print(df.head(2))
df.info()
```

`info()` 本身会打印信息，不必再使用 print 包裹。

### 4. Series 与 DataFrame 的区别

``` python
a = df["score"]    # Series，shape=(3,)
b = df[["score"]]  # DataFrame，shape=(3, 1)
```

第一种传入一个列名，第二种传入列名列表。即使列表只有一个列名，结果仍是二维表格。

``` python
columns = ["name", "score"]
result = df[columns]
```

## 第二章 文件读取与保存

### 1. CSV 读取

``` python
import pandas as pd

df = pd.read_csv("notices.csv", encoding="utf-8-sig")
print(df.head())
```

`read_csv()` 直接将 CSV 转换为 DataFrame，不需要手动使用 csv.DictReader 遍历每一行。

| 参数       | 含义                            |
| ---------- | ------------------------------- |
| `encoding` | 文件编码                        |
| `sep`      | 分隔符，默认逗号                |
| `header`   | 列名所在行，`None` 表示没有表头 |
| `usecols`  | 指定读取的列                    |
| `nrows`    | 读取前若干行                    |
| `dtype`    | 指定列的数据类型                |

``` python
df = pd.read_csv("notices.csv", nrows=10)
df = pd.read_csv("notices.csv", usecols=["标题", "日期"])
```

第二个例子假设文件确实包含这两个列名。

### 2. CSV 保存

``` python
df.to_csv("result.csv", index=False, encoding="utf-8-sig")
```

`index=False` 表示不把行索引额外保存为一列。`utf-8-sig` 便于 Excel 识别中文编码。

### 3. Excel 与 JSON

``` python
df = pd.read_excel("data.xlsx")
df.to_excel("result.xlsx", index=False)

df = pd.read_json("data.json")
df.to_json("result.json", force_ascii=False)
```

读取或写入 xlsx 可能需要安装 openpyxl。JSON 的具体读取方式取决于原文件结构。

### 4. 数据分析起手式

``` python
import pandas as pd

df = pd.read_csv("notices.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
df.info()
```

先确认真实列名、数据类型、数据量和缺失情况，再编写统计逻辑。

## 第三章 索引、筛选与修改

本章使用以下数据，各例默认从原始表格出发。

``` python
df = pd.DataFrame({
    "name": ["Tom", "Jack", "Alice", "Bob"],
    "age": [18, 19, 20, 18],
    "score": [90, 85, 95, 70]
})
```

| index | name  | age  | score |
| ----- | ----- | ---- | ----- |
| 0     | Tom   | 18   | 90    |
| 1     | Jack  | 19   | 85    |
| 2     | Alice | 20   | 95    |
| 3     | Bob   | 18   | 70    |

### 1. 列索引

``` python
df["name"]
df[["name", "score"]]
```

### 2. loc 与 iloc

`loc` 按照索引标签和列名访问，`iloc` 按照整数位置访问。

``` python
df.loc[0]             # 标签为 0 的行
df.loc[0, "name"]     # Tom
df.loc[0:2, "name"]   # Tom、Jack、Alice
df.loc[:, "score"]    # 所有行的 score 列

df.iloc[0]            # 第一行
df.iloc[0, 1]         # 18
df.iloc[0:2, :]       # 前两行
df.iloc[:, 2]         # 第三列
```

| 对比           | loc      | iloc     |
| -------------- | -------- | -------- |
| 行             | 索引标签 | 整数位置 |
| 列             | 列名     | 整数位置 |
| 常规切片右端点 | 包含     | 不包含   |

例如筛选后索引可能变成 0、2、3，此时 `df.loc[2]` 是标签为 2 的行，而 `df.iloc[2]` 是第三行，两者不一定相同。

### 3. 布尔索引

``` python
mask = df["score"]>80
print(mask)
```

``` text
0     True
1     True
2     True
3    False
```

``` python
result = df[mask]
# 等价写法
result = df[df["score"]>80]
```

结果保留 Tom、Jack、Alice 三行及其原索引。

多条件筛选使用 `&`（与）、`|`（或）、`~`（非），每个比较条件加括号，不使用 Python 的 and/or 连接整个 Series。

``` python
result = df[(df["age"]==18)&(df["score"]>=80)]
result = df[(df["age"]==18)|(df["score"]>=90)]
result = df[~(df["age"]==18)]
```

也可以同时筛选行和列：

``` python
result = df.loc[df["score"]>80, ["name", "score"]]
```

### 4. 修改数据

``` python
df.loc[0, "score"] = 100
df.loc[df["score"]<80, "score"] = 80
```

基本结构为 `df.loc[行条件, 列名] = 新值`。

不要使用 `df[df["score"]<80]["score"] = 80` 这样的链式赋值，它不能可靠地修改原表格。

### 5. 增加与删除

``` python
df["pass"] = df["score"]>=60
df["new_score"] = df["score"]*0.8

df = df.drop(columns=["age"])
df = df.drop(index=[0, 2])
df = df.reset_index(drop=True)
```

`drop()` 默认返回处理后的表格；`reset_index(drop=True)` 重新生成从 0 开始的索引，并丢弃旧索引。

## 第四章 数据清洗

### 1. 缺失值

``` python
df = pd.DataFrame({
    "name": ["Tom", "Jack", "Alice", "Bob"],
    "score": [90, None, 95, 70]
})
```

数值列中的 None 通常表现为 NaN。检查缺失值：

``` python
df.isna()             # 布尔表格
df.isna().sum()       # 各列缺失值数量
df["score"].isna()    # 指定列的缺失情况
df[df["score"].isna()] # 提取缺失成绩的行
```

删除或填充（以下是独立方案）：

``` python
df = df.dropna()                  # 删除含缺失值的行
df = df.dropna(subset=["score"])  # 只检查 score 列

df["score"] = df["score"].fillna(0)

mean = df["score"].mean()
df["score"] = df["score"].fillna(mean)
```

平均值等常见聚合函数默认跳过缺失值。是否填 0 取决于业务含义：没有附件可以对应零下载量，但未知下载量不能直接视为零。

### 2. 重复值

``` python
df.duplicated()
df.duplicated().sum()
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["name"])
```

默认保留第一次出现的记录。爬虫数据可以根据唯一详情链接去重，例如 `df.drop_duplicates(subset=["链接"])`，实际列名需要先确认。

### 3. 数据类型转换

``` python
df["score"] = df["score"].astype(float)
df["name"] = df["name"].astype(str)
```

`astype()` 要求数据能够转换为指定类型。对于混杂了无效文本的数字列，可以使用：

``` python
s = pd.Series([90, "85", "未知"])
result = pd.to_numeric(s, errors="coerce")
print(result)
```

``` text
0    90.0
1    85.0
2     NaN
```

`errors="coerce"` 将无法转换的内容变为缺失值，之后再决定如何处理。

## 第五章 排序、计数与分组统计

``` python
df = pd.DataFrame({
    "name": ["Tom", "Jack", "Alice", "Bob", "Lucy"],
    "class": ["A", "B", "A", "B", "A"],
    "score": [90, 85, 95, 70, 80]
})
```

| index | name  | class | score |
| ----- | ----- | ----- | ----- |
| 0     | Tom   | A     | 90    |
| 1     | Jack  | B     | 85    |
| 2     | Alice | A     | 95    |
| 3     | Bob   | B     | 70    |
| 4     | Lucy  | A     | 80    |

### 1. 排序

``` python
df.sort_values(by="score")
df.sort_values(by="score", ascending=False)
df.sort_values(by=["class", "score"], ascending=[True, False])
```

最后一种先按班级升序，再在同班内部按成绩降序，结果为 Alice、Tom、Lucy、Jack、Bob。类似 C++ sort 的多关键字比较。

默认不修改原表格，需要重新赋值。

``` python
df = df.sort_values(by="score")
```

### 2. 聚合函数

``` python
df["score"].sum()     # 420
df["score"].mean()    # 84.0
df["score"].max()     # 95
df["score"].min()     # 70
df["score"].count()   # 5，非缺失值数量
df["score"].median()  # 85
df["score"].std()     # 样本标准差
df["score"].idxmax()  # 2，最大值的索引标签
df["score"].idxmin()  # 3，最小值的索引标签
```

``` python
index = df["score"].idxmax()
print(df.loc[index])
```

`idxmax()` 返回索引标签，不是最大值本身，也不一定是整数位置。

### 3. value_counts() 频数统计

``` python
result = df["class"].value_counts()
print(result)
```

``` text
class
A    3
B    2
```

相当于普通 Python 的字典计数：

``` python
count = {}
for c in df["class"]:
    if c not in count:
        count[c] = 0
    count[c] += 1
```

统计占比：

``` python
df["class"].value_counts(normalize=True)     # A 0.6，B 0.4
df["class"].value_counts(normalize=True)*100 # A 60，B 40
```

默认不统计缺失值；若需要将缺失值也作为一类，可使用 `dropna=False`。

``` python
df["class"].unique()   # 不同班级的值
df["class"].nunique()  # 不同班级的数量
```

### 4. groupby() 分组统计

目标：计算每个班级的平均成绩。

``` python
groups = df.groupby("class")
scores = groups["score"]
result = scores.mean()
print(result)
```

过程：按照 class 分组，A 组成绩为 90、95、80，B 组为 85、70；选取 score 列，然后分别计算平均值。

``` text
class
A    88.333333
B    77.500000
```

熟悉后可合并成一行：

``` python
result = df.groupby("class")["score"].mean()
```

其他统计方法：

``` python
df.groupby("class")["score"].sum()
df.groupby("class")["score"].max()
df.groupby("class")["score"].min()
df.groupby("class")["score"].mean()
```

### 5. size() 与 count()

``` python
df.groupby("class").size()
df.groupby("class")["score"].count()
```

size 统计组内总行数，count 统计指定列非缺失值数量。如果 A 班有三行，其中一行成绩缺失，size 为 3，count 为 2。

### 6. agg() 多项聚合

``` python
result = df.groupby("class")["score"].agg(["mean", "max", "min"])
print(result)
```

| class | mean      | max  | min  |
| ----- | --------- | ---- | ---- |
| A     | 88.333333 | 95   | 80   |
| B     | 77.500000 | 85   | 70   |

这里结果为 DataFrame，class 是索引。若需要将其恢复为普通列，可以使用 `result.reset_index()`。

## 第六章 字符串与日期处理

``` python
df = pd.DataFrame({
    "title": ["关于课程调整的通知", "关于期末考试的通知",
              "关于补课安排的通知", "关于课程调整的说明"],
    "date": ["2026-12-01", "2026-12-02", "2026-12-02", "2026-12-03"]
})
```

### 1. str 字符串操作

通过 `.str` 对整列字符串进行操作，不需要自己遍历每个元素。

``` python
df["title"].str.strip()
df["title"].str.replace("关于", "", regex=False)
df["title"].str.len()
df["title"].str.startswith("关于")
df["title"].str.endswith("通知")
```

这些操作返回新结果，如果需要修改原列，要重新赋值。

### 2. contains() 关键词筛选

``` python
mask = df["title"].str.contains("课程调整", na=False)
result = df[mask]
count = mask.sum()
```

结果为第 0、3 行，共两条。布尔值 True 可视为 1，False 可视为 0。

``` python
mask = df["title"].str.contains("课程调整|补课", na=False)
```

默认支持正则表达式，`|` 表示或。`na=False` 表示缺失标题不匹配。只想匹配字面字符串时可以使用 `regex=False`。

### 3. split() 字符串分割

``` python
s = pd.Series(["10;20;30", "15;25", "8"])
result = s.str.split(";")
print(result)
```

``` text
0    [10, 20, 30]
1        [15, 25]
2             [8]
```

列表中的元素仍为字符串，不是整数。

### 4. apply() 自定义处理函数

例如一条记录存有多个附件下载次数，需要计算每条记录的总下载次数。

``` python
s = pd.Series(["10;20;30", "15;25", "8"])

def get_total(text):
    nums = text.split(";")
    total = 0
    for num in nums:
        total += int(num)
    return total

result = s.apply(get_total)
print(result)
```

``` text
0    60
1    40
2     8
```

apply 将每个元素依次传给函数，并把返回值组织为新的 Series。这里传入的是函数本身 `get_total`，不是 `get_total()`。

上述例子假设每条字符串均为有效数字。如果真实数据存在空值、空字符串或其他分隔符，需要先观察实际数据，再按含义处理，不能直接套用。

### 5. 日期转换与属性

``` python
df["date"] = pd.to_datetime(df["date"])

df["date"].dt.year
df["date"].dt.month
df["date"].dt.day
df["date"].dt.dayofweek  # 周一为 0，周日为 6

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
```

`.dt` 类似 `.str`，但用于日期时间类型。

### 6. 日期频数统计

``` python
result = df["date"].value_counts()
result = result.sort_index()
print(result)
```

``` text
2026-12-01    1
2026-12-02    2
2026-12-03    1
```

`sort_values()` 按通知数量排序，`sort_index()` 按日期排序。绘制时间变化图时通常选择后者。如果日期含有时分秒，应先统一到日期粒度，例如 `.dt.normalize()`，再统计每天的数量。

## 第七章 Pandas 与 Matplotlib 联合使用

Pandas 负责整理数据、统计数据，Matplotlib 负责绘制图像。

### 1. 时间变化折线图

``` python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "date": ["2026-12-01", "2026-12-02", "2026-12-02", "2026-12-03"]
})
df["date"] = pd.to_datetime(df["date"])
result = df["date"].value_counts()
result = result.sort_index()

plt.plot(result.index, result.values)
plt.xlabel("Date")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

统计结果是 Series，index 为日期，values 为数量。它们正好可以作为横纵坐标。

### 2. 柱状图

``` python
df = pd.DataFrame({"class": ["A", "B", "A", "B", "A"]})
result = df["class"].value_counts()

plt.bar(result.index, result.values)
plt.xlabel("Class")
plt.ylabel("Count")
plt.show()
```

### 3. 饼图

``` python
plt.pie(result.values, labels=result.index, autopct="%1.1f%%")
plt.show()
```

这里沿用上一例的班级计数结果。A 占 60%，B 占 40%。

### 4. 中文显示

如果系统已安装黑体 SimHei，可以设置：

``` python
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
```

若未安装该字体，需要改用本机已有的中文字体。

## 核心 API 速查

| 目的         | 写法                                         |
| ------------ | -------------------------------------------- |
| 创建一维数据 | `pd.Series(data)`                            |
| 创建表格     | `pd.DataFrame(data)`                         |
| 读取 CSV     | `pd.read_csv(path)`                          |
| 保存 CSV     | `df.to_csv(path, index=False)`               |
| 查看数据     | `df.head()`、`df.info()`                     |
| 提取一列     | `df["score"]`                                |
| 提取多列     | `df[["name", "score"]]`                      |
| 标签索引     | `df.loc[行标签, 列名]`                       |
| 位置索引     | `df.iloc[行位置, 列位置]`                    |
| 条件筛选     | `df[df["score"]>80]`                         |
| 条件修改     | `df.loc[条件, 列名] = 值`                    |
| 删除行或列   | `df.drop(index=...)`、`df.drop(columns=...)` |
| 重置索引     | `df.reset_index(drop=True)`                  |
| 检查缺失值   | `df.isna()`                                  |
| 删除缺失值   | `df.dropna()`                                |
| 填充缺失值   | `df.fillna()`                                |
| 删除重复值   | `df.drop_duplicates()`                       |
| 类型转换     | `df.astype()`、`pd.to_numeric()`             |
| 数值排序     | `sort_values()`                              |
| 索引排序     | `sort_index()`                               |
| 频数统计     | `value_counts()`                             |
| 占比统计     | `value_counts(normalize=True)`               |
| 分组统计     | `groupby()`                                  |
| 多项聚合     | `agg()`                                      |
| 总行数       | `size()`（分组对象的方法）                   |
| 非缺失值数量 | `count()`                                    |
| 字符串匹配   | `str.contains()`                             |
| 字符串分割   | `str.split()`                                |
| 自定义处理   | `apply()`                                    |
| 日期转换     | `pd.to_datetime()`                           |
| 日期属性     | `dt.year`、`dt.month`、`dt.day`              |
| 统计结果索引 | `result.index`                               |
| 统计结果数值 | `result.values`                              |

## 实际数据分析的组织顺序

1.  读取 CSV，查看真实字段名称和数据结构。
2.  根据实际数据检查缺失、重复和类型问题，不盲目删除记录。
3.  确定统计对象、筛选条件与分组字段。
4.  使用 value_counts、groupby 或 apply 完成统计。
5.  查看统计结果的 index 与 values，再选择适合的图表。
6.  根据需要保存筛选后的数据和统计结果。