from PIL import Image
import numpy as np
from PIL import ImageChops
from PIL import ImageStat as stat
import matplotlib.pyplot as plt

def ocen_czy_identyczne(obraz1, obraz2):
    w1, h1 = obraz1.size
    w2, h2 = obraz2.size

    if obraz1.mode != obraz2.mode:
        print("obrazy nie są identyczne, bo mają różne tryby")
        return
    if w1 != w2 or h1 != h2:
        print("obrazy nie są identyczne, bo mają różne rozmiary")
        return

    for x in range(w1):
        for y in range(h1):
            if obraz1.getpixel((x, y)) != obraz2.getpixel((x, y)):
                print("obrazy nie są identyczne, bo mają różne wartości pikseli")
                return

    print("obrazy identyczne")

def pokaz_roznice(obraz_wejsciowy):
    r, g, b = obraz_wejsciowy.split()

    r = np.asarray(r) / np.asarray(r).max() * 255
    g = np.asarray(g) / np.asarray(g).max() * 255
    b = np.asarray(b) / np.asarray(b).max() * 255

    r = Image.fromarray(r.astype(np.uint8))
    g = Image.fromarray(g.astype(np.uint8))
    b = Image.fromarray(b.astype(np.uint8))

    return Image.merge(obraz_wejsciowy.mode, (r, g, b))


def wstaw_inicjaly(obraz_bazowy, obraz_wstawiany, m, n, kolor):
    tab = np.array(obraz_bazowy)
    w, h = obraz_bazowy.size
    w_i, h_i = obraz_wstawiany.size

    for x in range(w_i):
        for y in range(h_i):
            if obraz_wstawiany.getpixel((x, y)) == 0:
                if m + x < w and n + y < h:
                    tab[n + y][m + x] = kolor

    return Image.fromarray(tab)

def odkoduj(obraz1, obraz2):
    w, h = obraz1.size
    tab = np.zeros((h, w), dtype=np.uint8)

    for x in range(w):
        for y in range(h):
            if obraz1.getpixel((x, y)) != obraz2.getpixel((x, y)):
                tab[y][x] = 255

    return Image.fromarray(tab)


if __name__ == '__main__':
    # Zad 6a
    obraz = Image.open("beksinski.png")
    obraz1 = Image.open("beksinski1.png")
    obraz2 = Image.open("beksinski2.png")
    obraz3 = Image.open("beksinski3.png")

    ocen_czy_identyczne(obraz, obraz1)
    ocen_czy_identyczne(obraz, obraz2)
    ocen_czy_identyczne(obraz, obraz3)

    # Zad 7
    w1 = Image.open("obraz.png")
    w2 = Image.open("im_jpg3.jpg")
    diff = ImageChops.difference(w1, w2)
    w3 = pokaz_roznice(diff)

    # Zad 7c
    plt.figure(figsize=(16, 12))
    plt.subplot(2, 2, 1)
    plt.imshow(w1)
    plt.title("im")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(w2)
    plt.title("im_jpg3")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(diff)
    plt.title("diff")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(w3)
    plt.title("pokaz_roznice(diff)")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.1)
    plt.savefig('fig2.png')
    plt.show()

    # Zad 8a
    inicjaly = Image.open("inicjaly.bmp")
    w_i, h_i = inicjaly.size

    wynik = wstaw_inicjaly(w1, inicjaly, 1280 - w_i, 0, [255, 0, 0])
    wynik = wstaw_inicjaly(wynik, inicjaly, 0, 860 - h_i, [0, 255, 0])
    wynik = wstaw_inicjaly(wynik, inicjaly, 1280 - w_i // 2, 430, [0, 0, 255])
    wynik.save("obraz_inicjaly.png")

    # Zad 9
    jesien = Image.open("jesien.jpg")
    zakodowany = Image.open("zakodowany1.bmp")
    kod2 = odkoduj(jesien, zakodowany)
    kod2.save("kod2.bmp")

    ocen_czy_identyczne(kod2, Image.open("kod.bmp"))
