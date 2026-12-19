/* CYC-0096 · expérience, volet 3 : contrôle exhaustif du lemme de contraction.
 *
 * Usage : ./contraction q d      (q premier, d = 4 ou 5 ; q^(2^d) doit tenir sur 64 bits)
 *
 * Énumère tous les tenseurs T de (F_q^2)^{⊗d} dont l'aplatissement ({0,1} | reste) est de rang <= 2
 * (génération directe : lignes r0, r1, r2 quelconques de rang <= 2, puis r3 dans leur span, chaque
 * tenseur une seule fois), puis garde ceux dont TOUS les aplatissements sont de rang <= 2. Pour chacun :
 *  (i)  rang <= 2 sur la clôture : appartenance à R = {x + y : x, y de rang <= 1 sur F_q}
 *       ∪ {z + Frob z : z de rang 1 sur F_{q^2}} (argument de Galois, voir rang.py) ;
 *  (ii) contraction vers W : trois modes gardés, une forme à coefficients dans F_q (non nulle, à
 *       scalaire près) sur chacun des autres modes, et le 2x2x2 obtenu est dans l'orbite de
 *       W = e1e1e2 + e1e2e1 + e2e1e1 sous GL_2(F_q)^3, calculée explicitement.
 * Le lemme prédit : exactement une des deux issues pour chaque tenseur.
 * Contrôles préalables sur 2x2x2 : l'orbite de W est exactement le complémentaire de R_3 (rang 3 sur la
 * clôture), et coïncide avec « concis et discriminant nul ».
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int q, d, E;            /* E = 2^d entrées */
static uint64_t qp[64];        /* puissances de q */

/* ---------------- ensemble de codes (table de hachage) */
typedef struct { uint64_t *k; unsigned char *u; size_t n, cap; } hset;
static void hs_init(hset *h, size_t cap) {
    size_t c = 1; while (c < cap * 2) c <<= 1;
    h->k = malloc(sizeof(uint64_t) * c); h->u = calloc(c, 1); h->n = 0; h->cap = c;
}
static size_t hs_h(uint64_t x, size_t cap) { x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; return x & (cap - 1); }
static void hs_add(hset *h, uint64_t x) {
    size_t i = hs_h(x, h->cap);
    while (h->u[i]) { if (h->k[i] == x) return; i = (i + 1) & (h->cap - 1); }
    h->u[i] = 1; h->k[i] = x; h->n++;
    if (h->n * 2 > h->cap) {
        hset g; hs_init(&g, h->cap);
        for (size_t j = 0; j < h->cap; j++) if (h->u[j]) hs_add(&g, h->k[j]);
        free(h->k); free(h->u); *h = g;
    }
}
static int hs_has(hset *h, uint64_t x) {
    size_t i = hs_h(x, h->cap);
    while (h->u[i]) { if (h->k[i] == x) return 1; i = (i + 1) & (h->cap - 1); }
    return 0;
}

static uint64_t code(const int *T, int ne) { uint64_t c = 0; for (int e = 0; e < ne; e++) c += (uint64_t)T[e] * qp[e]; return c; }

/* ---------------- F_{q^2} : (a, b) = a + b s ; s^2 = nu (q impair) ou s^2 = s + 1 (q = 2) */
static int nu;
static void mul2(int a, int b, int c, int dd, int *x, int *y) {
    if (q == 2) { *x = (a * c + b * dd) % 2; *y = (a * dd + b * c + b * dd) % 2; }
    else { *x = (a * c + b * dd * nu) % q; *y = (a * dd + b * c) % q; }
}
static int trace2(int a, int b) { return q == 2 ? b % 2 : (2 * a) % q; }

