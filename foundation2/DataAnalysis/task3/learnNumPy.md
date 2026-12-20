# NumPy 学习笔记

Foundation 2 · 数据分析基础

## 目录

1.  数组创建、属性与数据类型
2.  数组索引、切片、视图与拷贝
3.  向量化运算与布尔索引
4.  聚合函数与 axis 参数
5.  维度变换与广播机制
6.  常用 API 速查

## 第一章 数组创建、属性与数据类型

### 1.1 安装与导入

在终端执行：

``` bash
python -m pip install numpy
```

在 Python 中导入：

``` python
import numpy as np
```


### 1.2 ndarray 与普通列表

NumPy 的核心数据结构是 `ndarray`（N-dimensional array，N 维数组）。

``` python
a = np.array([1, 2, 3, 4])
print(a)
print(type(a))
```

输出：

``` text
[1 2 3 4]
<class 'numpy.ndarray'>
```

普通 Python 列表与 NumPy 数组的运算含义不同：

``` python
a = [1, 2, 3]
b = np.array([1, 2, 3])
print(a*2)
print(b*2)
```

输出：

``` text
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

列表乘以整数表示重复拼接；NumPy 数组乘以整数表示每个元素都参与乘法。普通列表可以容纳不同类型的对象，NumPy 数组则具有统一的 `dtype`。普通数值数组通常以固定大小的元素存储数据，便于高效批量计算。

### 1.3 数组的维度

``` python
a = np.array([1, 2, 3])
b = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
c = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])
print(a.shape, b.shape, c.shape)
```

输出：

``` text
(3,) (2, 3) (2, 2, 3)
```

-   一维数组 `(3,)`：3 个元素，不区分行向量和列向量。
-   二维数组 `(2, 3)`：2 行 3 列。
-   三维数组 `(2, 2, 3)`：2 组 2 行 3 列的矩阵。

``` text
一维： [1 2 3]
二维： [[1 2 3]
        [4 5 6]]
三维： 第0层         第1层
       [[1 2 3]      [[ 7  8  9]
        [4 5 6]]      [10 11 12]]
```

与 C++ 数组对照：

``` cpp
int a[3];
int b[2][3];
int c[2][2][3];
```

形状的含义基本一致，但 NumPy 还支持向量化运算、切片和广播。

### 1.4 np.array：根据已有数据创建数组

``` python
a = np.array([10, 20, 30])
b = np.array([[1, 2], [3, 4]])
```

二维数值数组的各行通常应具有相同长度。创建时还可以指定 `dtype`，详见 1.9。

### 1.5 np.arange：按步长生成数组

``` python
print(np.arange(5))
print(np.arange(2, 8))
print(np.arange(1, 10, 2))
```

输出：

``` text
[0 1 2 3 4]
[2 3 4 5 6 7]
[1 3 5 7 9]
```

参数形式：`np.arange(start, stop, step)`。默认起点为 0，默认步长为 1，区间左闭右开。与 Python 的 `range()` 类似，但返回的是 NumPy 数组，并且支持浮点步长（浮点舍入可能影响端点）。

### 1.6 np.linspace：按数量均匀取点

``` python
a = np.linspace(0, 10, 5)
print(a)
```

输出：

``` text
[ 0.   2.5  5.   7.5 10. ]
```

参数形式：`np.linspace(start, stop, num)`。第三个参数表示元素数量，默认包含两个端点。5 个点形成 4 个间隔，间距为 `(10-0)/(5-1)=2.5`。

``` python
print(np.arange(0, 10, 2))
print(np.linspace(0, 10, 2))
```

输出：

``` text
[0 2 4 6 8]
[ 0. 10.]
```

`arange` 指定步长，`linspace` 指定点数。后续 Matplotlib 绘制连续函数时经常使用 `linspace`。

### 1.7 初始化数组与单位矩阵

``` python
a = np.zeros((2, 3))
b = np.ones((2, 3))
c = np.full((2, 3), 7)
d = np.eye(3)
print(a)
print(b)
print(c)
print(d)
```

输出：

``` text
[[0. 0. 0.]
 [0. 0. 0.]]
[[1. 1. 1.]
 [1. 1. 1.]]
