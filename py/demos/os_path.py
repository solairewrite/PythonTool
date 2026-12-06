# Date: 2019-12-06
# Desc: os.path 各函数说明

import os

from colorama import init, Fore


def main():
    # __file__              当前模块路径
    # os.getcwd()           目录路径
    # os.path.abspath('..') 上级目录
    # os.path.abspath()     绝对路径
    # os.path.split()       传入文件路径,输出目录和文件名; 传入目录,输出上级目录和文件夹名
    # os.path.splitext      分离文件名和拓展名,文件后缀
    # os.path.relpath(A, B) 获取相对路径 B->A
    # os.listdir()          目录下所有文件
    # os.path.exists()      文件/文件夹是否存在
    # os.path.join()        连接路径
    print(Fore.YELLOW + '相对路径')
    print('__file__       ', __file__)
    print("abspath('..')  ", os.path.abspath('..'))
    print('dirname        ', os.path.dirname(__file__))
    print('split          ', os.path.split(__file__))

    print()
    print(Fore.YELLOW + '绝对路径')
    print('abspath(file)  ', os.path.abspath(__file__))
    print('getcwd         ', os.getcwd())


if __name__ == '__main__':
    init(autoreset=True)
    main()
