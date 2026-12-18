from PIL import Image
import numpy as np
from PIL import ImageChops
import matplotlib.pyplot as plt
from PIL import ImageStat as stat


def xd():
    print("SIema działam")


def rysuj_ramke_kolor(w, h, grub, kolor):
    t = (h, w, 3)
    tab = np.ones(t, dtype=np.uint8)
    tab[:] = kolor
    z1 = h - grub
    z2 = w - grub
    tab[grub:z1, grub:z2] = 100, 200, 30
    return tab


def odkoduj(obraz, obraz_zakodowany):
    t_obraz = np.asarray(obraz)
    t_kodowany = np.asarray(obraz_zakodowany)
    h, w, d = t_obraz.shape
    t_kod = np.ones((h, w), dtype=np.uint8) * 255
    for i in range(h):
        for j in range(w):
            for k in range(d):
                if t_obraz[i, j, k] != t_kodowany[i, j, k]:
                    t_kod[i, j] = 0
    return Image.fromarray(t_kod)


def policz_czarne(obraz):
    tab = np.asarray(obraz)
    h, w = tab.shape
    ile = 0
    for i in range(h):
        for j in range(w):
            if tab[i, j] == 0:
                ile = ile + 1
    return ile


def szary(w, h, a, b):
    t = (h, w)
    tab = np.zeros(t, dtype=np.uint8)
    for i in range(h):
        for j in range(w):
            tab[i, j] = (a * i ** 2 + b * j ** 2) % 256
    return tab


def wstaw_w_kolorze(obraz_bazowy, obraz_wstawiany, m, n, kolor_bialych, kolor_czarnych):
    tab = np.asarray(obraz_bazowy).copy()
    tab_w = np.asarray(obraz_wstawiany)
    h, w = tab_w.shape
    for i in range(h):
        for j in range(w):
            if tab_w[i, j] == True:
                tab[n + i, m + j] = kolor_bialych
            else:
                tab[n + i, m + j] = kolor_czarnych
    return Image.fromarray(tab)


def rysuj_po_skosie_szare(h, w, a, b):
    t = (h, w)
    tab = np.zeros(t, dtype=np.uint8)
    for i in range(h):
        for j in range(w):
            tab[i, j] = (a*i + b*j) % 256
    return tab


if __name__ == '__main__':
    im = Image.open("zdj/bek4.png")
    tab_rgb = np.asarray(im)
    h, w, d = tab_rgb.shape

    tab_alfa = rysuj_po_skosie_szare(h, w, -30, -20)
    alfa = np.expand_dims(tab_alfa, axis=-1)
    tab_rgba = np.concatenate((tab_rgb, alfa), axis=-1)

    im_rgba = Image.fromarray(tab_rgba)
    print("tryb:", im_rgba.mode)
    print("rozmiar:", im_rgba.size)

    s = stat.Stat(im_rgba)
    print("mediana:", s.median)

    im_rgba.save("bek4_rgba.png")
    im_rgba.show()