[[7 7 7]
 [7 7 7]]
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

`zeros`、`ones`、`full` 的形状参数可以是元组，例如 `(2, 3)`。不要把 `np.zeros((2, 3))` 写成 `np.zeros(2, 3)`，后者的第二个位置参数不是列数。`zeros`、`ones` 和 `eye` 默认创建浮点数组，可以用 `dtype=int` 指定整数类型。

### 1.8 随机数组

``` python
a = np.random.randint(0, 10, (2, 3))
print(a)
```

可能输出：

``` text
[[3 7 2]
 [9 1 5]]
```

参数形式：`np.random.randint(low, high, size)`。

  参数   含义

------ ----------------

  low    最小值，包含
  high   最大值，不包含
  size   数组形状

生成 0 到 100（包含 100）的整数：

``` python
a = np.random.randint(0, 101, (2, 3))
```

生成 `[0, 1)` 内均匀分布的随机浮点数：

``` python
b = np.random.rand(2, 3)
```

注意 `rand` 直接传入各维度长度，而 `randint` 的 `size` 可以接收形状元组。随机数组每次运行可能不同。

### 1.9 数组属性与 dtype

``` python
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.shape)
print(a.ndim)
print(a.size)
print(a.dtype)
```

  属性    示例结果   含义

------- ---------- --------------

  shape   (2, 3)     各维度长度
  ndim    2          维度数量
  size    6          元素总数
  dtype   int64 等   元素数据类型

这些是属性而非函数，不需要括号。`len(a)` 返回第一个维度的长度（此处为 2），而 `a.size` 返回元素总数（6）。

``` python
n, m = a.shape
print(n, m)  # 2 3
```

普通列表可以混合存放整数、字符串和浮点数，NumPy 数组则具有统一 dtype。例如：

``` python
a = np.array([1, 2, 3.5])
print(a)
print(a.dtype)
```

输出：

``` text
[1.  2.  3.5]
float64
```

  NumPy 类型   含义          C++ 对照（通常）

------------ ------------- ------------------

  np.int32     32 位整数     int
  np.int64     64 位整数     long long
  np.float32   32 位浮点数   float
  np.float64   64 位浮点数   double
  np.bool\_    布尔值        bool

创建时指定类型：

``` python
a = np.array([1, 2, 3], dtype=float)
print(a)  # [1. 2. 3.]
```

创建后转换类型：

``` python
a = np.array([1, 2, 3])
b = a.astype(float)
```

`astype()` 默认返回新数组，不直接修改原数组。如果希望变量 `a` 指向转换后的数组：

``` python
a = a.astype(float)
```

整数数组赋入浮点数时，小数部分会被截断：

``` python
a = np.array([1, 2, 3])
a[0] = 1.8
print(a)  # [1 2 3]

b = np.array([1, 2, 3], dtype=float)
b[0] = 1.8
print(b)  # [1.8 2.  3. ]
```

这与 C++ 将浮点值赋给整数变量类似。默认整数 dtype 可能因 NumPy 版本与平台而异。

## 第二章 数组索引、切片、视图与拷贝

### 2.1 基本索引

本章前几节统一使用：

``` python
a = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
```

``` python
print(a[1, 2])  # 6
print(a[1, :])  # [4 5 6]
print(a[:, 1])  # [2 5 8]
```

`a[i, j]` 类似 C++ 的 `a[i][j]`。下标从 0 开始。冒号表示选取该维度的全部元素。`a[1]` 与 `a[1, :]` 在此例中等价。

### 2.2 切片

基本语法：`a[start:stop:step]`，左闭右开。二维数组可以分别对行和列切片。

``` python
print(a[0:2, 1:3])
```

输出：

``` text
[[2 3]
 [5 6]]
```

行下标取 0、1，列下标取 1、2。

  写法           含义

-------------- -------------------------------

  a\[:2, :\]     前两行
  a\[:, :2\]     前两列
  a\[-1, :\]     最后一行
  a\[:, -1\]     最后一列
  a\[::-1, :\]   颠倒行顺序
  a\[:, ::-1\]   颠倒列顺序
  a\[::2, :\]    每隔一行取一行，从第 0 行开始

