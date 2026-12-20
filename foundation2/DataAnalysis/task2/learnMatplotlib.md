# 速通 Matplotlib 学习笔记

## 第一章 基本绘图

### 1. 安装与导入

``` bash
python -m pip install matplotlib
```

``` python
import matplotlib.pyplot as plt
import numpy as np
```


### 2. plot() 折线图

``` python
x = [1, 2, 3, 4, 5]
y = [2, 4, 3, 8, 6]

plt.plot(x, y)
plt.show()
```

`x` 和 `y` 分别存储横纵坐标，长度应一致。`plt.plot(x, y)` 按数据顺序连接各点，而不是自动按 x 排序。`plt.show()` 显示图像。在普通 Python 脚本中通常需要调用 show；Jupyter Notebook 中常可自动显示。

### 3. 绘制数学函数

以 y = x² 为例：

``` python
x = np.linspace(-5, 5, 100)
y = x**2

plt.plot(x, y)
plt.show()
```

`np.linspace(-5, 5, 100)` 在闭区间内均匀生成 100 个采样点，`x**2` 利用向量化运算计算对应的函数值。plot 将离散坐标连接成折线；采样足够密集时，图像看起来接近连续曲线。

### 4. 图像基本设置

``` python
x = np.linspace(-5, 5, 100)
y = x**2

plt.figure(figsize=(8, 5))
plt.plot(x, y, color="blue", label="y=x^2")
plt.title("Quadratic Function")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.xlim(-5, 5)
plt.ylim(0, 25)
plt.show()
```

  函数                          作用

----------------------------- --------------------------

  `plt.figure(figsize=(8,5))`   创建画布，宽高单位为英寸
  `plt.title()`                 设置标题
  `plt.xlabel()`                设置横轴名称
  `plt.ylabel()`                设置纵轴名称
  `plt.legend()`                显示带 label 的图例
  `plt.grid(True)`              显示网格
  `plt.xlim()`                  设置横轴显示范围
  `plt.ylim()`                  设置纵轴显示范围

设置坐标轴范围不会修改原始数据，只改变显示范围。label 是曲线名称，legend 才负责显示图例。

### 5. plot() 常用参数

``` python
plt.plot(x, y, color="red", linewidth=2,
         linestyle="--", marker="o", label="data", alpha=0.8)
```

  参数          含义

------------- -------------------------------------

  `color`       颜色，例如 red、blue 或十六进制颜色
  `linewidth`   线宽
  `linestyle`   线型
  `marker`      数据点标记
  `label`       图例名称
  `alpha`       不透明度，0 为透明，1 为不透明

常用线型：`-` 实线，`--` 虚线，`:` 点线，`-.` 点划线。常用 marker：`o` 圆点，`s` 方块，`^` 三角形，`x` 叉号。采样点很多时通常不必设置 marker。

### 6. 同一绘图区绘制多条曲线

``` python
x = np.linspace(0, 2*np.pi, 200)
y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, label="sin(x)")
plt.plot(x, y2, label="cos(x)")
plt.legend()
plt.grid(True)
plt.show()
```

连续调用 plot 会将曲线绘制在当前绘图区中。适用于比较同一函数在不同参数下的变化。若需要彼此独立的坐标轴，应使用子图。

### 7. 保存图片

``` python
plt.savefig("result.png", dpi=300, bbox_inches="tight")
plt.show()
```

`dpi` 表示每英寸像素数；`bbox_inches="tight"` 尽量裁去外围多余空白。建议先保存再 show，避免某些后端在 show 结束后关闭画布。文件名后缀决定常见输出格式，如 png、svg、pdf。

## 第二章 常见图表

以下示例分别独立运行，均使用第一章的导入语句。

### 1. bar() 柱状图

``` python
x = ["Math", "CS", "Physics"]
y = [35, 60, 25]
plt.bar(x, y)
plt.ylabel("Count")
plt.show()
```

每个类别对应一个柱子，高度代表数量。适合比较不同部门、类别的统计结果。

横向柱状图：

``` python
plt.barh(x, y)
plt.show()
```

此时类别在纵轴，数量在横轴，适合较长的类别名称。

### 2. scatter() 散点图

