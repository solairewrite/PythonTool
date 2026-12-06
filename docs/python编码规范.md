# Python 编码规范

本仓库是个人日常脚本库，规范只求「一眼能看懂、格式化器不会再改」。新建脚本照最后的模板写。

## 1. 文件头

固定两行，放在文件第一行：

```python
# Date: 2022-11-02
# Desc: 按番号从 AV.txt 抓女优名写回文件名
```

- `Date` 是**创建日期**，格式 `YYYY-MM-DD`，之后不随修改更新（改动历史看 git）。
- `Desc` 一句话说「做什么」，动词开头、≤20 字、不加句末标点；不写实现细节。
- 不写 `Author`（单人项目，无信息量）。
- 冒号后一个空格，**不做列对齐**。
- 学习类脚本允许在 `Desc` 下再追加说明行（如 `demos/tkinter/*.py` 的控件清单、`_99` 的处理步骤），这些行紧跟在 `Desc` 后面，与 import 之间空一行。

## 2. 导入

三组，组间空一行，顺序：标准库 → 第三方 → 本地模块。

```python
import os
import re

from colorama import init, Fore
import chardet
from zhconv import convert

from _00_porn_tool import porn_pattern, porn_root_folder
```

- 会打印的脚本都带 `from colorama import init, Fore`；纯库/纯数据文件不加（`common/compare_list.py`、`docs/read_1024/read_1024.py`、`ue/config.py`）。
- 导入按「脚本所在目录」解析，所以同级模块直接 `from _00_porn_tool import ...`。
- 跨目录（如 `code/` 用 `common/`）才在脚本顶部用 `sys.path` 兜底，且必须写在目标 import 之前：

```python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from common.print_percent import PrintPercent
```

## 3. 变量分区

模块级变量分两块，用固定宽度的注释分隔（左右各 30 个 `-`，标签统一 2 字）：

```python
# ------------------------------ 配置 ------------------------------
folder = os.path.join(porn_root_folder, current_folder)
only_see_no_modify = 0

# ------------------------------ 状态 ------------------------------
files = []
change_num = 0
```

- `配置`：运行前要改的路径、开关、正则、名字表。
- `状态`：跑起来之后自己攒的列表、字典、计数器。
- 只有配置就只写配置块；两者都没有（纯函数脚本）两块都不写。
- 分区标题下面**不留空行**，直接写变量；分区间空一行。

## 4. 模块级只允许声明和定义

模块级只有：文件头、import、配置、状态、`def` / `class`。**不允许执行语句**——所有执行都进 `main()`（`book_progress.py` 以前是顶层直接 `open()`，一 import 就崩）。

例外：GUI demo 允许在模块级创建窗口对象（`demos/tkinter/tkinter3.py` 的 `window` / `photo`），跨目录导入的 `sys.path` 兜底也必须在模块级。

## 5. main()

`main()` 只放**调用顺序**，不搬函数体：

```python
def main():
    read_folder()
    read_file_with_actress()
    change_porn_names()
```

文件末尾固定：

```python
if __name__ == '__main__':
    init(autoreset=True)
    main()
```

`init(autoreset=True)` 放在 `if __name__` 里而不是 `main()` 里——被别的脚本 import 时不动控制台状态。

## 6. 排版（保证 Ctrl+K+D 之后不再变）

| 项 | 规则 |
|---|---|
| 缩进 | 4 空格，不用 Tab |
| 顶层 `def` / `class` / `if __name__` | 前面 2 个空行（格式化器默认值，写 1 个会被补） |
| 分区之间 | 1 个空行 |
| 行宽 | ≤ 120 字符（IDE 默认右边距） |
| 行尾 | 不留空格 |
| 文件尾 | 单个换行 |
| 编码 | UTF-8，无 BOM |
| 换行符 | LF（`.gitattributes` 固定 `*.py eol=lf`；`.bat` 保持 CRLF，否则 cmd 解析异常） |
| 括号内换行 | 不手排，交给格式化器认可的写法（参数多时每行一个并加尾逗号） |

## 7. 命名

- 模块名 snake_case，动词开头：`stat_` / `format_` / `move_` / `open_` / `grab_` / `strip_` / `count_` / `compare_` / `extract_`。
- 流水线保留 `_NN_` 前缀表示执行顺序（模块名不能以数字开头，所以必须带前导下划线）。
- `_00_` 只给共享 base，总入口用 `_99_`。
- 类名 PascalCase，函数/变量 snake_case。

## 8. 目录

```
py/common   跨脚本复用的库
py/code     代码统计、编码转换
py/media    照片、剧集文件名处理
py/porn     视频目录处理流水线
py/ue       UE 相关
py/docs     读书进度、网页爬取
py/demos    学习示例
bin         双击入口(.bat，以 %~dp0 定位)
archive     弃用脚本
```

## 9. 新建脚本模板

```python
# Date: ${YEAR}-${MONTH}-${DAY}
# Desc: 

import os

from colorama import init, Fore


# ------------------------------ 配置 ------------------------------
# 运行前要改的路径、开关写这里

# ------------------------------ 状态 ------------------------------
# 运行中累积的列表、计数写这里


def main():
    pass


if __name__ == '__main__':
    init(autoreset=True)
    main()
```

PyCharm 路径：Settings → Editor → File and Code Templates → Files → Python Script。

## 10. 自检

改完跑一遍：

```powershell
py -3 -m compileall -q py archive
```

顺便查换行符和 BOM（应输出空列表）：

```powershell
py -3 -c "import pathlib as p; fs=[f for d in ('py','archive') for f in p.Path(d).rglob('*.py')]; print([str(f) for f in fs if b'\r' in f.read_bytes() or f.read_bytes().startswith(b'\xef\xbb\xbf')])"
```

再挑一个改过的文件按一次 Ctrl+K+D；若还产生 diff，说明规则有漏项，补进本文档。