### 2.3 整数索引与切片的维度区别

``` python
b = a[1, :]
c = a[1:2, :]
print(b)
print(c)
print(b.shape)
print(c.shape)
```

输出：

``` text
[4 5 6]
[[4 5 6]]
(3,)
(1, 3)
```

整数索引会减少一个维度，切片则保留该维度，即使只选取一行或一列。这个区别在广播中十分重要。

### 2.4 视图与拷贝

``` python
a = np.array([1, 2, 3, 4, 5])
b = a[1:4]
b[0] = 100
print(a)
print(b)
```

输出：

``` text
[  1 100   3   4   5]
[100   3   4]
```

基本切片返回视图（View），与原数组共享底层数据。`b[0]` 对应 `a[1]`，因此修改 b 会影响 a。

``` text
a:   [1] [100] [3] [4] [5]
           ↑    ↑   ↑
b索引:     0    1   2
```

若希望独立保存数据，使用 `.copy()`：

``` python
a = np.array([1, 2, 3, 4, 5])
b = a[1:4].copy()
b[0] = 100
print(a)  # [1 2 3 4 5]
print(b)  # [100 3 4]
```

与 C++ 深浅拷贝思想类似，关键是是否共享底层数据。`b=a` 则直接引用同一个数组对象，并不是拷贝。后面学习的布尔索引和整数数组高级索引在读取时通常返回副本，这与基本切片不同。

## 第三章 向量化运算与布尔索引

### 3.1 向量化运算

``` python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a+2)
print(a*2)
print(a+b)
print(a*b)
print(a**2)
```

输出：

``` text
[3 4 5]
[2 4 6]
[5 7 9]
[ 4 10 18]
[1 4 9]
```

向量化运算直接对数组进行批量计算，不需要显式编写 Python 循环。例如 `a+b` 表示对应元素相加，`a*b` 表示对应元素相乘。

常见数学函数同样支持数组：

  函数         含义

------------ -------------------

  np.sqrt(a)   逐元素开平方
  np.exp(a)    逐元素计算 e 的幂
  np.log(a)    逐元素自然对数
  np.abs(a)    逐元素绝对值
  np.sin(a)    逐元素正弦

### 3.2 元素乘法与矩阵乘法

``` python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a*b)
print(a@b)
```

输出：

``` text
[[ 5 12]
 [21 32]]
[[19 22]
 [43 50]]
```

`*` 是逐元素乘法，`@` 是矩阵乘法（二维情况下遵循线性代数的行乘列规则）。例如矩阵乘积左上角为 `1*5+2*7=19`。

### 3.3 原地运算与数据类型

``` python
a = np.array([1, 2, 3], dtype=float)
a *= 0.5
print(a)  # [0.5 1.  1.5]
```

`a = a*0.5` 会创建结果数组并重新绑定变量；`a *= 0.5` 直接修改当前数组（in-place）。若 a 是整数数组，直接 `a *= 0.5` 会因为浮点结果不能按默认规则写回整数数组而报错。可以先执行 `a = a.astype(float)`，再进行原地计算。

### 3.4 布尔索引

``` python
a = np.array([10, 20, 30, 40, 50])
mask = a>25
print(mask)
print(a[mask])
```

输出：

``` text
[False False  True  True  True]
[30 40 50]
```

比较运算返回布尔数组（掩码，mask）。将掩码作为索引，可以筛选所有对应位置为 True 的元素。

``` python
a[a>25] = 0
print(a)
```

输出：

``` text
[10 20  0  0  0]
```

注意读取 `b=a[mask]` 得到的是副本，而直接执行 `a[mask]=0` 是对原数组赋值，两者并不矛盾。

### 3.5 多条件筛选

``` python
a = np.array([10, 20, 30, 40, 50])
print(a[(a>15)&(a<45)])
print(a[(a<15)|(a>45)])
print(a[~(a>25)])
```

输出：

``` text
[20 30 40]
[10 50]
[10 20]
```

-   `&`：逐元素逻辑与。
-   `|`：逐元素逻辑或。
-   `~`：对布尔数组逐元素取反。

不要使用普通 `and`、`or`、`not` 对整个数组逐元素判断。每个比较条件都应加括号，避免运算符优先级问题。

