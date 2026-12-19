/* CYC-0098 · B · contrôle exhaustif d'un témoin dual pour XY = I_{n+1}.
 *
 * Entrée (texte) : "n p Dm nb" puis nb lignes "valeur deg v1 ... vdeg" (indices de variables :
 * x_{i,k} = i*n + k, y_{k,j} = (n+1)*n + k*(n+1) + j). p = 0 : valeurs entières, contrôle exact
 * sur Z (témoin rationnel multiplié par un dénominateur commun) ; p > 0 : contrôle modulo p.
 * Dm = degré maximal des multiplicateurs contrôlés (D - 2 pour un témoin « pas de certificat de degré D »).
 *
 * Mode "brut" : énumère TOUS les monômes m de degré <= Dm en TOUTES les 2n(n+1) variables, sans
 * graduation ni symétrie, et TOUTES les équations f_{i,j} ; contrôle L(m f_{i,j}) = 0.
 * Mode "support" : ne contrôle que les couples (m, f_{i,j}) dont un terme tombe dans le support de L
 * (les autres valent 0 trivialement) ; logiquement équivalent au mode brut, beaucoup plus rapide.
 * Contrôle aussi L(1) != 0 et que le support est de degré <= Dm + 2.
 * Usage : ./dual fichier.txt brut|support
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 u128;
typedef __int128 i128;

static int n, N, V, P, Dm;
static long long nb;

/* table de hachage : clé u128 (indices+1 triés, 8 bits chacun, degré <= 15) */
static u128 *hk; static long long *hv; static unsigned char *hu; static uint64_t hmask;

static uint64_t hh(u128 k) {
    uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64);
    uint64_t h = a * 0x9E3779B97F4A7C15ULL ^ (b + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
    h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32;
    return h;
}
static void hput(u128 k, long long v) {
    uint64_t h = hh(k) & hmask;
    while (hu[h]) { if (hk[h] == k) { fprintf(stderr, "monôme en double\n"); exit(2);} h = (h + 1) & hmask; }
    hu[h] = 1; hk[h] = k; hv[h] = v;
}
static long long hget(u128 k) {
    uint64_t h = hh(k) & hmask;
    while (hu[h]) { if (hk[h] == k) return hv[h]; h = (h + 1) & hmask; }
    return 0;
}
static u128 cle(const int *m, int d) { /* m trié croissant */
    u128 k = 0;
    for (int t = 0; t < d; t++) k = (k << 8) | (u128)(m[t] + 1);
    return k;
}
static int xv(int i, int k) { return i * n + k; }
static int yv(int k, int j) { return N * n + k * N + j; }

static long long nprod = 0, nfail = 0;

/* contrôle de tous les f_{i,j} pour le monôme m (trié, degré d) */
static void controle(const int *m, int d) {
    int buf[32];
    long long Lm = hget(cle(m, d));
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) {
        i128 s = 0;
        for (int k = 0; k < n; k++) {
            int a = xv(i, k), b = yv(k, j);
            /* insertion triée de a et b (a < b toujours) */
            int t = 0, u = 0; int ia = 0, ib = 0;
            while (t < d || !ia || !ib) {
                int c;
                if (!ia && (t >= d || a <= m[t])) { c = a; ia = 1; }
                else if (ia && !ib && (t >= d || b <= m[t])) { c = b; ib = 1; }
                else c = m[t++];
                buf[u++] = c;
            }
            s += (i128)hget(cle(buf, d + 2));
        }
        if (i == j) s -= Lm;
        nprod++;
        if (P) { long long r = (long long)(s % P); if (r < 0) r += P; if (r) { nfail++; if (nfail < 5) fprintf(stderr, "échec deg %d i=%d j=%d\n", d, i, j);} }
        else if (s != 0) { nfail++; if (nfail < 5) fprintf(stderr, "échec deg %d i=%d j=%d\n", d, i, j); }
    }
}

