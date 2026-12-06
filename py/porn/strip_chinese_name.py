# Date: 2022-09-18
# Desc: 去掉文件名里的中文

import os

from colorama import init, Fore

from _00_porn_tool import porn_root_folder

# ------------------------------ 配置 ------------------------------
folder = os.path.join(porn_root_folder, '24')


def read_folder(inpath):
    for item in os.listdir(inpath):
        sub_path = os.path.join(inpath, item)
        if os.path.isfile(sub_path):
            filename, end = os.path.splitext(item)
            has_chinese = False
            new_filename = ''
            for char in filename:
                if 0 <= ord(char) < 256:
                    new_filename += char
                else:
                    has_chinese = True
                    break
            if has_chinese:
                new_filename = new_filename.strip()
                new_path = folder + '\\' + new_filename + end
                print('   ' + sub_path)
                print(Fore.CYAN + '-> ' + new_path)
                os.rename(sub_path, new_path)


def main():
    read_folder(folder)


if __name__ == '__main__':
    init(autoreset=True)
    main()