### 3.6 np.where

第一种用法：获取满足条件的元素下标。

``` python
a = np.array([10, 20, 30, 40, 50])
index = np.where(a>25)[0]
print(index)  # [2 3 4]
```

`np.where(condition)` 返回元组，每个维度对应一个索引数组。一维数组只需取元组的第 0 项。二维数组则返回行下标和列下标：

``` python
a = np.array([[1, 5], [6, 2]])
rows, cols = np.where(a>4)
print(rows)  # [0 1]
print(cols)  # [1 0]
```

对应位置为 `(0,1)` 和 `(1,0)`。

第二种用法：根据条件选择不同值，类似 C++ 三目运算符。

``` python
a = np.array([10, 20, 30, 40, 50])
b = np.where(a>25, 1, 0)
print(b)  # [0 0 1 1 1]
```

参数形式：`np.where(condition, x, y)`，条件成立取 x，否则取 y。此形式返回新数组。

## 第四章 聚合函数与 axis 参数

### 4.1 常见聚合函数

``` python
a = np.array([[1, 2, 3], [4, 5, 6]])
```

  函数           含义                 结果

-------------- -------------------- -----------

  np.sum(a)      求和                 21
  np.mean(a)     平均值               3.5
  np.max(a)      最大值               6
  np.min(a)      最小值               1
  np.argmax(a)   最大值展开后的下标   5
  np.argmin(a)   最小值展开后的下标   0
  np.std(a)      标准差               1.7078...
  np.var(a)      方差                 2.9167...

`std` 和 `var` 默认使用总体标准差、总体方差（ddof=0）。许多聚合函数也可以写成数组方法，如 `a.sum()`、`a.max()`。

### 4.2 axis 参数

``` python
print(np.sum(a, axis=0))  # [5 7 9]
print(np.sum(a, axis=1))  # [6 15]
```

``` text
axis=0：沿行维度聚合，得到每列结果
   1   2   3
   4   5   6
   ↓   ↓   ↓
   5   7   9

axis=1：沿列维度聚合，得到每行结果
   1   2   3  →  6
   4   5   6  → 15
```

最准确的理解方式：axis 指定要被聚合、消去的维度（默认 `keepdims=False`）。原数组形状 `(2,3)`，消去第 0 维后形状为 `(3,)`，消去第 1 维后形状为 `(2,)`。

``` python
np.max(a, axis=0)   # [4 5 6]
np.max(a, axis=1)   # [3 6]
np.mean(a, axis=0)  # [2.5 3.5 4.5]
np.mean(a, axis=1)  # [2. 5.]
```

不指定 axis 时，以上函数默认对全部元素聚合。负数 axis 从末尾计数，例如 `axis=-1` 表示最后一个维度。若需要保留被聚合的维度，可以指定 `keepdims=True`：

``` python
print(np.sum(a, axis=1, keepdims=True))
```

输出形状 `(2,1)`：

``` text
[[ 6]
 [15]]
```

### 4.3 np.any 与 np.all

`any` 判断是否至少存在一个 True，`all` 判断是否全部为 True。

``` python
a = np.array([[1, 2, 3], [4, 5, 6]])
print(np.any(a>4))  # True
print(np.all(a>4))  # False
print(np.any(a>4, axis=0))  # [False True True]
print(np.any(a>4, axis=1))  # [False True]
```

布尔掩码为：

``` text
[[False False False]
 [False  True  True]]
```

`axis=0` 判断每一列是否存在 True，`axis=1` 判断每一行是否存在 True。`all` 同理，只是要求对应维度中的全部元素都满足条件。

### 4.4 最大值的坐标定位

``` python
a = np.array([[1, 2, 3], [4, 9, 6]])
max_value = np.max(a)
index = np.argmax(a)
row, col = np.unravel_index(index, a.shape)
print(max_value, index)
print(row, col)
```

输出：

``` text
9 4
1 1
```

`argmax` 默认按行优先的逻辑顺序将数组视为一维数组，返回最大值下标（若有多个相同最大值，返回首次出现的位置）。`unravel_index` 将展开下标还原成多维坐标。

二维情况下相当于：

