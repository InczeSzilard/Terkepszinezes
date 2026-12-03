// Térképszínezés - a tanári példakód szerkezete alapján (Java, NetBeans / Visual Studio Code)
// (szomszédsági mátrix, 1-től indexelés, back(k) / ok(k) / afis()),
// kiegészítve:
//  - színtömb SZAVAKKAL (szinek) és ártömb (arak)
//  - b) legolcsóbb és legdrágább színezés
//  - c) általános: t ország, c szín (maxim-ig)
//  - d) rekurzív (back) ÉS iteratív (backIterativ) megoldás
//  - ciklusszámláló és futási idő mérés a táblázathoz
// (az e) vizualizáció a Python változatban van)

import java.util.ArrayList;
import java.util.List;

public class Terkepszinezes {

    static final int maxim = 10;

    static int t = 4;                         // országok (csúcsok) száma
    static int c = 5;                         // színek száma
    static int[] v = new int[maxim];          // v[i] = az i. ország színének sorszáma (1..c)
    static int[][] matrice = new int[maxim][maxim];  // szomszédsági mátrix

    // Színek szavakkal és áraik (0. elem nem használt, mert 1-től indexelünk)
    static String[] szinek = {"", "Fehér", "Fekete", "Piros", "Zöld", "Kék", "Sárga", "Lila", "Narancs", "Barna"};
    static int[] arak =      {0,  10,      20,       30,      40,     50,    60,      70,     80,        90};

    // Eredmények
    static long megoldasok = 0;
    static long ciklusok = 0;
    static int minAr, maxAr;
    // az ÖSSZES legolcsóbb és legdrágább színezés (holtverseny esetén több is lehet)
    static List<int[]> minLista = new ArrayList<>(), maxLista = new ArrayList<>();
    static boolean kiirMind = true;           // false -> csak a min/max-ot írja ki

    static void afis() {
        int ar = 0;
        for (int i = 1; i <= t; i++) ar += arak[v[i]];
        if (kiirMind) {
            StringBuilder sb = new StringBuilder();
            for (int i = 1; i <= t; i++) sb.append(i).append(':').append(szinek[v[i]]).append(' ');
            System.out.println(sb + " ar=" + ar);
        }
        megoldasok++;
        // olcsóbbat találtunk -> új lista; ugyanolyan olcsót -> hozzáadjuk
        if (ar < minAr) { minAr = ar; minLista.clear(); minLista.add(v.clone()); }
        else if (ar == minAr) { minLista.add(v.clone()); }
        // drágábbat találtunk -> új lista; ugyanolyan drágát -> hozzáadjuk
        if (ar > maxAr) { maxAr = ar; maxLista.clear(); maxLista.add(v.clone()); }
        else if (ar == maxAr) { maxLista.add(v.clone()); }
    }

    static boolean ok(int k) {
        for (int i = 1; i < k; i++) {
            ciklusok++;
            if (matrice[i][k] == 1 && v[i] == v[k]) {
                return false;
            }
        }
        return true;
    }

    // d) REKURZÍV backtracking
    static void back(int k) {
        for (int i = 1; i <= c; i++) {
            ciklusok++;
            v[k] = i;
            if (ok(k)) {
                if (k == t) {
                    afis();
                } else {
                    back(k + 1);
                }
            }
        }
    }

    // d) ITERATÍV backtracking (ugyanaz, rekurzió nélkül)
    static void backIterativ() {
        int k = 1;
        v[k] = 0;
        while (k >= 1) {
            v[k]++;                           // következő szín
            if (v[k] > c) {                   // elfogytak a színek -> vissza
                k--;
                continue;
            }
            ciklusok++;
            if (ok(k)) {
                if (k == t) {
                    afis();
                } else {
                    k++;
                    v[k] = 0;                 // a következő ország elölről kezdi
                }
            }
        }
    }

    static void nullaz() {
        megoldasok = 0;
        ciklusok = 0;
        minAr = Integer.MAX_VALUE;
        maxAr = -1;
        minLista.clear();
        maxLista.clear();
    }

    static void kiirSzinezesek(String cim, int ar, List<int[]> lista) {
        System.out.println(cim + " színezések (ar=" + ar + "), " + lista.size() + " db:");
        for (int j = 0; j < lista.size(); j++) {
            int[] sz = lista.get(j);
            StringBuilder sb = new StringBuilder("  " + (j + 1) + ". ");
            for (int i = 1; i <= t; i++) sb.append(i).append(':').append(szinek[sz[i]]).append(' ');
            System.out.println(sb);
        }
    }

    static void eredmeny(String nev, double ms) {
        System.out.println("--- " + nev + " ---");
        System.out.println("Érvényes színezések: " + megoldasok);
        if (megoldasok == 0) { System.out.println("Nincs megoldás ennyi színnel!\n"); return; }
        kiirSzinezesek("Legolcsóbb", minAr, minLista);
        kiirSzinezesek("Legdrágább", maxAr, maxLista);
        System.out.println("Ciklusok száma: " + ciklusok);
        System.out.printf("Futási idő: %.4f ms%n%n", ms);
    }

    public static void main(String[] args) {
        // a) 4 ország, 5 szín - a tanári példa térképe
        matrice[1][2] = matrice[2][1] = 1;
        matrice[1][3] = matrice[3][1] = 1;
        matrice[1][4] = matrice[4][1] = 1;
        matrice[3][4] = matrice[4][3] = 1;

        StringBuilder sb = new StringBuilder("Országok: " + t + ", színek: " + c + " (");
        for (int i = 1; i <= c; i++) sb.append(szinek[i]).append('=').append(arak[i]).append(i < c ? ", " : ")");
        System.out.println(sb + "\n");

        // 1) Az összes érvényes színezés kiírása (ezt NEM mérjük, mert a kiírás lassú)
        System.out.println("Összes érvényes színezés:");
        nullaz();
        back(1);
        System.out.println();

        // 2) Időmérés kiírás nélkül, hogy a rekurzív és az iteratív idő összehasonlítható legyen
        kiirMind = false;

        // Rekurzív
        nullaz();
        long s1 = System.nanoTime();
        back(1);
        eredmeny("REKURZÍV", (System.nanoTime() - s1) / 1_000_000.0);

        // Iteratív
        nullaz();
        long s2 = System.nanoTime();
        backIterativ();
        eredmeny("ITERATÍV", (System.nanoTime() - s2) / 1_000_000.0);
    }
}