/* ---------------- R pour l'ordre k (tenseurs 2^k) */
static void construire_R(int k, hset *R) {
    int ne = 1 << k;
    /* rang <= 1 sur F_q : tous les produits de vecteurs (avec répétitions), plus 0 */
    int nv = q * q;
    int nr1 = 1; for (int t = 0; t < k; t++) nr1 *= nv;
    uint64_t *r1 = malloc(sizeof(uint64_t) * (nr1 + 1));
    int T[64];
    hset S1; hs_init(&S1, nr1 + 1);
    for (int idx = 0; idx < nr1; idx++) {
        int v[8][2], x = idx;
        for (int t = 0; t < k; t++) { int w = x % nv; x /= nv; v[t][0] = w % q; v[t][1] = w / q; }
        for (int e = 0; e < ne; e++) { int p = 1; for (int t = 0; t < k; t++) p = p * v[t][(e >> t) & 1] % q; T[e] = p; }
        hs_add(&S1, code(T, ne));
    }
    int m = 0;
    for (size_t j = 0; j < S1.cap; j++) if (S1.u[j]) r1[m++] = S1.k[j];
    /* sommes x + y */
    int A[64], B[64];
    for (int i = 0; i < m; i++) {
        uint64_t c = r1[i];
        for (int e = 0; e < ne; e++) { A[e] = c % q; c /= q; }
        for (int j = i; j < m; j++) {
            uint64_t c2 = r1[j];
            for (int e = 0; e < ne; e++) { B[e] = (A[e] + c2 % q) % q; c2 /= q; }
            hs_add(R, code(B, ne));
        }
    }
    /* z + Frob z : z = u_1 ⊗ ... ⊗ u_k sur F_{q^2} (vecteurs quelconques non nuls ; doublons absorbés) */
    int nz = q * q * q * q; /* vecteurs de F_{q^2}^2 */
    /* facteurs 1..k-1 normalisés : première coordonnée non nulle = 1 */
    int normal[64][4], nn = 0;
    for (int w = 0; w < nz; w++) {
        int a0 = w % q, b0 = (w / q) % q, a1 = (w / (q * q)) % q, b1 = w / (q * q * q);
        if (a0 == 1 && b0 == 0) { normal[nn][0] = a0; normal[nn][1] = b0; normal[nn][2] = a1; normal[nn][3] = b1; nn++; }
        else if (a0 == 0 && b0 == 0 && a1 == 1 && b1 == 0) { normal[nn][0] = 0; normal[nn][1] = 0; normal[nn][2] = 1; normal[nn][3] = 0; nn++; }
    }
    long long tot = 1; for (int t = 0; t < k - 1; t++) tot *= nn;
    for (long long idx = 0; idx < tot; idx++) {
        int sel[8]; long long x = idx;
        for (int t = 0; t < k - 1; t++) { sel[t] = x % nn; x /= nn; }
        for (int w = 1; w < nz; w++) {
            int last[4] = { w % q, (w / q) % q, (w / (q * q)) % q, w / (q * q * q) };
            for (int e = 0; e < ne; e++) {
                int a = 1, b = 0;
                for (int t = 0; t < k - 1; t++) {
                    int bit = (e >> t) & 1;
                    mul2(a, b, normal[sel[t]][2 * bit], normal[sel[t]][2 * bit + 1], &a, &b);
                }
                int bit = (e >> (k - 1)) & 1;
                mul2(a, b, last[2 * bit], last[2 * bit + 1], &a, &b);
                T[e] = trace2(a, b);
            }
            hs_add(R, code(T, ne));
        }
    }
    free(r1); free(S1.k); free(S1.u);
}

/* ---------------- rang d'une petite matrice sur F_q, arrêt à 3 */
static int inv_mod(int a) { int r = 1, b = a % q, e = q - 2; while (e) { if (e & 1) r = r * b % q; b = b * b % q; e >>= 1; } return r; }
static int rang_le2(int M[][32], int nl, int nc) {
    int rg = 0;
    for (int c = 0; c < nc && rg < nl; c++) {
        int p = -1;
        for (int i = rg; i < nl; i++) if (M[i][c]) { p = i; break; }
        if (p < 0) continue;
        if (p != rg) for (int j = 0; j < nc; j++) { int t = M[p][j]; M[p][j] = M[rg][j]; M[rg][j] = t; }
        int iv = inv_mod(M[rg][c]);
        for (int j = 0; j < nc; j++) M[rg][j] = M[rg][j] * iv % q;
        for (int i = rg + 1; i < nl; i++) if (M[i][c]) {
            int f = M[i][c];
            for (int j = 0; j < nc; j++) M[i][j] = ((M[i][j] - f * M[rg][j]) % q + q) % q;
        }
        rg++;
        if (rg >= 3) return 0;
    }
    return 1;
}