static int mono[32];
static void enumere(int d, int dmax, int start) {
    controle(mono, d);
    if (d == dmax) return;
    for (int v = start; v < V; v++) { mono[d] = v; enumere(d + 1, dmax, v); }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    FILE *fh = fopen(argv[1], "r");
    char ligne[256]; int Nlu = 0;
    if (!fgets(ligne, sizeof ligne, fh)) return 1;
    int lus = sscanf(ligne, "%d %d %d %lld %d", &n, &P, &Dm, &nb, &Nlu);
    if (lus < 4) return 1;
    N = (lus == 5 && Nlu > 0) ? Nlu : n + 1; V = 2 * n * N; /* N facultatif (L7 : N = 2n) */
    if (V > 254 || Dm + 2 > 15) { fprintf(stderr, "taille hors limites\n"); return 1; }
    uint64_t cap = 1; while (cap < (uint64_t)(4 * nb + 16)) cap <<= 1;
    hmask = cap - 1;
    hk = calloc(cap, sizeof(u128)); hv = calloc(cap, sizeof(long long)); hu = calloc(cap, 1);
    int **supp = malloc(sizeof(int*) * (nb + 1)); int *sdeg = malloc(sizeof(int) * (nb + 1));
    long long L1 = 0;
    for (long long t = 0; t < nb; t++) {
        long long val; int d;
        if (fscanf(fh, "%lld %d", &val, &d) != 2) return 1;
        int m[32];
        for (int q = 0; q < d; q++) if (fscanf(fh, "%d", &m[q]) != 1) return 1;
        for (int a = 1; a < d; a++) { int x = m[a], b = a - 1; while (b >= 0 && m[b] > x) { m[b+1] = m[b]; b--; } m[b+1] = x; }
        if (d > Dm + 2) { fprintf(stderr, "support de degré %d > %d\n", d, Dm + 2); return 1; }
        if (P) { val %= P; if (val < 0) val += P; }
        if (val == 0) continue;
        hput(cle(m, d), val);
        supp[t] = malloc(sizeof(int) * (d + 1)); memcpy(supp[t], m, sizeof(int) * d); sdeg[t] = d;
        if (d == 0) L1 = val;
    }
    fclose(fh);
    if (L1 == 0) { printf("ÉCHEC : L(1) = 0\n"); return 1; }
    if (!strcmp(argv[2], "brut")) {
        enumere(0, Dm, 0);
    } else {
        /* couples (m, f_ij) touchant le support : m dans le support (i = j), ou m = u / (x_ik y_kj) */
        /* on rassemble les m candidats sans doublon via une seconde table */
        long long cap2 = 1; while (cap2 < 64 * nb + 16) cap2 <<= 1;
        u128 *ck = calloc(cap2, sizeof(u128)); unsigned char *cu = calloc(cap2, 1);
        for (long long t = 0; t < nb; t++) {
            if (!supp[t]) continue;
            int d = sdeg[t]; int *u = supp[t];
            /* candidats : u lui-même, et u privé d'une paire (x_{i,k}, y_{k,j}) */
            for (int a = -1; a < d; a++) for (int b = (a < 0 ? -1 : a + 1); b < d; b++) {
                int m[32], dd = 0;
                if (a >= 0) {
                    int va = u[a], vb = u[b];
                    if (va >= N * n || vb < N * n) continue;
                    int k1 = va % n, k2 = (vb - N * n) / N;
                    if (k1 != k2) continue;
                    if (a > 0 && u[a-1] == va) continue; /* une seule fois par valeur */
                    if (b > a + 1 && u[b-1] == vb) continue;
                    for (int q = 0; q < d; q++) if (q != a && q != b) m[dd++] = u[q];
                } else {
                    if (b != -1) continue; /* u lui-même, une fois */
                    for (int q = 0; q < d; q++) m[dd++] = u[q];
                }
                if (dd > Dm) continue;
                u128 k = cle(m, dd);
                uint64_t h = hh(k) & (cap2 - 1); int vu = 0;
                while (cu[h]) { if (ck[h] == k) { vu = 1; break; } h = (h + 1) & (cap2 - 1); }
                if (vu) continue;
                cu[h] = 1; ck[h] = k;
                controle(m, dd);
            }
        }
    }
    printf("N=%d n=%d p=%d Dm=%d support=%lld L(1)=%lld produits=%lld echecs=%lld mode=%s\n",
           N, n, P, Dm, nb, L1, nprod, nfail, argv[2]);
    printf(nfail ? "ÉCHEC\n" : "VÉRIFIÉ\n");
    return nfail ? 1 : 0;
}
