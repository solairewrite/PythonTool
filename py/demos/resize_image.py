# Date: 2020-04-19
# Desc: 改图片格式/尺寸（需 pillow）

from colorama import init, Fore
from PIL import Image

# ------------------------------ 配置 ------------------------------
path = 'D:\\0_Download\\游戏.png'
new_size = (192, 192)


# png转ico
def png_to_ico():
    img = Image.open(path)
    # .ico文件需要用用画图打开
    tpath = path.replace('.png', '.ico')
    img.save(tpath)


# png转jpg
def png_to_jpg():
    img = Image.open(path)
    png = Image.new('RGB', img.size, (255, 255, 255))
    png.paste(img, img)
    tpath = path.replace('.png', '.jpg')
    png.save(tpath)


# png修改尺寸
def png_new_size(size):
    img = Image.open(path)
    new_img = img.resize(size)
    tpath = path.replace('.png', '{}x{}.png'.format(size[0], size[1]))
    new_img.save(tpath)


def main():
    png_to_ico()
    png_to_jpg()
    png_new_size(new_size)


if __name__ == '__main__':
    init(autoreset=True)
    main()