static int nbip; static int bip[64];   /* bipartitions S (masque contenant le mode 0), S propre */
static int bip_row[64][64], bip_col[64][64], bip_nl[64], bip_nc[64];

static int tous_aplatissements_le2(const int *T) {
    static int M[32][32];
    for (int b = 0; b < nbip; b++) {
        int nl = bip_nl[b], nc = bip_nc[b];
        if (nl <= 2 || nc <= 2) continue;
        for (int i = 0; i < nl; i++) for (int j = 0; j < nc; j++) M[i][j] = 0;
        for (int e = 0; e < E; e++) M[bip_row[b][e]][bip_col[b][e]] = T[e];
        if (!rang_le2(M, nl, nc)) return 0;
    }
    return 1;
}

/* ---------------- orbite de W sous GL_2(F_q)^3 */
static unsigned char *orbW;    /* indexé par code 2x2x2 (q^8) */
static void calc_orbite(void) {
    int n8 = (int)qp[8];
    orbW = calloc(n8, 1);
    int gl[2000][4], ng = 0;
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) for (int c = 0; c < q; c++) for (int dd = 0; dd < q; dd++)
        if (((a * dd - b * c) % q + q) % q) { gl[ng][0] = a; gl[ng][1] = b; gl[ng][2] = c; gl[ng][3] = dd; ng++; }
    int W[8] = {0}; W[4] = 1; W[2] = 1; W[1] = 1;  /* bit t = indice du mode t ; (0,0,1)->e=4, (0,1,0)->2, (1,0,0)->1 */
    for (int i = 0; i < ng; i++) for (int j = 0; j < ng; j++) for (int k = 0; k < ng; k++) {
        int T[8];
        for (int e = 0; e < 8; e++) {
            int s = 0;
            for (int f = 0; f < 8; f++) if (W[f]) {
                int b0 = e & 1, b1 = (e >> 1) & 1, b2 = (e >> 2) & 1;
                int c0 = f & 1, c1 = (f >> 1) & 1, c2 = (f >> 2) & 1;
                s += W[f] * gl[i][2 * b0 + c0] * gl[j][2 * b1 + c1] * gl[k][2 * b2 + c2];
            }
            T[e] = s % q;
        }
        orbW[code(T, 8)] = 1;
    }
}

