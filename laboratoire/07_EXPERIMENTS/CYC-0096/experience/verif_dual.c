/* CYC-0096 · expérience : contrôle exhaustif d'un témoin dual.
 *
 * Entrée (fichier texte écrit par verif.py) :
 *   N K p            N variables, K = degré maximal des monômes multiplicateurs m, p = 0 (Q) ou premier
 *   nE               nombre d'équations f
 *   pour chaque f : nt, puis nt lignes « coef e_1 ... e_N »
 *   S                taille du support de L
 *   S lignes « valeur e_1 ... e_N »  (sur Q : valeurs entières = L multiplié par un dénominateur commun)
 * Contrôle : L(1) != 0 et, pour TOUT monôme m de degré <= K en les N variables et toute équation f,
 *   L(m f) = 0 (exactement sur Z si p = 0, modulo p sinon). Aucune graduation, aucune symétrie.
 * Sortie : nombre de monômes m, de produits m f contrôlés, verdict ; code de retour 0 si valide.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 u128;
typedef __int128 i128;
/* clé : 4 bits par variable, 64 variables au plus, sur deux mots de 128 bits */
typedef struct { u128 lo, hi; } cle_t;
static inline cle_t cadd(cle_t a, cle_t b) { cle_t c = { a.lo + b.lo, a.hi + b.hi }; return c; }
static inline int ceq(cle_t a, cle_t b) { return a.lo == b.lo && a.hi == b.hi; }

static int N, K, nE;
static long long P;
static int *nt;          /* nombre de termes par équation */
static long long **ecoef;
static cle_t **ekey;
static int maxexp_eq = 0;

static cle_t *hkey;
static long long *hval;
static unsigned char *hused;
static size_t hsize;

static cle_t cle1(int v, int x) {
    cle_t k = { 0, 0 };
    if (v < 32) k.lo = ((u128)x) << (4 * v); else k.hi = ((u128)x) << (4 * (v - 32));
    return k;
}
static cle_t cle(const int *e) {
    cle_t k = { 0, 0 };
    for (int v = 0; v < N; v++) k = cadd(k, cle1(v, e[v]));
    return k;
}
static size_t hh(cle_t k) {
    uint64_t a = (uint64_t)k.lo, b = (uint64_t)(k.lo >> 64), c = (uint64_t)k.hi, d = (uint64_t)(k.hi >> 64);
    uint64_t x = a * 0x9E3779B97F4A7C15ULL ^ (b + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
    x ^= (c * 0xD6E8FEB86659FD93ULL) ^ (d + 0x94D049BB133111EBULL) * 0xBF58476D1CE4E5B9ULL;
    x ^= x >> 29;
    return (size_t)x & (hsize - 1);
}
static void hput(cle_t k, long long v) {
    size_t i = hh(k);
    while (hused[i]) {
        if (ceq(hkey[i], k)) { hval[i] += v; return; }
        i = (i + 1) & (hsize - 1);
    }
    hused[i] = 1; hkey[i] = k; hval[i] = v;
}
static long long hget(cle_t k) {
    size_t i = hh(k);
    while (hused[i]) {
        if (ceq(hkey[i], k)) return hval[i];
        i = (i + 1) & (hsize - 1);
    }
    return 0;
}

static int em[64];
static unsigned long long nmon = 0, nprod = 0, nfail = 0, nhit = 0;

static void controle(cle_t km) {
    nmon++;
    for (int j = 0; j < nE; j++) {
        i128 acc = 0;
        int hit = 0;
        for (int s = 0; s < nt[j]; s++) {
            long long v = hget(cadd(km, ekey[j][s]));
            if (v) {
                hit = 1;
                if (P) acc = (acc + (i128)ecoef[j][s] * v) % P;
                else acc += (i128)ecoef[j][s] * v;
            }
        }
        nprod++;
        if (hit) nhit++;
        if (P) acc %= P;
        if (acc != 0) {
            if (nfail < 5) {
                fprintf(stderr, "ECHEC : equation %d, m =", j);
                for (int v = 0; v < N; v++) fprintf(stderr, " %d", em[v]);
                fprintf(stderr, "\n");
            }
            nfail++;
        }
    }
}

static void enumere(int v, int reste, cle_t km) {
    if (v == N) { controle(km); return; }
    for (int x = 0; x <= reste; x++) {
        em[v] = x;
        enumere(v + 1, reste - x, cadd(km, cle1(v, x)));
    }
    em[v] = 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: verif_dual fichier\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("ouverture"); return 2; }
    if (fscanf(f, "%d %d %lld", &N, &K, &P) != 3) return 2;
    if (N > 64) { fprintf(stderr, "N > 64\n"); return 2; }
    if (fscanf(f, "%d", &nE) != 1) return 2;
    nt = malloc(sizeof(int) * nE);
    ecoef = malloc(sizeof(long long *) * nE);
    ekey = malloc(sizeof(cle_t *) * nE);
    int e[64];
    for (int j = 0; j < nE; j++) {
        if (fscanf(f, "%d", &nt[j]) != 1) return 2;
        ecoef[j] = malloc(sizeof(long long) * nt[j]);
        ekey[j] = malloc(sizeof(cle_t) * nt[j]);
        for (int s = 0; s < nt[j]; s++) {
            long long c;
            if (fscanf(f, "%lld", &c) != 1) return 2;
            for (int v = 0; v < N; v++) {
                if (fscanf(f, "%d", &e[v]) != 1) return 2;
                if (e[v] > maxexp_eq) maxexp_eq = e[v];
            }
            if (P) { c %= P; if (c < 0) c += P; }
            ecoef[j][s] = c;
            ekey[j][s] = cle(e);
        }
    }
    if (K + maxexp_eq > 15) { fprintf(stderr, "exposants trop grands pour le codage\n"); return 2; }
    int S;
    if (fscanf(f, "%d", &S) != 1) return 2;
    hsize = 1;
    while (hsize < (size_t)(4 * S + 16)) hsize <<= 1;
    hkey = malloc(sizeof(cle_t) * hsize);
    hval = malloc(sizeof(long long) * hsize);
    hused = calloc(hsize, 1);
    long long L1 = 0;
    for (int s = 0; s < S; s++) {
        long long v;
        if (fscanf(f, "%lld", &v) != 1) return 2;
        int tot = 0;
        for (int w = 0; w < N; w++) {
            if (fscanf(f, "%d", &e[w]) != 1) return 2;
            if (e[w] > 15) { fprintf(stderr, "exposant > 15 dans le support\n"); return 2; }
            tot += e[w];
        }
        if (P) { v %= P; if (v < 0) v += P; }
        if (tot == 0) L1 += v;
        hput(cle(e), v);
    }
    fclose(f);
    if (P) L1 %= P;
    cle_t zero = { 0, 0 };
    enumere(0, K, zero);
    printf("N=%d K=%d p=%lld equations=%d support=%d L(1)=%lld monomes=%llu produits=%llu touches=%llu echecs=%llu : %s\n",
           N, K, P, nE, S, L1, nmon, nprod, nhit, nfail,
           (nfail == 0 && L1 != 0) ? "TEMOIN VALIDE" : "TEMOIN INVALIDE");
    return (nfail == 0 && L1 != 0) ? 0 : 1;
}