``` python
x = [1, 2, 3, 4, 5, 6]
y = [2, 5, 4, 7, 6, 9]
plt.scatter(x, y, s=30, color="blue", alpha=0.7)
plt.show()
```

散点图不连接数据点，用于观察两个变量之间的关系。`s` 控制散点面积（平方点），`alpha` 可降低重叠点的遮挡。

### 3. pie() 饼图

``` python
labels = ["Math", "CS", "Physics"]
sizes = [35, 60, 25]
plt.pie(sizes, labels=labels, autopct="%1.1f%%")
plt.show()
```

sizes 为各类别数值，Matplotlib 根据其总和计算占比。本例分别约为 29.2%、50.0%、20.8%。`autopct="%1.1f%%"` 表示百分比保留一位小数，其中 `%%` 输出百分号。饼图适用于少量非负类别的组成比例。

### 4. hist() 直方图

``` python
data = np.random.randint(0, 101, 1000)
plt.hist(data, bins=10, edgecolor="black")
plt.show()
```

`bins=10` 将数据范围划分为十个区间，统计各区间内的频数。也可以用边界列表指定区间。随机生成的数据每次运行结果可能不同。

柱状图与直方图的区别：bar 的类别和高度通常由使用者提供；hist 接收原始数值，由函数自动分组统计频数。

### 5. 图表选择

  函数              图表         场景

----------------- ------------ --------------------

  `plt.plot()`      折线图       时间趋势、数学函数
  `plt.bar()`       柱状图       类别数量比较
  `plt.barh()`      横向柱状图   类别排名、长标签
  `plt.scatter()`   散点图       两个变量的关系
  `plt.pie()`       饼图         类别占比
  `plt.hist()`      直方图       数值分布

## 第三章 画布与子图

### 1. Figure 与 Axes

Figure 是整个画布，Axes 是其中一个独立绘图区，包含坐标轴、标题、曲线等。一个 Figure 可以包含多个 Axes。注意 Axes 是绘图区对象，不是 NumPy 中的 axis 参数。

``` text
Figure
+-------------------------------+
| Axes 1        | Axes 2        |
| 独立坐标轴    | 独立坐标轴    |
| 曲线、标题    | 曲线、标题    |
+-------------------------------+
```

`plt.plot()` 等 pyplot 接口默认操作当前绘图区；Axes 对象写法则直接指定操作对象。

### 2. subplot() 创建并切换子图

``` python
x = np.linspace(-5, 5, 100)
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.plot(x, x**2)
plt.title("y=x^2")

plt.subplot(1, 2, 2)
plt.plot(x, x**3)
plt.title("y=x^3")

plt.tight_layout()
plt.show()
```

`plt.subplot(行数, 列数, 子图编号)`，编号从 1 开始，按从左到右、从上到下排列。

``` text
subplot(2, 2, 1) | subplot(2, 2, 2)
subplot(2, 2, 3) | subplot(2, 2, 4)
```

`tight_layout()` 自动调整子图间距，尽量避免标题和刻度文字重叠。

### 3. subplots() 一次性创建画布和绘图区

``` python
x = np.linspace(-5, 5, 100)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))

ax[0].plot(x, x**2)
ax[0].set_title("y=x^2")
ax[1].plot(x, x**3)
ax[1].set_title("y=x^3")

fig.tight_layout()
plt.show()
```

`fig` 是 Figure 对象，`ax` 是 Axes 对象或包含 Axes 的 NumPy 数组。直接操作对象，不需要切换当前绘图区。

### 4. subplots() 返回结构

默认情况下，返回的 ax 会自动压缩长度为 1 的维度。

``` python
fig, ax = plt.subplots()      # 单个 Axes 对象
ax.plot(x, x**2)
```

``` python
fig, ax = plt.subplots(1, 2)  # shape (2,)
ax[0].plot(x, x**2)
ax[1].plot(x, x**3)
```

``` python
fig, ax = plt.subplots(2, 2)  # shape (2, 2)
ax[0, 0].plot(x, x)
ax[0, 1].plot(x, x**2)
ax[1, 0].plot(x, x**3)
ax[1, 1].plot(x, x**4)
fig.tight_layout()
plt.show()
```

