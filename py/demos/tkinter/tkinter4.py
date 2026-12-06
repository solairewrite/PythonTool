# Date: 2020-09-14
# Desc: tk 文件选择框

from colorama import init, Fore
import tkinter as tk
import tkinter.filedialog as tkfile


def choose_file():
    filename = tkfile.askopenfilename()
    print(filename)


def choose_folder():
    folder = tkfile.askdirectory()
    print(folder)


def main():
    window = tk.Tk()
    window.geometry('400x300')

    button = tk.Button(window, text='选择文件', command=choose_file)
    button.pack()

    button = tk.Button(window, text='选择文件夹', command=choose_folder)
    button.pack()

    window.mainloop()


if __name__ == '__main__':
    init(autoreset=True)
    main()
