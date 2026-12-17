from PIL import Image
import numpy as np
from PIL import ImageChops
import matplotlib.pyplot as plt
from PIL import ImageStat as stat


def statystyki(obraz):
    s = stat.Stat(obraz)
    print("extrema ", s.extrema)
    print("count ", s.count)
    print("mean ", s.mean)
    print("median ", s.median)
    print("stddev ", s.stddev)


def wstaw_inicjaly(obraz, inicjaly, m, n, kolor):
    wynik = obraz.copy()
    w, h = wynik.size
    w_i, h_i = inicjaly.size

    for x in range(w_i):
        for y in range(h_i):
            if inicjaly.getpixel((x, y)) == 0:
                if m + x < w and n + y < h:
                    wynik.putpixel((m + x, n + y), kolor)

    return wynik


def wstaw_inicjaly_maska(obraz, inicjaly, m, n):
    wynik = obraz.copy()
    w, h = wynik.size
    w_i, h_i = inicjaly.size

    for x in range(w_i):
        for y in range(h_i):
            if inicjaly.getpixel((x, y)) == 0:
                if m + x < w and n + y < h:
                    r, g, b = wynik.getpixel((m + x, n + y))
                    wynik.putpixel((m + x, n + y), (255 - r, 255 - g, 255 - b))

    return wynik


def kontrast(obraz, wsp_kontrastu):
    mn = ((255 + wsp_kontrastu) / 255) ** 2
    tab = np.asarray(obraz).astype(float)
    tab = 128 + (tab - 128) * mn
    tab = np.clip(tab, 0, 255)
    return Image.fromarray(tab.astype(np.uint8))


def transformacja_logarytmiczna(obraz):
    tab = np.asarray(obraz).astype(float)
    tab = 255 * np.log(1 + tab / 255)
    return Image.fromarray(tab.astype(np.uint8))


def filtr_liniowy(obraz, a, b):
    tab = np.asarray(obraz).astype(float)
    tab = tab * a + b
    tab = np.clip(tab, 0, 255)
    return Image.fromarray(tab.astype(np.uint8))


def transformacja_gamma(obraz, gamma):
    tab = np.asarray(obraz).astype(float)
    tab = (tab / 255) ** (1 / gamma) * 255
    return Image.fromarray(tab.astype(np.uint8))


def skopiuj_obraz_w_zakresie(obraz, m, n, m1, n1, w_z, h_z):
    wynik = obraz.copy()
    w, h = obraz.size

    for x in range(w_z):
        for y in range(h_z):
            if m + x < w and n + y < h and m1 + x < w and n1 + y < h:
                piksel = obraz.getpixel((m + x, n + y))
                wynik.putpixel((m1 + x, n1 + y), piksel)

    return wynik


def skopiuj_obraz_w_zakresie_crop(obraz, m, n, m1, n1, w_z, h_z):
    wynik = obraz.copy()
    w, h = obraz.size

    w_z = min(w_z, w - m, w - m1)
    h_z = min(h_z, h - n, h - n1)
    if w_z <= 0 or h_z <= 0:
        return wynik

    wycinek = obraz.crop((m, n, m + w_z, n + h_z))
    wynik.paste(wycinek, (m1, n1))
    return wynik


def konwertuj_L(obraz, w1, w2, w3):
    r, g, b = obraz.split()

    r = np.clip(np.asarray(r) * w1, 0, 255)
    g = np.clip(np.asarray(g) * w2, 0, 255)
    b = np.clip(np.asarray(b) * w3, 0, 255)

    r = Image.fromarray(r.astype(np.uint8))
    g = Image.fromarray(g.astype(np.uint8))
    b = Image.fromarray(b.astype(np.uint8))

    wynik = ImageChops.add(r, g)
    wynik = ImageChops.add(wynik, b)
    return wynik


def dodaj_wartosc_tablica(obraz, wartosc):
    T = np.array(obraz, dtype=int)
    T = T + wartosc
    T = np.clip(T, 0, 255)
    return Image.fromarray(T.astype(np.uint8))