static int disc_nul_concis(const int *T) {
    /* T[e], e = a + 2b + 4c ; tranches selon le mode 2 */
    static int M[32][32];
    /* concision : les trois aplatissements par mode sont de rang 2 */
    for (int t = 0; t < 3; t++) {
        int r[2][4];
        for (int x = 0; x < 2; x++) { int k = 0; for (int e = 0; e < 8; e++) if (((e >> t) & 1) == x) r[x][k++] = T[e]; }
        /* rang 2 ssi les deux lignes sont indépendantes */
        int dep = 0;
        int z0 = 1, z1 = 1; for (int k = 0; k < 4; k++) { if (r[0][k]) z0 = 0; if (r[1][k]) z1 = 0; }
        if (z0 || z1) dep = 1;
        else {
            for (int l = 1; l < q && !dep; l++) { int ok = 1; for (int k = 0; k < 4; k++) if ((l * r[0][k] - r[1][k]) % q) ok = 0; if (ok) dep = 1; }
        }
        if (dep) return 0;
    }
    (void)M;
    int a00 = T[0], a10 = T[1], a01 = T[2], a11 = T[3];
    int b00 = T[4], b10 = T[5], b01 = T[6], b11 = T[7];
    int A = a00 * a11 - a01 * a10, C = b00 * b11 - b01 * b10;
    int B = a00 * b11 + a11 * b00 - a01 * b10 - a10 * b01;
    return (((B * B - 4 * A * C) % q) + q) % q == 0;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: contraction q d\n"); return 2; }
    q = atoi(argv[1]); d = atoi(argv[2]); E = 1 << d;
    qp[0] = 1; for (int i = 1; i < 64; i++) qp[i] = qp[i - 1] * (uint64_t)q;
    if (q != 2) { nu = 0; for (int x = 1; x < q && !nu; x++) { int sq = 0; for (int y = 0; y < q; y++) if (y * y % q == x) sq = 1; if (!sq) nu = x; } }

    /* contrôles 2x2x2 */
    calc_orbite();
    hset R3; hs_init(&R3, 1 << 12); construire_R(3, &R3);
    long long n8 = (long long)qp[8], norb = 0, ncompl = 0, desac_orb = 0, desac_disc = 0;
    for (long long c = 0; c < n8; c++) {
        int T[8]; long long x = c; for (int e = 0; e < 8; e++) { T[e] = x % q; x /= q; }
        int hors = !hs_has(&R3, (uint64_t)c);
        norb += orbW[c]; ncompl += hors;
        if (hors != orbW[c]) desac_orb++;
        if (hors != disc_nul_concis(T)) desac_disc++;
    }
    printf("2x2x2 sur F%d : |R| = %zu, rang 3 sur la cloture = %lld, orbite de W = %lld, desaccords orbite/R = %lld, desaccords discriminant/R = %lld\n",
           q, R3.n, ncompl, norb, desac_orb, desac_disc);

    /* bipartitions de l'ordre d */
    nbip = 0;
    for (int S = 1; S < E - 1; S++) if (S & 1) {
        int b = nbip++;
        bip[b] = S;
        int nl = 0, nc = 0;
        for (int t = 0; t < d; t++) if ((S >> t) & 1) nl++; else nc++;
        bip_nl[b] = 1 << nl; bip_nc[b] = 1 << nc;
        for (int e = 0; e < E; e++) {
            int r = 0, c = 0, kr = 0, kc = 0;
            for (int t = 0; t < d; t++) { int bit = (e >> t) & 1; if ((S >> t) & 1) r |= bit << kr++; else c |= bit << kc++; }
            bip_row[b][e] = r; bip_col[b][e] = c;
        }
    }
    hset R; hs_init(&R, 1 << 16); construire_R(d, &R);

    /* formes linéaires à scalaire près : (1, x) pour x ∈ F_q, et (0, 1) */
    int nf = q + 1, forme[16][2];
    for (int x = 0; x < q; x++) { forme[x][0] = 1; forme[x][1] = x; }
    forme[q][0] = 0; forme[q][1] = 1;

    /* triplets de modes gardés */
    int trip[16][3], ntrip = 0;
    for (int a = 0; a < d; a++) for (int b = a + 1; b < d; b++) for (int c = b + 1; c < d; c++) { trip[ntrip][0] = a; trip[ntrip][1] = b; trip[ntrip][2] = c; ntrip++; }

    /* énumération : aplatissement ({0,1} | reste), lignes indexées par (a0, a1), m = 2^(d-2) colonnes */
    int m = 1 << (d - 2);
    long long nvec = 1; for (int i = 0; i < m; i++) nvec *= q;
    long long cand = 0, aplat = 0, rle2 = 0, contr = 0, deux = 0, aucun = 0;
    int r[4][16];
    int T[64];
    for (long long i0 = 0; i0 < nvec; i0++) {
        { long long x = i0; for (int j = 0; j < m; j++) { r[0][j] = x % q; x /= q; } }
        for (long long i1 = 0; i1 < nvec; i1++) {
            { long long x = i1; for (int j = 0; j < m; j++) { r[1][j] = x % q; x /= q; } }
            for (long long i2 = 0; i2 < nvec; i2++) {
                { long long x = i2; for (int j = 0; j < m; j++) { r[2][j] = x % q; x /= q; } }
                /* base échelonnée du span de r0, r1, r2 */
                int Bm[3][16], nb = 0;
                for (int s = 0; s < 3; s++) {
                    int v[16]; for (int j = 0; j < m; j++) v[j] = r[s][j];
                    for (int b = 0; b < nb; b++) {
                        int pc = 0; while (!Bm[b][pc]) pc++;
                        if (v[pc]) { int f = v[pc]; for (int j = 0; j < m; j++) v[j] = ((v[j] - f * Bm[b][j]) % q + q) % q; }
                    }
                    int pc = -1; for (int j = 0; j < m; j++) if (v[j]) { pc = j; break; }
                    if (pc >= 0) { int iv = inv_mod(v[pc]); for (int j = 0; j < m; j++) v[j] = v[j] * iv % q;
                        for (int b = 0; b < nb; b++) if (Bm[b][pc]) { int f = Bm[b][pc]; for (int j = 0; j < m; j++) Bm[b][j] = ((Bm[b][j] - f * v[j]) % q + q) % q; }
                        for (int j = 0; j < m; j++) Bm[nb][j] = v[j]; nb++; }
                }
                if (nb > 2) continue;
                /* r3 : dans le span si celui-ci est de dimension 2, quelconque sinon */
                long long ncomb = 1;
                if (nb == 2) ncomb = (long long)q * q; else ncomb = nvec;
                for (long long cb = 0; cb < ncomb; cb++) {
                    long long x = cb;
                    for (int j = 0; j < m; j++) r[3][j] = 0;
                    if (nb == 2) { for (int b = 0; b < nb; b++) { int c = x % q; x /= q; for (int j = 0; j < m; j++) r[3][j] = (r[3][j] + c * Bm[b][j]) % q; } }
                    else { for (int j = 0; j < m; j++) { r[3][j] = x % q; x /= q; } }
                    cand++;
                    /* tenseur : e = a0 + 2 a1 + 4 * (colonne) ; chaque tenseur apparaît une seule fois */
                    for (int row = 0; row < 4; row++) for (int j = 0; j < m; j++) T[row + 4 * j] = r[row][j];
                    if (!tous_aplatissements_le2(T)) continue;
                    aplat++;
                    int estR = hs_has(&R, code(T, E));
                    int aW = 0;
                    for (int tr = 0; tr < ntrip && !aW; tr++) {
                        int autres[8], na = 0;
                        for (int t = 0; t < d; t++) if (t != trip[tr][0] && t != trip[tr][1] && t != trip[tr][2]) autres[na++] = t;
                        int nchoix = 1; for (int k = 0; k < na; k++) nchoix *= nf;
                        for (int ch = 0; ch < nchoix && !aW; ch++) {
                            int f[8], y = ch; for (int k = 0; k < na; k++) { f[k] = y % nf; y /= nf; }
                            int C[8] = {0};
                            for (int e = 0; e < E; e++) if (T[e]) {
                                int coef = T[e];
                                for (int k = 0; k < na; k++) coef = coef * forme[f[k]][(e >> autres[k]) & 1] % q;
                                if (!coef) continue;
                                int ee = ((e >> trip[tr][0]) & 1) | (((e >> trip[tr][1]) & 1) << 1) | (((e >> trip[tr][2]) & 1) << 2);
                                C[ee] = (C[ee] + coef) % q;
                            }
                            if (orbW[code(C, 8)]) aW = 1;
                        }
                    }
                    if (estR) rle2++;
                    if (aW) contr++;
                    if (estR && aW) deux++;
                    if (!estR && !aW) aucun++;
                }
            }
        }
    }
    printf("ordre %d sur F%d : aplatissement (01|reste) <= 2 : %lld tenseurs ; tous aplatissements <= 2 : %lld ; rang <= 2 sur la cloture : %lld ; contraction vers W sur F%d : %lld ; les deux : %lld ; aucune : %lld ; |R| = %zu\n",
           d, q, cand, aplat, rle2, q, contr, deux, aucun, R.n);
    return (deux == 0 && aucun == 0 && desac_orb == 0 && desac_disc == 0) ? 0 : 1;
}
