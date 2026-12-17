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


def histogram_palety(obraz, liczba_kolorow):
    hist = obraz.histogram()
    return hist[:liczba_kolorow]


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


if __name__ == '__main__':
    # Zad 1
    img = Image.open("olsztyn.jpg")
    print("img:", img.mode, img.size)

    adaptive_img = img.convert("P", palette=Image.ADAPTIVE, colors=16)
    standard_img = img.quantize(colors=16, method=Image.MEDIANCUT, kmeans=0)
    adaptive_img.save("adaptive_img.png")
    standard_img.save("standard_img.png")

    plt.figure(figsize=(18, 5))
    plt.subplot(1, 3, 1)
    plt.imshow(img)
    plt.title("img (oryginał)")
    plt.axis('off')
    plt.subplot(1, 3, 2)
    plt.imshow(adaptive_img)
    plt.title("adaptive_img (16 kolorów)")
    plt.axis('off')
    plt.subplot(1, 3, 3)
    plt.imshow(standard_img)
    plt.title("standard_img (16 kolorów)")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.05)
    plt.savefig('fig1.png')
    plt.show()

    # Zad 1a
    print("--- statystyki adaptive_img ---")
    statystyki(adaptive_img)
    print("--- statystyki standard_img ---")
    statystyki(standard_img)
    print("takie same:", np.array_equal(np.asarray(adaptive_img), np.asarray(standard_img)))
    print("palety takie same:", adaptive_img.getpalette() == standard_img.getpalette())

    """
    Statystyki są liczone na indeksach palety (od 0 do 15), a nie na kolorach.
    Wyszły identyczne, bo oba obrazy mają te same indeksy i tę samą paletę.
    """

    # Zad 1b
    print("długość zwykłego histogramu:", len(adaptive_img.histogram()))
    hist_adaptive = histogram_palety(adaptive_img, 16)
    hist_standard = histogram_palety(standard_img, 16)
    print("histogram adaptive_img:", hist_adaptive)
    print("histogram standard_img:", hist_standard)

    plt.figure(figsize=(16, 6))
    plt.subplot(1, 2, 1)
    plt.title("histogram adaptive_img")
    plt.bar(range(16), hist_adaptive)
    plt.subplot(1, 2, 2)
    plt.title("histogram standard_img")
    plt.bar(range(16), hist_standard)
    plt.savefig('histogramy.png')
    plt.show()

    """
    Zwykły histogram ma 256 pozycji, ale niezerowe jest tylko pierwsze 16, więc zostawiamy hist[:16].
    Oba histogramy są takie same, bo obrazy mają identyczne indeksy i paletę.
    """

    # Zad 2a
    im = Image.open("obraz.png")
    im1 = im.convert("YCbCr")
    print("im:", im.mode, "im1:", im1.mode)

    # Zad 2b
    im2 = im1.convert("RGB")
    print("piksel (0, 0) im:", im.getpixel((0, 0)))
    print("piksel (0, 0) im1:", im1.getpixel((0, 0)))
    print("piksel (0, 0) im2:", im2.getpixel((0, 0)))

    ocen_czy_identyczne(im, im2)
    diff = ImageChops.difference(im, im2)
    print("--- statystyki diff ---")
    statystyki(diff)

    plt.figure(figsize=(16, 12))
    plt.subplot(2, 2, 1)
    plt.imshow(im)
    plt.title("im")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(im2)
    plt.title("im2")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(diff)
    plt.title("diff")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(pokaz_roznice(diff))
    plt.title("pokaz_roznice(diff)")
    plt.axis('off')
    plt.subplots_adjust(wspace=0.05, hspace=0.1)
    plt.savefig('fig2.png')
    plt.show()

    """
    Obrazy im i im2 nie są identyczne, ale piksele różnią się najwyżej o 3, a średnio o 0.5 do 1.6.
    Gołym okiem różnic nie widać, dopiero pokaz_roznice pokazuje, gdzie są.
    """
