# Date: 2023-04-30
# Desc: 给视频文件名补上指定女优名

import os

from colorama import init, Fore

from _00_porn_tool import is_video_fullname, porn_root_folder, current_folder

# ------------------------------ 配置 ------------------------------
folder = os.path.join(porn_root_folder, current_folder)

bModify = 1
actress_name = '蓝芽水月'


def read_folder(inpath):
    for index, item in enumerate(os.listdir(inpath)):
        if not is_video_fullname(item):
            continue

        sub_path = os.path.join(inpath, item)
        if os.path.isfile(sub_path):
            color = ''
            filename, end = os.path.splitext(item)

            if actress_name not in filename:
                filename = filename.strip() + ' ' + actress_name
                filename = str(filename).upper()

                new_path = folder + '\\' + filename + end
                print(color + '{} {} -> {}'.format(str(index).ljust(3), sub_path.ljust(30), new_path))
                if bModify:
                    os.rename(sub_path, new_path)


def main():
    read_folder(folder)


if __name__ == '__main__':
    init(autoreset=True)
    main()
