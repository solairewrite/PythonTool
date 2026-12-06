# Date: 2020-09-04
# Desc: 按行数算读书进度

from colorama import init, Fore


# ------------------------------ 配置 ------------------------------
# 书文件
path = 'F:\\Learn\\Notes\\书籍\\京华烟云.txt'
# 当前读到第几行
current_line = 12768

# ------------------------------ 状态 ------------------------------
line_index = 0
word_num = 0
current_word_num = 0


def main():
    global line_index, word_num, current_word_num

    with open(path, 'r', encoding='utf-8', errors='ignore') as file:
        for line in file:
            line_index += 1
            word_num += len(line)
            if line_index == current_line:
                current_word_num = word_num

    print(Fore.YELLOW + '行数 {}, 字数 {}'.format(line_index, word_num))
    print(Fore.CYAN + '{0:.0f}%'.format(current_word_num * 100 / word_num))


if __name__ == '__main__':
    init(autoreset=True)
    main()