if __name__ == '__main__':
    # Zad 1
    obraz = Image.open("baby_yoda.png")
    inicjaly = Image.open("inicjaly.bmp")
    print("obraz:", obraz.mode, obraz.size)
    print("inicjaly:", inicjaly.mode, inicjaly.size)

    w, h = obraz.size
    w_i, h_i = inicjaly.size

    # Zad 2a
    obraz1 = wstaw_inicjaly(obraz, inicjaly, w - w_i, h - h_i, (255, 0, 0))
    obraz1.save("obraz1.png")

    # Zad 2b
    obraz2 = wstaw_inicjaly_maska(obraz, inicjaly, (w - w_i) // 2, (h - h_i) // 2)
    obraz2.save("obraz2.png")

    # Zad 4a
    k1 = kontrast(obraz, 10)
    k2 = kontrast(obraz, 50)
    k3 = kontrast(obraz, 100)

    plt.figure(figsize=(16, 12))
    plt.subplot(2, 2, 1)
    plt.imshow(obraz)
    plt.title("obraz oryginalny")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(k1)
    plt.title("kontrast(obraz, 10)")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(k2)
    plt.title("kontrast(obraz, 50)")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(k3)
    plt.title("kontrast(obraz, 100)")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.1)
    plt.savefig('fig2.png')
    plt.show()

    """
    Im większy wsp_kontrastu, tym większy kontrast, a dla 0 obraz się nie zmienia.
    Przy dużych wartościach (np. 100) giną szczegóły w jasnych i ciemnych miejscach.
    """

    # Zad 4b
    obraz_log = transformacja_logarytmiczna(obraz)
    obraz_lin = filtr_liniowy(obraz, 2, 100)

    plt.figure(figsize=(18, 5))
    plt.subplot(1, 3, 1)
    plt.imshow(obraz)
    plt.title("obraz oryginalny")
    plt.axis('off')
    plt.subplot(1, 3, 2)
    plt.imshow(obraz_log)
    plt.title("transformacja logarytmiczna")
    plt.axis('off')
    plt.subplot(1, 3, 3)
    plt.imshow(obraz_lin)
    plt.title("filtr liniowy a=2, b=100")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.05)
    plt.savefig('fig3.png')
    plt.show()

    print("--- statystyki obraz ---")
    statystyki(obraz)
    print("--- statystyki obraz_log ---")
    statystyki(obraz_log)
    print("--- statystyki obraz_lin ---")
    statystyki(obraz_lin)

    """
    Po transformacji logarytmicznej obraz jest ciemniejszy i nie ma bieli (max 176).
    Filtr liniowy prawie cały obraz wybiela, bo każdy piksel powyżej 77 daje 255.
    """

    # Zad 4c
    g1 = transformacja_gamma(obraz, 0.3)
    g2 = transformacja_gamma(obraz, 2)
    g3 = transformacja_gamma(obraz, 10)

    plt.figure(figsize=(16, 12))
    plt.subplot(2, 2, 1)
    plt.imshow(obraz)
    plt.title("obraz oryginalny")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(g1)
    plt.title("transformacja_gamma(obraz, 0.3)")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(g2)
    plt.title("transformacja_gamma(obraz, 2)")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(g3)
    plt.title("transformacja_gamma(obraz, 10)")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.1)
    plt.savefig('fig4.png')
    plt.show()

    """
    Gamma mniejsza od 1 przyciemnia obraz, a większa od 1 go rozjaśnia.
    Dla dużej gammy (np. 10) obraz jest prawie cały biały.
    """

    # Zad 5
    # wycinek z kulką (lewy górny róg w (60, 280), rozmiar 75 x 95)
    obraz5 = skopiuj_obraz_w_zakresie_crop(obraz, 60, 280, w - 40, 20, 75, 95)
    obraz5 = skopiuj_obraz_w_zakresie_crop(obraz5, 60, 280, 400, h - 50, 75, 95)
    obraz5.save("obraz5.png")

    # sprawdzenie, czy wersja z crop daje to samo co wersja na pikselach
    obraz5_p = skopiuj_obraz_w_zakresie(obraz, 60, 280, w - 40, 20, 75, 95)
    obraz5_p = skopiuj_obraz_w_zakresie(obraz5_p, 60, 280, 400, h - 50, 75, 95)
    print("crop i getpixel/putpixel dają to samo:", np.array_equal(np.asarray(obraz5), np.asarray(obraz5_p)))

    # Zad 6a
    L_r = konwertuj_L(obraz, 1, 0, 0)
    L_g = konwertuj_L(obraz, 0, 1, 0)
    L_b = konwertuj_L(obraz, 0, 0, 1)
    L_rowne = konwertuj_L(obraz, 1 / 3, 1 / 3, 1 / 3)
    L_duze = konwertuj_L(obraz, 0.6, 0.6, 0.6)

    plt.figure(figsize=(18, 10))
    plt.subplot(2, 3, 1)
    plt.imshow(obraz)
    plt.title("obraz oryginalny")
    plt.axis('off')
    plt.subplot(2, 3, 2)
    plt.imshow(L_r, "gray")
    plt.title("wagi 1, 0, 0")
    plt.axis('off')
    plt.subplot(2, 3, 3)
    plt.imshow(L_g, "gray")
    plt.title("wagi 0, 1, 0")
    plt.axis('off')
    plt.subplot(2, 3, 4)
    plt.imshow(L_b, "gray")
    plt.title("wagi 0, 0, 1")
    plt.axis('off')
    plt.subplot(2, 3, 5)
    plt.imshow(L_rowne, "gray")
    plt.title("wagi 1/3, 1/3, 1/3")
    plt.axis('off')
    plt.subplot(2, 3, 6)
    plt.imshow(L_duze, "gray")
    plt.title("wagi 0.6, 0.6, 0.6")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.1)
    plt.savefig('konwersja_L.png')
    plt.show()

    """
    Wagi 1, 0, 0 (lub 0, 1, 0 albo 0, 0, 1) dają po prostu jeden kanał obrazu.
    Gdy suma wag jest większa od 1, obraz się prześwietla, a gdy mniejsza, ciemnieje.
    """

    # Zad 6b
    obraz_L1 = konwertuj_L(obraz, 299 / 1000, 587 / 1000, 114 / 1000)
    obraz_L1.save("obraz_L1.png")

    # Zad 6c
    obraz_L2 = obraz.convert('L')
    obraz_L2.save("obraz_L2.png")

    # Zad 6d
    L1 = Image.open("obraz_L1.png")
    L2 = Image.open("obraz_L2.png")
    print("tryby:", L1.mode, L2.mode)
    print("takie same:", np.array_equal(np.asarray(L1), np.asarray(L2)))
    diff_L = ImageChops.difference(L1, L2)
    print("--- statystyki diff_L ---")
    statystyki(diff_L)
    print("liczba różnych pikseli:", np.count_nonzero(np.asarray(diff_L)))

    """
    Obrazy wyglądają tak samo, ale prawie wszystkie piksele różnią się o 1 do 3.
    To przez to, że konwertuj_L ucina część po przecinku na każdym kanale osobno, a convert('L') zaokrągla raz na końcu.
    """

    # Zad 7a
    T = np.array(obraz, dtype='uint8')
    T += 100
    obraz_wynik = Image.fromarray(T, "RGB")

    print("piksel (400, 100) oryginał:", obraz.getpixel((400, 100)))
    print("piksel (400, 100) tablica T += 100:", obraz_wynik.getpixel((400, 100)))

    """
    Tablica uint8 liczy modulo 256, więc np. 200 + 100 daje 44 i jasne miejsca robią się ciemne.
    Metoda point obcina wynik do 255, więc obraz jest po prostu jaśniejszy.
    """

    # Zad 7b
    obraz_tablica = dodaj_wartosc_tablica(obraz, 100)
    print("piksel (400, 100) dodaj_wartosc_tablica:", obraz_tablica.getpixel((400, 100)))

    plt.figure(figsize=(16, 6))
    plt.subplot(1, 2, 1)
    plt.imshow(obraz_wynik)
    plt.title("T += 100")
    plt.axis('off')
    plt.subplot(1, 2, 2)
    plt.imshow(obraz_tablica)
    plt.title("dodaj_wartosc_tablica(obraz, 100)")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.05)
    plt.savefig('fig5.png')
    plt.show()
