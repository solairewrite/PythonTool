# Python
用Python3做了一些便利的小工具  
脚本清单见 [目录.md](目录.md)，代码风格见 [docs/python编码规范.md](docs/python编码规范.md)

## 目录结构
```
py/common   跨脚本复用的库(进度条/列表对比/git读取)
py/code     代码统计、编码转换
py/media    照片、剧集文件名处理
py/porn     视频目录处理流水线(日常主力)
py/ue       UE相关(禁止优化/生成lua/日志提取)
py/docs     读书进度、网页爬取
py/demos    学习示例
bin         双击入口(.bat)
archive     归档的失效脚本
```

## 命令
+ 查看python版本  
`py -3 -V`  
+ 运行python  
`cd` 到脚本所在目录, `py -3 文件名.py`  
导入按"脚本所在目录"计算, 所以同级模块直接 `from _00_porn_tool import ...`
+ .bat 运行 .py  
```
@echo off
cd /d "%~dp0..\py\porn"
cmd /k py -3 _03_format_porn_name.py
```
`%~dp0` = bat 自身所在目录, 双击位置无关
+ 安装包,镜像  
py -3 -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple chardet
+ 更新pip  
py -3 -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple --upgrade pip

## import module
+ 同级模块  
`from _00_porn_tool import porn_root_folder`  
用 cmd 时先 `cd` 到脚本目录; 用 PyCharm 时把运行配置的 Working directory 设成脚本目录
+ 跨目录模块  
在脚本顶部兜底, 不用改 Sources Root:  
```python
import os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from common.print_percent import PrintPercent
```

## 创建.exe文件
+ 安装  
`py -3 -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pyinstaller`  
+ 检测  
`pyinstaller --version`  
+ 创建.exe  
`pyinstaller -F F:\Learn\Python\py\Test.py`  
.exe文件在dist目录下  
建议cd进入文件夹执行命令,因为会产生其他文件,便于删除  
参数:
    + -F: 生成单个可执行文件  
    + -w: 程序运行时不显示cmd  
    + --distpath Dir: 指定exe路径,默认当前路径
    + -i Dir: icon,需要移动.exe文件位置才能看到
    + --hidden-import ModuleName: 导入包
+ 注意  
被 import 的 .py 导入的模块,需要 --hidden-import  
.exe警告记录在build/warn-XXX.txt  

## 概念
Python程序运行时,从模块顶层开始,逐行执行,不需要程序入口(main())  
+ `if __name__ == '__main__'`  
仅运行当前代码,不运行import的代码  
+ `__name__`  
内置变量,指当前模块  
如果是被执行的.py文件,值为`'__main__'`  
如果是被导入的模块,值为模块名  
+ `__main__`  
被执行的模块  