``` python
row = index//a.shape[1]
col = index%a.shape[1]
```

`np.unravel_index` 也支持更高维度。若指定 `np.argmax(a, axis=1)`，则返回每行最大值在该行中的列下标，而不是全局展开下标。

## 第五章 维度变换与广播机制

### 5.1 reshape 改变形状

``` python
a = np.arange(6)
b = a.reshape(2, 3)
c = a.reshape(3, 2)
print(b)
print(c)
```

输出：

``` text
[[0 1 2]
 [3 4 5]]
[[0 1]
 [2 3]
 [4 5]]
```

也可以使用 `np.reshape(a, (2, 3))`。reshape 改变数组形状，不改变元素数量，默认保持按行优先的逻辑顺序。新形状的各维度长度乘积必须等于原元素总数，否则报错。

``` python
a.reshape(2, -1)  # (2, 3)
a.reshape(-1, 2)  # (3, 2)
a.reshape(-1)     # (6,)
```

`-1` 表示自动推算该维度的长度，最多只能有一个 `-1`。reshape 尽可能返回视图，必要时会复制数据。

### 5.2 newaxis 增加维度

``` python
a = np.array([1, 2, 3])
b = a[np.newaxis, :]
c = a[:, np.newaxis]
print(b, b.shape)
print(c, c.shape)
```

输出：

``` text
[[1 2 3]] (1, 3)
[[1]
 [2]
 [3]] (3, 1)
```

`np.newaxis` 在指定位置增加一个长度为 1 的维度，不改变元素数量。`None` 作为索引时也有相同作用。

``` python
a[np.newaxis, :]  # 等价于 a.reshape(1, 3)
a[:, np.newaxis]  # 等价于 a.reshape(3, 1)
```

原来 `(3,)` 是一维数组；增加维度后，分别变成一行三列和三行一列的二维数组。

### 5.3 广播的基本思想

广播（Broadcasting）允许不同形状但兼容的数组进行逐元素运算。

``` python
a = np.array([1, 2, 3])
print(a+10)  # [11 12 13]
```

标量 10 逻辑上扩展到每个元素，这是最简单的广播。

``` python
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([10, 20, 30])
print(a+b)
```

输出：

``` text
[[11 22 33]
 [14 25 36]]
```

计算过程可以理解为：

``` text
[[1 2 3]     [[10 20 30]     [[11 22 33]
 [4 5 6]]  +  [10 20 30]]  =  [14 25 36]]
 (2,3)         (逻辑扩展)       (2,3)
```

NumPy 不需要真的将 b 复制成两行，就可以完成运算。广播本身不需要显式复制被扩展的输入，但运算结果通常仍需分配存储空间。

### 5.4 广播规则

将两个 shape 从右向左对齐，逐维比较。每一对维度必须满足以下条件之一：长度相等，或者其中一个长度为 1。缺少的前置维度视为长度 1。任何一对维度不兼容，运算就会报错。

``` text
例1：
A: (2, 3)
B:    (3,)   相当于 (1, 3)
结果：(2, 3)

例2：
A: (3, 1)
B: (1, 4)
结果：(3, 4)

例3：
A: (2, 3)
B: (2, 4)
不兼容：末尾维度 3 与 4 不相等，也没有一个为 1。
```

对于常见的正长度维度，兼容时结果维度取两者中较大的长度。不要从左向右比较，也不要认为只要元素总数相同就能广播。

### 5.5 两两运算

``` python
a = np.array([1, 2, 3])
b = np.array([10, 20, 30, 40])
```

希望计算 a 中每个元素与 b 中每个元素的和。朴素方法是两层循环：

``` python
c = np.zeros((len(a), len(b)), dtype=int)
for i in range(len(a)):
    for j in range(len(b)):
        c[i, j] = a[i]+b[j]
```

广播方法：

``` python
x = a[:, np.newaxis]
y = b[np.newaxis, :]
c = x+y
print(c)
```

输出：

``` text
[[11 21 31 41]
 [12 22 32 42]
 [13 23 33 43]]
```

形状变化：

``` text
a: (3,) → (3,1)       b: (4,) → (1,4)

         10  20  30  40
    1    11  21  31  41
    2    12  22  32  42
    3    13  23  33  43

结果：(3,4)
```

