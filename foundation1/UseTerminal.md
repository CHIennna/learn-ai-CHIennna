# 终端的基本使用

> 这份文档需要在完成作业 1 及自选的作业后完成。阐述一下在作业中碰到的和终端相关的问题，并且解释 VS Code / Pycharm 右上角的三角形运行按钮是什么意思。

## 终端与 Python 程序的运行

终端是一个供用户与命令行程序交互的界面，我们可以通过 Shell（例如 Windows 的 PowerShell）输入命令，完成目录切换、文件查看、程序运行和 Git 版本管理等操作。

以宝可梦对战项目为例，在进入 `Pokemon_Example` 目录后，可以通过以下命令启动游戏：

```powershell
cd Pokemon_Example
python main.py
```

其中，`cd` 用于切换当前工作目录，`python` 用于调用 Python 解释器，`main.py` 则是需要执行的程序入口。

在终端中，程序通过 `input()` 接收输入，再通过 `print()` 输出战斗信息。玩家选择宝可梦、选择技能等操作也都在这里完成。

## 作业中遇到的 Git 提交问题

在完善宝可梦项目时，尝试使用：

```bash
git add pokemon.py skills.py
```

随后执行提交命令，收到了 Git 的提示：

```text
nothing added to commit but untracked files present
```

这说明暂存区没有可以提交的新修改，但工作区仍存在尚未被 Git 跟踪的文件。遇到这种情况时，应当先保存编辑器中的文件，确认需要提交的文件之后，再按照以下流程操作：

```bash
git add <文件名>
git commit -m "描述本次修改"
git push
```

## 关于 Git 忽略文件

Python 在运行和导入模块的过程中可能生成 `__pycache__` 等缓存文件。加入 `.gitignore` 文件，用来忽略不需要纳入版本管理的文件。例如：

```gitignore
__pycache__/
*.pyc
.venv/
```

## VS Code 右上角的运行按钮

VS Code 右上角的三角形按钮，在使用 Python 扩展且选择 Run Python File in Terminal 时，会调用所选的 Python 解释器来运行当前脚本，并在终端中显示程序的输入与输出。例如运行宝可梦项目的入口文件时，其效果通常相当于执行：

```bash
python main.py
```

运行（Run）和调试（Debug）也是两个不同的操作。运行是直接执行程序，而调试可以设置断点、逐步执行代码并观察变量的变化。

## 总结

在这次 Foundation 1 的学习中，我对终端的理解不再局限于输入几个命令。以宝可梦项目为例，从进入项目目录、运行程序，到检查修改、管理缓存文件和推送代码，终端贯穿了整个开发过程。编辑器中的运行按钮可以提高开发效率，但理解按钮背后执行的操作同样重要。
