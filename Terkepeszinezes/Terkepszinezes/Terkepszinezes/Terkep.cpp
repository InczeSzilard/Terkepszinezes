// Terkepszinezes - a tanari peldakod szerkezete alapjan
// (szomszedsagi matrix, 1-tol indexeles, back(k) / ok(k) / afis()),
// kiegeszitve:
//  - szintomb SZAVAKKAL (szinek[]) es artomb (arak[])
//  - b) legolcsobb es legdragabb szinezes
//  - c) altalanos: t orszag, c szin (maxim-ig)
//  - d) rekurziv (back) ES iterativ (backIterativ) megoldas
//  - ciklusszamlalo es futasi ido meres a tablazathoz
#include <iostream>
#include <string>
#include <chrono>
#include <vector>
using namespace std;

const int maxim = 10;

int t = 4;             // orszagok (csucsok) szama
int c = 5;             // szinek szama
int v[maxim];          // v[i] = az i. orszag szinenek sorszama (1..c)
int matrice[maxim][maxim] = { 0 };  // szomszedsagi matrix

// Szinek szavakkal es araik (0. elem nem hasznalt, mert 1-tol indexelunk)
string szinek[] = { "", "Feher", "Fekete", "Piros", "Zold", "Kek", "Sarga", "Lila", "Narancs", "Barna" };
int arak[] = { 0,   10,      20,       30,      40,     50,    60,      70,     80,        90 };

// Eredmenyek
long long megoldasok = 0;
long long ciklusok = 0;
int minAr, maxAr;
// az OSSZES legolcsobb es legdragabb szinezes (holtverseny eseten tobb is lehet)
vector<vector<int>> minLista, maxLista;
bool kiirMind = true;  // false -> csak a min/max-ot irja ki (nagy bemenetnel)

void afis() {
    int ar = 0;
    for (int i = 1; i <= t; i++) ar += arak[v[i]];
    if (kiirMind) {
        for (int i = 1; i <= t; i++) cout << i << ":" << szinek[v[i]] << " ";
        cout << " ar=" << ar << "\n";
    }
    megoldasok++;
    vector<int> aktualis(v, v + t + 1);
    // olcsobbat talaltunk -> uj lista; ugyanolyan olcsot -> hozzaadjuk
    if (ar < minAr) { minAr = ar; minLista.clear(); minLista.push_back(aktualis); }
    else if (ar == minAr) { minLista.push_back(aktualis); }
    // dragabbat talaltunk -> uj lista; ugyanolyan dragat -> hozzaadjuk
    if (ar > maxAr) { maxAr = ar; maxLista.clear(); maxLista.push_back(aktualis); }
    else if (ar == maxAr) { maxLista.push_back(aktualis); }
}

bool ok(int k) {
    for (int i = 1; i < k; i++) {
        ciklusok++;
        if (matrice[i][k] && v[i] == v[k]) {
            return false;
        }
    }
    return true;
}

// d) REKURZIV backtracking
void back(int k) {
    for (int i = 1; i <= c; i++) {
        ciklusok++;
        v[k] = i;
        if (ok(k)) {
            if (k == t) {
                afis();
            }
            else {
                back(k + 1);
            }
        }
    }
}

// d) ITERATIV backtracking (ugyanaz, rekurzio nelkul)
void backIterativ() {
    int k = 1;
    v[k] = 0;
    while (k >= 1) {
        v[k]++;                       // kovetkezo szin
        if (v[k] > c) {               // elfogytak a szinek -> vissza
            k--;
            continue;
        }
        ciklusok++;
        if (ok(k)) {
            if (k == t) {
                afis();
            }
            else {
                k++;
                v[k] = 0;             // a kovetkezo orszag elolrol kezdi
            }
        }
    }
}

void nullaz() {
    megoldasok = 0;
    ciklusok = 0;
    minAr = 1000000000;
    maxAr = -1;
    minLista.clear();
    maxLista.clear();
}

void kiirSzinezesek(const string& cim, int ar, const vector<vector<int>>& lista) {
    cout << cim << " szinezesek (ar=" << ar << "), " << lista.size() << " db:\n";
    for (size_t j = 0; j < lista.size(); j++) {
        cout << "  " << j + 1 << ". ";
        for (int i = 1; i <= t; i++) cout << i << ":" << szinek[lista[j][i]] << " ";
        cout << "\n";
    }
}

void eredmeny(const string& nev, double ms) {
    cout << "--- " << nev << " ---\n";
    cout << "Ervenyes szinezesek: " << megoldasok << "\n";
    if (megoldasok == 0) { cout << "Nincs megoldas ennyi szinnel!\n\n"; return; }
    kiirSzinezesek("Legolcsobb", minAr, minLista);
    kiirSzinezesek("Legdragabb", maxAr, maxLista);
    cout << "Ciklusok szama: " << ciklusok << "\n";
    cout << "Futasi ido: " << ms << " ms\n\n";
}

int main() {
    // a) 4 orszag, 5 szin - a tanari pelda terkepe
    matrice[1][2] = matrice[2][1] = 1;
    matrice[1][3] = matrice[3][1] = 1;
    matrice[1][4] = matrice[4][1] = 1;
    matrice[3][4] = matrice[4][3] = 1;

    cout << "Orszagok: " << t << ", szinek: " << c << " (";
    for (int i = 1; i <= c; i++) cout << szinek[i] << "=" << arak[i] << (i < c ? ", " : ")\n\n");

    // 1) Az osszes ervenyes szinezes kiirasa (ezt NEM merjuk, mert a kiiras lassu)
    cout << "Osszes ervenyes szinezes:\n";
    nullaz();
    back(1);
    cout << "\n";

    // 2) Idomeres kiiras nelkul, hogy a rekurziv es az iterativ ido osszehasonlithato legyen
    kiirMind = false;

    // Rekurziv
    nullaz();
    auto s1 = chrono::high_resolution_clock::now();
    back(1);
    auto e1 = chrono::high_resolution_clock::now();
    eredmeny("REKURZIV", chrono::duration<double, milli>(e1 - s1).count());

    // Iterativ
    nullaz();
    auto s2 = chrono::high_resolution_clock::now();
    backIterativ();
    auto e2 = chrono::high_resolution_clock::now();
    eredmeny("ITERATIV", chrono::duration<double, milli>(e2 - s2).count());

    return 0;
}