``` text
ax[0, 0] | ax[0, 1]
ax[1, 0] | ax[1, 1]
```

索引从 0 开始，与 NumPy 数组一致。`plt.subplots(2, 1)` 默认也返回一维数组。若希望始终返回二维数组，可以设置 `squeeze=False`。

### 5. pyplot 与 Axes 对照

  pyplot 写法            对象写法

---------------------- ----------------------

  `plt.plot(x,y)`        `ax.plot(x,y)`
  `plt.bar(x,y)`         `ax.bar(x,y)`
  `plt.scatter(x,y)`     `ax.scatter(x,y)`
  `plt.title()`          `ax.set_title()`
  `plt.xlabel()`         `ax.set_xlabel()`
  `plt.ylabel()`         `ax.set_ylabel()`
  `plt.xlim()`           `ax.set_xlim()`
  `plt.ylim()`           `ax.set_ylim()`
  `plt.legend()`         `ax.legend()`
  `plt.grid()`           `ax.grid()`
  `plt.tight_layout()`   `fig.tight_layout()`
  `plt.savefig()`        `fig.savefig()`

设置标题和坐标轴名称时注意 `set_` 前缀。保存整张画布使用 fig，而不是 ax。

## 第四章 常用补充操作

### 1. 参考线

``` python
plt.axhline(y=2, linestyle="--")
plt.axvline(x=3, linestyle="--")
```

分别绘制 y=2 的水平线和 x=3 的垂直线，可用于标记阈值、特殊位置或参考水平。对象写法为 `ax.axhline()` 和 `ax.axvline()`。

### 2. 坐标轴刻度

``` python
plt.xticks([0, 1, 2, 3, 4])
plt.yticks([0, 10, 20, 30])
plt.xticks(rotation=45)
```

xticks 和 yticks 用于设置刻度位置及标签。rotation 用于旋转标签，适合日期、部门名称等较长文本。对象写法可使用 `ax.set_xticks()`、`ax.set_yticks()` 和 `ax.tick_params(axis="x", labelrotation=45)`。

### 3. 中文显示

Windows 中如果安装了 SimHei（黑体），可使用：

``` python
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
```

第一行设置字体，第二行让负号使用普通连字符形式，避免部分字体不支持 Unicode 负号。若系统未安装 SimHei，应换成实际存在且支持中文的字体。

### 4. 文字标注

``` python
plt.text(2, 4, "Hello")
```

在数据坐标 (2,4) 附近添加文字。

``` python
plt.annotate("Point", xy=(2, 4), xytext=(3, 6),
             arrowprops={"arrowstyle": "->"})
```

`xy` 是被标注的位置，`xytext` 是文字位置，`arrowprops` 设置箭头属性。

## 第五章 综合模板与易错点

### 1. 单图完整模板

``` python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 100)
y = x**2

plt.figure(figsize=(8, 5))
plt.plot(x, y, label="y=x^2")
plt.title("Function")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("function.png", dpi=300, bbox_inches="tight")
plt.show()
```

### 2. 多子图完整模板

``` python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 100)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))

ax[0].plot(x, x**2, label="square")
ax[0].set_title("Square")
ax[0].legend()
ax[0].grid(True)

ax[1].plot(x, x**3, label="cube")
ax[1].set_title("Cube")
ax[1].legend()
ax[1].grid(True)

fig.tight_layout()
fig.savefig("comparison.png", dpi=300, bbox_inches="tight")
plt.show()
```

### 3. 易错点

-   x 和 y 的长度应匹配；绘图前先检查数据形状。
-   `plot()` 不会自动排序 x；绘制时间趋势前应确保时间顺序正确。
-   设置 label 后还需要 legend 才会显示图例。
-   subplot 的编号从 1 开始，subplots 返回数组的索引从 0 开始。
-   单个 Axes 对象不能像数组一样使用 ax\[0\]。
-   Axes 的标题方法是 set_title，不是 title()。
-   多条曲线共享一个绘图区时多次 plot；需要独立坐标轴时使用子图。
-   保存图片通常放在 show 前；多子图使用 tight_layout 调整间距。
-   中文字体必须在实际运行环境中存在。