`c[i,j]` 就是 `a[i]+b[j]`。关键是让两个输入分别在不同维度上扩展，从而实现所有组合的运算。

### 5.6 其他维度操作

``` python
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.T)
print(a.flatten())
print(a.ravel())
```

输出：

``` text
[[1 4]
 [2 5]
 [3 6]]
[1 2 3 4 5 6]
[1 2 3 4 5 6]
```

  方法             作用

---------------- --------------------------------------

  a.reshape(...)   改变形状，尽可能返回视图
  a.T              二维矩阵转置；高维数组默认反转轴顺序
  a.flatten()      展开为一维数组，返回副本
  a.ravel()        展开为一维数组，尽可能返回视图
  np.newaxis       增加长度为 1 的维度
  np.squeeze(a)    删除长度为 1 的维度

``` python
b = np.array([[[1, 2, 3]]])
print(b.shape)  # (1, 1, 3)
c = np.squeeze(b)
print(c.shape)  # (3,)
```

一维数组的 `.T` 不会将其变成列向量，若需要列向量，应使用 `a[:, np.newaxis]` 或 `a.reshape(-1,1)`。

## 第六章 常用 API 速查

  类别   API                                       作用

------ ----------------------------------------- ----------------------------

  创建   np.array(data)                            从已有数据创建数组
  创建   np.arange(start, stop, step)              按步长生成
  创建   np.linspace(start, stop, num)             按数量均匀取点
  创建   np.zeros(shape), np.ones(shape)           全零、全一数组
  创建   np.full(shape, value)                     固定值数组
  创建   np.eye(n)                                 单位矩阵
  随机   np.random.randint(low, high, size)        随机整数，右端不包含
  随机   np.random.rand(d0, d1, ...)               \[0,1) 随机浮点数
  属性   a.shape, a.ndim, a.size, a.dtype          形状、维数、元素总数、类型
  类型   a.astype(dtype)                           转换数据类型
  索引   a\[i,j\], a\[:,j\], a\[i,:\]              元素、列、行
  切片   a\[r1:r2,c1:c2\]                          提取子矩阵
  拷贝   a.copy()                                  独立副本
  运算   +, -, \*, /, \*\*                         逐元素运算
  运算   @                                         矩阵乘法
  运算   np.sqrt, np.exp, np.log, np.abs, np.sin   逐元素数学函数
  筛选   a\[mask\], a\[mask\]=value                条件筛选与赋值
  筛选   &, \|, \~                                 布尔数组逻辑运算
  筛选   np.where(condition)                       获取满足条件的下标
  筛选   np.where(condition,x,y)                   按条件选择值
  聚合   np.sum, np.mean, np.max, np.min           数值统计
  聚合   np.std, np.var                            标准差、方差
  定位   np.argmax, np.argmin                      极值下标
  定位   np.unravel_index(index,shape)             展开下标转多维坐标
  判断   np.any, np.all                            至少一个、全部满足
  维度   a.reshape(...)                            改变形状
  维度   np.newaxis, np.squeeze                    增加、删除长度为1的维度
  维度   a.T, a.flatten(), a.ravel()               转置、展开

### 学习重点与易错点

1.  `shape` 等是属性，不是函数；一维数组 `(n,)` 不等于 `(1,n)` 或 `(n,1)`。
2.  `arange` 的第三个参数是步长，`linspace` 的第三个参数是数量；`randint` 不包含上界。
3.  基本切片共享数据，需要独立副本时使用 `copy()`。
4.  整数索引消去维度，切片保留维度。
5.  `*` 是逐元素乘法，`@` 是矩阵乘法。
6.  原地浮点运算前检查 dtype；`astype()` 默认产生新数组。
7.  多条件布尔索引使用 `&`、`|`、`~`，比较表达式加括号。
8.  `where(condition)` 返回索引元组，`where(condition,x,y)` 返回选择结果。
9.  axis 表示被聚合的维度；二维数组中 axis=0 得到每列结果，axis=1 得到每行结果。
10.  广播从右往左比较 shape；长度相等或其中一个为 1 才兼容。两两运算通常通过增加长度为 1 的维度实现。