# -*- coding: utf-8 -*-
# Térképszínezés - a tanári példakód szerkezete alapján (Python)
# (szomszédsági mátrix, 1-től indexelés, back(k) / ok(k) / afis()),
# kiegészítve:
#  - színtömb SZAVAKKAL (szinek) és ártömb (arak)
#  - b) legolcsóbb és legdrágább színezés
#  - c) általános: t ország, c szín (maxim-ig)
#  - d) rekurzív (back) ÉS iteratív (back_iterativ) megoldás
#  - e) vizualizáció (matplotlib)
#  - ciklusszámláló és futási idő mérés a táblázathoz
# PyCharm-ban és Google Colab-ban is fut (PyCharm: pip install matplotlib).

import time

maxim = 10
t = 4                                    # országok (csúcsok) száma
c = 5                                    # színek száma
v = [0] * maxim                          # v[i] = az i. ország színének sorszáma (1..c)
matrice = [[0] * maxim for _ in range(maxim)]   # szomszédsági mátrix

# Színek szavakkal és áraik (0. elem nem használt, mert 1-től indexelünk)
szinek = ["", "Fehér", "Fekete", "Piros", "Zöld", "Kék", "Sárga", "Lila", "Narancs", "Barna"]
arak = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
# a rajzhoz: a színek valódi árnyalata
rajz_szin = ["", "#ffffff", "#222222", "#e53935", "#43a047", "#1e88e5",
             "#fdd835", "#8e24aa", "#fb8c00", "#795548"]

# Eredmények
megoldasok = 0
ciklusok = 0
min_ar = 0
max_ar = 0
min_lista = []     # az ÖSSZES legolcsóbb színezés (holtverseny esetén több is lehet)
max_lista = []     # az ÖSSZES legdrágább színezés
kiir_mind = True   # False -> csak a min/max-ot írja ki


def afis():
    global megoldasok, min_ar, max_ar, min_lista, max_lista
    ar = 0
    for i in range(1, t + 1):
        ar += arak[v[i]]
    if kiir_mind:
        print(" ".join(f"{i}:{szinek[v[i]]}" for i in range(1, t + 1)), f" ar={ar}")
    megoldasok += 1
    # olcsóbbat találtunk -> új lista; ugyanolyan olcsót -> hozzáadjuk
    if ar < min_ar:
        min_ar = ar
        min_lista = [v[:]]
    elif ar == min_ar:
        min_lista.append(v[:])
    # drágábbat találtunk -> új lista; ugyanolyan drágát -> hozzáadjuk
    if ar > max_ar:
        max_ar = ar
        max_lista = [v[:]]
    elif ar == max_ar:
        max_lista.append(v[:])


def ok(k):
    global ciklusok
    for i in range(1, k):
        ciklusok += 1
        if matrice[i][k] and v[i] == v[k]:
            return False
    return True


# d) REKURZÍV backtracking
def back(k):
    global ciklusok
    for i in range(1, c + 1):
        ciklusok += 1
        v[k] = i
        if ok(k):
            if k == t:
                afis()
            else:
                back(k + 1)


# d) ITERATÍV backtracking (ugyanaz, rekurzió nélkül)
def back_iterativ():
    global ciklusok
    k = 1
    v[k] = 0
    while k >= 1:
        v[k] += 1                        # következő szín
        if v[k] > c:                     # elfogytak a színek -> vissza
            k -= 1
            continue
        ciklusok += 1
        if ok(k):
            if k == t:
                afis()
            else:
                k += 1
                v[k] = 0                 # a következő ország elölről kezdi


def nullaz():
    global megoldasok, ciklusok, min_ar, max_ar, min_lista, max_lista
    megoldasok = 0
    ciklusok = 0
    min_ar = 10 ** 9
    max_ar = -1
    min_lista = []
    max_lista = []


