# 作业 2：Graphviz 与 Markdown

这里使用 Graphviz 画图、Markdown 写正文，再用 Pandoc 和 XeLaTeX 导出 PDF。
当前电脑已经安装这三个工具，不需要 Python 的 `graphviz` 包，也不需要配置编辑器插件。

## 文件

- `../assignment_2.md`：完整英文解答，包含两道题的全部小问和中间步骤；以后直接编辑它。
- `../assignment_2.pdf`：合并后的 PDF。
- `diagrams/*.dot`：Exercise 1 的三步 NFA、Exercise 2 的四步 NFA、两张 DFA 和两棵表达式树的源文件。
- `diagrams/*.png`：Markdown 引用的图片，由 Graphviz 生成。
- `build.ps1`：重新生成图片和 PDF。
- `verify.py`：核对图中的 NFA、DFA、子集和接受路径。

## 在 Markdown 中插图

先编辑 `.dot`，然后生成图片。例如，在课程目录执行：

```powershell
dot -Tpng -Gdpi=220 assignment2/diagrams/ex1_nfa_3.dot -o assignment2/diagrams/ex1_nfa_3.png
```

`-Tpng` 选择输出格式，`-Gdpi=220` 设置分辨率，`-o` 指定输出文件。
这些参数的说明见 [Graphviz 命令行文档](https://graphviz.org/doc/info/command.html)。

在 `assignment_2.md` 里用普通图片语法引用它：

```markdown
![Exercise 1: Thompson NFA](assignment2/diagrams/ex1_nfa_3.png)
```

图片路径相对于 Markdown 文件。修改 `.dot` 后需要重新生成 PNG；
这里的流程把 DOT 源文件与正文分开保存。若将 DOT 放进代码围栏，
仍需另行配置支持 Graphviz 的渲染器才能把该代码块变成图。

PNG 适合本次作业的 Markdown 预览和 PDF 导出。若想单独获得矢量图，
可执行 `dot -Tsvg input.dot -o output.svg`；本次正文继续引用 PNG。

正文使用普通 Markdown 图片语法。图中的状态使用实线圆圈，接受状态使用双圆圈；
NFA 状态只用数字编号。连接两个 NFA 时合并边界状态，与课件和 Exercise 1 一致。

## 一键重建

在课程目录的 PowerShell 中执行：

```powershell
.\assignment2\build.ps1
```

只更新图片：

```powershell
.\assignment2\build.ps1 -FiguresOnly
```

脚本会切换到 Markdown 所在目录，因此从其他工作目录调用也可以。
如果 PowerShell 的脚本执行策略阻止运行，可用以下命令仅为这次进程放行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\assignment2\build.ps1
```

单独导出 PDF 的核心命令是：

```powershell
pandoc assignment_2.md --pdf-engine=xelatex -V papersize:a4 -V geometry:margin=20mm -V fontsize:10pt -o assignment_2.pdf
```

Pandoc 用 LaTeX 引擎生成 PDF；单独成段的 Markdown 图片会成为带题注的插图。
参见 [Pandoc 的 PDF 导出说明](https://pandoc.org/MANUAL.html#creating-a-pdf)
和 [图片说明](https://pandoc.org/MANUAL.html#extension-implicit_figures)。

## 解答核对与提交

```powershell
python .\assignment2\verify.py
```

核对脚本只使用 Python 标准库和已经安装的 `dot`。它直接读取 Markdown 和 DOT，
检查两棵表达式树、全部七个 NFA 构造阶段、两张 NFA 转移表、起始与接受状态、正文中的 move 集与
ε-闭包、完整子集表、全部 DFA 转移，以及六个测试字符串在 NFA 和 DFA 中的
接受判断与所写路径（包含全部 ε-转移）。拒绝说明中给出的可达状态集和路径经过
的状态也会核对。

脚本用独立的 Thompson 构造器生成参考 NFA；参考构造采用 ε-边连接片段。
它遍历自动机子集状态的有限乘积，精确检查每个中间阶段和最终 NFA、DFA 的语言
等价性，覆盖所有字符串。此外，它将长度 0 至 8 的全部 10,352 个字符串与
Python 正则匹配结果比较。修改正文或图后可重新运行核对；请不要使用会关闭
断言检查的 `python -O`。

正文沿用了作业 1 的署名 Yihao Jiang。提交前请核对姓名，并将 PDF 重命名为
题目要求的 `你的学号_HW2.pdf`。题目写明的截止时间为 2026 年 10 月 10 日 23:59。