def kiir_szinezesek(cim, ar, lista):
    print(f"{cim} színezések (ar={ar}), {len(lista)} db:")
    for j, sz in enumerate(lista, start=1):
        print(f"  {j}. " + " ".join(f"{i}:{szinek[sz[i]]}" for i in range(1, t + 1)))


def eredmeny(nev, ms):
    print(f"--- {nev} ---")
    print(f"Érvényes színezések: {megoldasok}")
    if megoldasok == 0:
        print("Nincs megoldás ennyi színnel!\n")
        return
    kiir_szinezesek("Legolcsóbb", min_ar, min_lista)
    kiir_szinezesek("Legdrágább", max_ar, max_lista)
    print(f"Ciklusok száma: {ciklusok}")
    print(f"Futási idő: {ms:.4f} ms\n")


# e) VIZUALIZÁCIÓ: felső sor = az ÖSSZES legolcsóbb, alsó sor = az ÖSSZES legdrágább színezés
def rajzol(fajlnev="szinezes_tanari.png"):
    import math
    import matplotlib.pyplot as plt
    poz = [None] + [(math.cos(math.pi / 2 + 2 * math.pi * (i - 1) / t),
                     math.sin(math.pi / 2 + 2 * math.pi * (i - 1) / t)) for i in range(1, t + 1)]
    oszlop = max(len(min_lista), len(max_lista))
    fig, axok = plt.subplots(2, oszlop, figsize=(3.6 * oszlop, 7.5), squeeze=False)
    for sor, (cim, lista, ar) in enumerate([("Legolcsóbb", min_lista, min_ar),
                                            ("Legdrágább", max_lista, max_ar)]):
        for j in range(oszlop):
            ax = axok[sor][j]
            ax.axis("off")
            if j >= len(lista):
                continue
            sz = lista[j]
            for a in range(1, t + 1):
                for b in range(a + 1, t + 1):
                    if matrice[a][b]:
                        ax.plot([poz[a][0], poz[b][0]], [poz[a][1], poz[b][1]], color="#888888", zorder=1)
            for i in range(1, t + 1):
                ax.scatter(*poz[i], s=1300, c=rajz_szin[sz[i]], edgecolors="black", linewidths=1.5, zorder=2)
                betu = "black" if szinek[sz[i]] in ("Fehér", "Sárga") else "white"
                ax.text(poz[i][0], poz[i][1], f"{i}\n{szinek[sz[i]]}", ha="center", va="center",
                        color=betu, fontsize=8, zorder=3)
            ax.set_title(f"{cim} {j + 1}. – ár: {ar}", fontsize=10)
            ax.margins(0.3)
    plt.tight_layout()
    plt.savefig(fajlnev, dpi=110)
    plt.show()


def main():
    global kiir_mind
    # a) 4 ország, 5 szín - a tanári példa térképe
    matrice[1][2] = matrice[2][1] = 1
    matrice[1][3] = matrice[3][1] = 1
    matrice[1][4] = matrice[4][1] = 1
    matrice[3][4] = matrice[4][3] = 1

    print(f"Országok: {t}, színek: {c} (" +
          ", ".join(f"{szinek[i]}={arak[i]}" for i in range(1, c + 1)) + ")\n")

    # 1) Az összes érvényes színezés kiírása (ezt NEM mérjük, mert a kiírás lassú)
    print("Összes érvényes színezés:")
    nullaz()
    back(1)
    print()

    # 2) Időmérés kiírás nélkül, hogy a rekurzív és az iteratív idő összehasonlítható legyen
    kiir_mind = False

    # Rekurzív
    nullaz()
    s = time.perf_counter()
    back(1)
    eredmeny("REKURZÍV", (time.perf_counter() - s) * 1000)

    # Iteratív
    nullaz()
    s = time.perf_counter()
    back_iterativ()
    eredmeny("ITERATÍV", (time.perf_counter() - s) * 1000)

    rajzol()


if __name__ == "__main__":
    main()