/* CYC-0086, test H, expérimentateur 1 — proxys P0, P1, P2 (n = 5 à 10).
 *
 * P0 : circuit aléatoire de taille k sur n entrées ; la porte i lit une paire
 *      non ordonnée de fils distincts parmi les n + i fils antérieurs (entrées
 *      et portes), de type uniforme parmi les dix types non dégénérés
 *      (8 « ET » (y⊕a)(z⊕b)⊕c, 2 « XOR » y⊕z⊕c), la loi des paires étant
 *      l'uniforme conditionnée par « toutes les portes servent » (toute porte
 *      autre que la sortie est lue par une porte postérieure). Le
 *      conditionnement est exact (programmation dynamique arrière sur le
 *      nombre de portes non lues).
 * P1 : P0 réduit à un minimum local :
 *      (i)  fusion : une porte qui calcule une constante, ±un littéral ou
 *           ±la fonction d'un fil antérieur conservé est remplacée par lui
 *           (les négations s'absorbent dans les types des lecteurs) ;
 *      (ii) suppression des portes qui n'atteignent pas la sortie ;
 *      (iii) simplification locale à deux portes : si une porte h lit une
 *           porte u de sortance 1 et que h se calcule par une seule porte sur
 *           deux fils parmi {entrées de h, entrées des portes de sortance 1
 *           lues par h}, h est recâblée et les portes devenues inutiles sont
 *           supprimées ; on itère jusqu'à stabilité.
 *      Taille réduite k′.
 * P2 : P1 repondéré par 1/r̂, où r̂ = ∏_blocs (2d − 3)!! est le nombre de
 *      réassociations des blocs associatifs maximaux (chaînes de sortance 1
 *      de portes « ET » composables ou de portes XOR), d = nombre de
 *      feuilles du bloc (estimateur de multiplicité « M1 »).
 *
 * Observables, moyennés sur les 2ⁿ centres e (les trois lois sont invariantes
 * par translation des entrées) : y01 = P_e(D_e ≥ 0,1), y025, yz =
 * P_e(2√t·D_e ≥ 3), Dm = E_e[D_e], avec D_e = |dens_{S₃(e)}(F) − ½|.
 *
 * Usage : proxy n kmin kmax pas S graine fichier_cellules [fichier_echantillons]
 *   cellules : une ligne par (k, k′) avec les sommes nécessaires aux
 *   estimateurs pondérés et à leurs intervalles de confiance.
 *   échantillons (n ≤ 6) : un enregistrement binaire par tirage.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <pthread.h>

typedef uint64_t u64;
#define MAXW 16
#define MAXK 1200
static int n, N, NW, t3; static u64 LASTMASK;
static u64 X[10][MAXW];
static u64 *CM; /* masques S3(e), 2^n × NW */
static int NTHR = 12;

static inline u64 splitmix(u64 *s) { u64 z = (*s += 0x9E3779B97F4A7C15ULL); z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }
typedef struct { u64 s[4]; } Rng;
static inline u64 rotl(u64 x, int k) { return (x << k) | (x >> (64 - k)); }
static inline u64 rnext(Rng *r) { u64 *s = r->s; u64 res = rotl(s[1] * 5, 7) * 9; u64 t = s[1] << 17; s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45); return res; }
static inline double runif(Rng *r) { return (rnext(r) >> 11) * (1.0 / 9007199254740992.0); }
static inline int rint_(Rng *r, int m) { return (int)(((unsigned __int128)rnext(r) * (unsigned)m) >> 64); }
static void rseed(Rng *r, u64 seed) { u64 s = seed; for (int i = 0; i < 4; i++) r->s[i] = splitmix(&s); }

/* ---------- tables de vérité ---------- */
static inline void gate_eval(int ty, const u64 *y, const u64 *z, u64 *g) {
    /* ty 0..7 : ET, a = ty>>2&1, b = ty>>1&1, c = ty&1 ; 8,9 : XOR, c = ty&1 */
    if (ty >= 8) { u64 C = (ty & 1) ? ~0ULL : 0; for (int w = 0; w < NW; w++) g[w] = y[w] ^ z[w] ^ C; }
    else { u64 A = (ty >> 2 & 1) ? ~0ULL : 0, B = (ty >> 1 & 1) ? ~0ULL : 0, C = (ty & 1) ? ~0ULL : 0;
        for (int w = 0; w < NW; w++) g[w] = ((y[w] ^ A) & (z[w] ^ B)) ^ C; }
    g[NW - 1] &= LASTMASK;
}
static inline int is_zero(const u64 *a) { for (int w = 0; w < NW; w++) if (a[w]) return 0; return 1; }
static inline int is_full(const u64 *a) { for (int w = 0; w < NW - 1; w++) if (a[w] != ~0ULL) return 0; return a[NW - 1] == LASTMASK; }
static inline int eq(const u64 *a, const u64 *b) { for (int w = 0; w < NW; w++) if (a[w] != b[w]) return 0; return 1; }
static inline int eqneg(const u64 *a, const u64 *b) { for (int w = 0; w < NW - 1; w++) if (a[w] != ~b[w]) return 0; return a[NW - 1] == (~b[NW - 1] & LASTMASK); }
static inline u64 fp_norm(const u64 *a) { /* empreinte de la fonction normalisée (bit 0 nul) */
    u64 neg = (a[0] & 1) ? ~0ULL : 0, h = 0x1234567ULL;
    for (int w = 0; w < NW; w++) { u64 v = a[w] ^ neg; if (w == NW - 1) v &= LASTMASK; h ^= v + 0x9E3779B97F4A7C15ULL + (h << 6) + (h >> 2); h *= 0xBF58476D1CE4E5B9ULL; }
    return h;
}

/* φ d'une porte g = φ(y, z) lu sur les tables ; renvoie 4 bits φ(yv,zv) en
 * position 2*yv+zv, cases absentes remplies par 0 ; -1 si g n'est pas une
 * fonction de (y, z). */
static int phi_of(const u64 *y, const u64 *z, const u64 *g) {
    int bits = 0;
    for (int c = 0; c < 4; c++) {
        int yv = c >> 1, zv = c & 1; int one = 0, zero = 0;
        for (int w = 0; w < NW; w++) {
            u64 m = (yv ? y[w] : ~y[w]) & (zv ? z[w] : ~z[w]); if (w == NW - 1) m &= LASTMASK;
            if (g[w] & m) one = 1;
            if (~g[w] & m) zero = 1;
        }
        if (one && zero) return -1;
        if (one) bits |= 1 << c;
    }
    return bits;
}
static inline int phi_is_and(int bits) { return __builtin_popcount(bits) & 1; }
/* pour un φ « ET » : renvoie a (côté y), b (côté z), c */
static inline void and_params(int bits, int *a, int *b, int *c) {
    int pc = __builtin_popcount(bits), cc = (pc == 3), sb = cc ? (~bits & 15) : bits; /* la case isolée */
    int pos = __builtin_ctz(sb); int yv = pos >> 1, zv = pos & 1;
    *a = 1 ^ yv; *b = 1 ^ zv; *c = cc;
}

/* ---------- statistiques sur S3(e) ---------- */
typedef struct { double y01, y025, yz, Dm; } Obs;
static Obs observe(const u64 *f) {
    Obs o = {0, 0, 0, 0};
    for (int e = 0; e < N; e++) {
        const u64 *m = CM + (size_t)e * NW; int c = 0;
        for (int w = 0; w < NW; w++) c += __builtin_popcountll(f[w] & m[w]);
        int d = 2 * c - t3; if (d < 0) d = -d;
        o.y01 += (5 * d >= t3); o.y025 += (2 * d >= t3); o.yz += ((double)d * d >= 9.0 * t3); o.Dm += d / (2.0 * t3);
    }
    o.y01 /= N; o.y025 /= N; o.yz /= N; o.Dm /= N;
    return o;
}

/* ---------- échantillonnage conditionné ---------- */
typedef struct { int k; double *P; } Dp; /* P[i*(k+2)+u] */
static Dp make_dp(int k) {
    Dp d; d.k = k; d.P = calloc((size_t)(k + 1) * (k + 2), sizeof(double));
    #define PP(i, u) d.P[(size_t)(i) * (k + 2) + (u)]
    PP(k, 1) = 1.0;
    for (int i = k - 1; i >= 0; i--) {
        double W = n + i, T = W * (W - 1) / 2, mx = 0;
        for (int u = 0; u <= i; u++) {
            double q2 = u * (u - 1) / 2.0 / T, q1 = u * (W - u) / T, q0 = (W - u) * (W - u - 1) / 2.0 / T;
            double v = q0 * PP(i + 1, u + 1) + q1 * PP(i + 1, u) + (u >= 1 ? q2 * PP(i + 1, u - 1) : 0);
            PP(i, u) = v; if (v > mx) mx = v;
        }
        if (mx > 0) for (int u = 0; u <= i; u++) PP(i, u) /= mx;
    }
    return d;
}

typedef struct { int a, b, ty; } Gate;
typedef struct {
    int k; Gate g[MAXK]; u64 T[MAXK + 10][MAXW];
    int rep[MAXK + 10]; int repneg[MAXK + 10];
    int alive[MAXK + 10]; int fan[MAXK + 10]; int in0[MAXK + 10], in1[MAXK + 10];
    int uf[MAXK + 10]; int ufsz[MAXK + 10];
    int htab[4096]; u64 hfp[4096];
} Circ;

static void sample_circuit(Circ *c, const Dp *d, Rng *r) {
    int k = d->k; c->k = k;
    static __thread int U[MAXK + 10], O[MAXK + 10]; int nu = 0, no = 0;
    for (int v = 0; v < n; v++) O[no++] = v;
    #define PD(i, u) d->P[(size_t)(i) * (k + 2) + (u)]
    for (int i = 0; i < k; i++) {
        double W = n + i, T = W * (W - 1) / 2; int u = nu;
        double w2 = (u >= 2) ? u * (u - 1) / 2.0 / T * PD(i + 1, u - 1) : 0;
        double w1 = (u >= 1) ? u * (W - u) / T * PD(i + 1, u) : 0;
        double w0 = (W - u >= 2) ? (W - u) * (W - u - 1) / 2.0 / T * PD(i + 1, u + 1) : 0;
        double x = runif(r) * (w0 + w1 + w2);
        int a, b;
        if (x < w2) { int p = rint_(r, nu), q = rint_(r, nu - 1); if (q >= p) q++; a = U[p]; b = U[q];
            /* retirer p et q de U */ int hi = p > q ? p : q, lo = p > q ? q : p; U[hi] = U[--nu]; U[lo] = U[--nu]; O[no++] = a; O[no++] = b; }
        else if (x < w2 + w1) { int p = rint_(r, nu), q = rint_(r, no); a = U[p]; b = O[q]; U[p] = U[--nu]; O[no++] = a; }
        else { int p = rint_(r, no), q = rint_(r, no - 1); if (q >= p) q++; a = O[p]; b = O[q]; }
        if (a > b) { int t = a; a = b; b = t; }
        c->g[i].a = a; c->g[i].b = b; c->g[i].ty = rint_(r, 10);
        U[nu++] = n + i;
    }
    for (int v = 0; v < n; v++) memcpy(c->T[v], X[v], sizeof(u64) * NW);
    for (int i = 0; i < k; i++) gate_eval(c->g[i].ty, c->T[c->g[i].a], c->T[c->g[i].b], c->T[n + i]);
}

/* fusion : rep[w] = fil conservé (ou -1 constante), repneg */
static int reduce(Circ *c, int *root, int *rootneg, int *nchg) {
    int k = c->k, W = n + k;
    memset(c->htab, -1, sizeof c->htab);
    #define HINS(w) do { u64 f = fp_norm(c->T[w]); int h = (int)(f & 4095); while (c->htab[h] >= 0) h = (h + 1) & 4095; c->htab[h] = (w); c->hfp[h] = f; } while (0)
    for (int v = 0; v < n; v++) { c->rep[v] = v; c->repneg[v] = 0; HINS(v); }
    for (int w = n; w < W; w++) {
        const u64 *T = c->T[w];
        if (is_zero(T)) { c->rep[w] = -1; c->repneg[w] = 0; continue; }
        if (is_full(T)) { c->rep[w] = -1; c->repneg[w] = 1; continue; }
        u64 f = fp_norm(T); int h = (int)(f & 4095), found = -1;
        while (c->htab[h] >= 0) { if (c->hfp[h] == f) { int v = c->htab[h]; if (eq(T, c->T[v]) || eqneg(T, c->T[v])) { found = v; break; } } h = (h + 1) & 4095; }
        if (found >= 0) { c->rep[w] = found; c->repneg[w] = !eq(T, c->T[found]); }
        else { c->rep[w] = w; c->repneg[w] = 0; HINS(w); }
    }
    int out = n + k - 1;
    *root = c->rep[out]; *rootneg = c->repneg[out];
    for (int w = 0; w < W; w++) { c->alive[w] = 0; c->fan[w] = 0; }
    if (*root < n) return *root < 0 ? 0 : (*rootneg ? 1 : 0); /* triviale */
    /* entrées des portes conservées */
    for (int w = n; w < W; w++) if (c->rep[w] == w) {
        int a = c->rep[c->g[w - n].a], b = c->rep[c->g[w - n].b];
        if (a < 0 || b < 0 || a == b) { fprintf(stderr, "erreur de fusion\n"); exit(3); }
        c->in0[w] = a; c->in1[w] = b;
    }
    /* atteignables depuis la racine */
    c->alive[*root] = 1;
    for (int w = *root; w >= n; w--) if (c->alive[w]) { c->alive[c->in0[w]] = 1; c->alive[c->in1[w]] = 1; c->fan[c->in0[w]]++; c->fan[c->in1[w]]++; }
    for (int v = 0; v < n; v++) c->alive[v] = 1;
    /* simplifications à deux portes */
    int changed = 1; *nchg = 0;
    while (changed) {
        changed = 0;
        for (int h = n; h <= *root; h++) if (c->alive[h]) {
            int u = c->in0[h], v = c->in1[h];
            int cand[6], nc = 0; cand[nc++] = u; cand[nc++] = v;
            int fu = (u >= n && c->fan[u] == 1), fv = (v >= n && c->fan[v] == 1);
            if (!fu && !fv) continue;
            if (fu) { int p = c->in0[u], q = c->in1[u]; int dup = 0; for (int j = 0; j < nc; j++) if (cand[j] == p) dup = 1; if (!dup) cand[nc++] = p; dup = 0; for (int j = 0; j < nc; j++) if (cand[j] == q) dup = 1; if (!dup) cand[nc++] = q; }
            if (fv) { int p = c->in0[v], q = c->in1[v]; int dup = 0; for (int j = 0; j < nc; j++) if (cand[j] == p) dup = 1; if (!dup) cand[nc++] = p; dup = 0; for (int j = 0; j < nc; j++) if (cand[j] == q) dup = 1; if (!dup) cand[nc++] = q; }
            int best = 0, bp = -1, bq = -1;
            for (int i = 0; i < nc; i++) for (int j = i + 1; j < nc; j++) {
                int p = cand[i], q = cand[j];
                if ((p == u && q == v) || (p == v && q == u)) continue;
                int ben = (fu && p != u && q != u) + (fv && p != v && q != v);
                if (ben <= best) continue;
                if (phi_of(c->T[p], c->T[q], c->T[h]) < 0) continue;
                best = ben; bp = p; bq = q;
            }
            if (best > 0) {
                c->in0[h] = bp < bq ? bp : bq; c->in1[h] = bp < bq ? bq : bp;
                c->fan[bp]++; c->fan[bq]++; c->fan[u]--; c->fan[v]--;
                /* suppression en cascade */
                int stack[MAXK + 10], sp = 0;
                if (u >= n && c->fan[u] == 0) stack[sp++] = u;
                if (v >= n && c->fan[v] == 0) stack[sp++] = v;
                while (sp) { int d = stack[--sp]; if (!c->alive[d]) continue; c->alive[d] = 0;
                    int a = c->in0[d], b = c->in1[d]; c->fan[a]--; c->fan[b]--;
                    if (a >= n && c->fan[a] == 0) stack[sp++] = a;
                    if (b >= n && c->fan[b] == 0) stack[sp++] = b; }
                changed = 1; (*nchg)++;
            }
        }
    }
    int kp = 0; for (int w = n; w <= *root; w++) if (c->alive[w]) kp++;
    return kp;
}

static int uf_find(Circ *c, int x) { while (c->uf[x] != x) { c->uf[x] = c->uf[c->uf[x]]; x = c->uf[x]; } return x; }
static double log_dfact(int m) { double s = 0; for (int j = m; j > 1; j -= 2) s += log((double)j); return s; }
/* log r̂ du circuit réduit */
static double log_rhat(Circ *c, int root) {
    int phis[MAXK + 10];
    for (int w = n; w <= root; w++) if (c->alive[w]) { c->uf[w] = w; c->ufsz[w] = 1; phis[w] = phi_of(c->T[c->in0[w]], c->T[c->in1[w]], c->T[w]); }
    for (int h = n; h <= root; h++) if (c->alive[h]) {
        int ph = phis[h]; int hand = phi_is_and(ph); int ah, bh, ch; if (hand) and_params(ph, &ah, &bh, &ch);
        for (int side = 0; side < 2; side++) {
            int u = side ? c->in1[h] : c->in0[h];
            if (u < n || c->fan[u] != 1) continue;
            int pu = phis[u]; int uand = phi_is_and(pu);
            int merge = 0;
            if (!hand && !uand) merge = 1;
            else if (hand && uand) { int au, bu, cu; and_params(pu, &au, &bu, &cu); int as = side ? bh : ah; merge = ((cu ^ as) == 0); }
            if (merge) { int x = uf_find(c, h), y = uf_find(c, u); if (x != y) { c->uf[y] = x; c->ufsz[x] += c->ufsz[y]; } }
        }
    }
    double s = 0;
    for (int w = n; w <= root; w++) if (c->alive[w] && uf_find(c, w) == w) { int d = c->ufsz[w] + 1; s += log_dfact(2 * d - 3); }
    return s;
}

/* ---------- cellules ---------- */
#define NO 8
typedef struct { double cnt, sw, sw2, so[NO], so2[NO], swo[NO], sw2o[NO], sw2o2[NO], slr, slr2; } Cell;
static void cell_add(Cell *C, double w, const double *o, double lr) {
    C->cnt += 1; C->sw += w; C->sw2 += w * w; C->slr += lr; C->slr2 += lr * lr;
    for (int j = 0; j < NO; j++) { C->so[j] += o[j]; C->so2[j] += o[j] * o[j]; C->swo[j] += w * o[j]; C->sw2o[j] += w * w * o[j]; C->sw2o2[j] += w * w * o[j] * o[j]; }
}
static void cell_merge(Cell *A, const Cell *B) {
    A->cnt += B->cnt; A->sw += B->sw; A->sw2 += B->sw2; A->slr += B->slr; A->slr2 += B->slr2;
    for (int j = 0; j < NO; j++) { A->so[j] += B->so[j]; A->so2[j] += B->so2[j]; A->swo[j] += B->swo[j]; A->sw2o[j] += B->sw2o[j]; A->sw2o2[j] += B->sw2o2[j]; }
}

typedef struct { uint16_t k, kp; float lr, y01, y025, yz, Dm, dyz0, dyz1; uint8_t and0, and1, triv, pad; u64 tt; } Rec;

static int KMIN, KMAX, KSTEP, S; static u64 SEED;
static Cell *GC; /* [k][kp] */
static pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
static int nextunit; static int nunits; static int *unit_k; static int *unit_s0; static int CH = 500;
static Dp *DPS; static FILE *FREC; static Rec *RECS; static double *Dm_dummy;
static long long tot_chg;

static double mean_D(const u64 *f) { Obs o = observe(f); return o.Dm; }

static void *worker(void *arg) {
    (void)arg;
    Circ *c = malloc(sizeof(Circ));
    Cell *loc = calloc(KMAX + 2, sizeof(Cell));
    for (;;) {
        int u = __atomic_fetch_add(&nextunit, 1, __ATOMIC_RELAXED);
        if (u >= nunits) break;
        int k = unit_k[u], s0 = unit_s0[u], s1 = s0 + CH; if (s1 > S) s1 = S;
        memset(loc, 0, sizeof(Cell) * (KMAX + 2));
        long long chg = 0;
        for (int sidx = s0; sidx < s1; sidx++) {
            Rng r; rseed(&r, SEED ^ ((u64)n << 56) ^ ((u64)k << 32) ^ (u64)sidx);
            sample_circuit(c, &DPS[k], &r);
            int out = n + k - 1;
            /* P0 : type de la sortie d'origine */
            int and0 = c->g[k - 1].ty < 8;
            double dyz0 = and0 ? 0.5 * (mean_D(c->T[c->g[k - 1].a]) + mean_D(c->T[c->g[k - 1].b])) : 0;
            int root, rneg, nchg = 0;
            int kp = reduce(c, &root, &rneg, &nchg); chg += nchg;
            int triv = root < n;
            Obs o = observe(c->T[out]);
            int and1 = 0; double dyz1 = 0, lr = 0;
            if (!triv) {
                int ph = phi_of(c->T[c->in0[root]], c->T[c->in1[root]], c->T[root]);
                and1 = phi_is_and(ph);
                if (and1) dyz1 = 0.5 * (mean_D(c->T[c->in0[root]]) + mean_D(c->T[c->in1[root]]));
                lr = log_rhat(c, root);
            }
            double ov[NO] = { o.y01, o.y025, o.yz, o.Dm, (double)and1, dyz1 * and1, (double)and0, dyz0 * and0 };
            double w = exp(-lr);
            cell_add(&loc[kp > KMAX ? KMAX + 1 : kp], w, ov, lr);
            if (RECS) { Rec *R = &RECS[(size_t)(k - KMIN) / KSTEP * S + sidx];
                R->k = k; R->kp = kp; R->lr = lr; R->y01 = o.y01; R->y025 = o.y025; R->yz = o.yz; R->Dm = o.Dm; R->dyz0 = dyz0; R->dyz1 = dyz1;
                R->and0 = and0; R->and1 = and1; R->triv = triv; R->pad = 0; R->tt = c->T[out][0]; }
        }
        pthread_mutex_lock(&mtx);
        for (int j = 0; j <= KMAX + 1; j++) if (loc[j].cnt) cell_merge(&GC[(size_t)k * (KMAX + 2) + j], &loc[j]);
        tot_chg += chg;
        pthread_mutex_unlock(&mtx);
    }
    free(c); free(loc);
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: proxy n kmin kmax pas S graine cellules [echantillons]\n"); return 1; }
    n = atoi(argv[1]); KMIN = atoi(argv[2]); KMAX = atoi(argv[3]); KSTEP = atoi(argv[4]); S = atoi(argv[5]); SEED = strtoull(argv[6], 0, 10);
    if (getenv("NTHR")) NTHR = atoi(getenv("NTHR"));
    if (KMAX >= MAXK) { fprintf(stderr, "kmax trop grand\n"); return 1; }
    N = 1 << n; NW = N >= 64 ? N / 64 : 1; LASTMASK = N >= 64 ? ~0ULL : ((1ULL << N) - 1);
    t3 = 0;
    for (int v = 0; v < n; v++) for (int w = 0; w < NW; w++) { u64 m = 0; for (int b = 0; b < 64 && w * 64 + b < N; b++) if (((w * 64 + b) >> v) & 1) m |= 1ULL << b; X[v][w] = m; }
    for (int x = 0; x < N; x++) if (__builtin_popcount(x) == 3) t3++;
    CM = calloc((size_t)N * NW, sizeof(u64));
    for (int e = 0; e < N; e++) for (int x = 0; x < N; x++) if (__builtin_popcount(x ^ e) == 3) CM[(size_t)e * NW + x / 64] |= 1ULL << (x % 64);
    DPS = calloc(KMAX + 1, sizeof(Dp));
    for (int k = KMIN; k <= KMAX; k += KSTEP) DPS[k] = make_dp(k);
    GC = calloc((size_t)(KMAX + 1) * (KMAX + 2), sizeof(Cell));
    int nk = (KMAX - KMIN) / KSTEP + 1;
    if (argc > 8) { RECS = calloc((size_t)nk * S, sizeof(Rec)); }
    nunits = 0; unit_k = malloc(sizeof(int) * nk * (S / CH + 1)); unit_s0 = malloc(sizeof(int) * nk * (S / CH + 1));
    /* grands k d'abord (équilibrage) */
    for (int k = KMAX - (KMAX - KMIN) % KSTEP; k >= KMIN; k -= KSTEP) for (int s0 = 0; s0 < S; s0 += CH) { unit_k[nunits] = k; unit_s0[nunits] = s0; nunits++; }
    pthread_t th[64];
    for (int i = 0; i < NTHR; i++) pthread_create(&th[i], NULL, worker, NULL);
    for (int i = 0; i < NTHR; i++) pthread_join(th[i], NULL);
    FILE *fc = fopen(argv[7], "w");
    fprintf(fc, "# n=%d kmin=%d kmax=%d pas=%d S=%d graine=%llu t=%d simplifications=%lld\n", n, KMIN, KMAX, KSTEP, S, (unsigned long long)SEED, t3, tot_chg);
    fprintf(fc, "# k kp cnt sw sw2 slr slr2 puis, pour o = y01 y025 yz Dm and1 dyz1*and1 and0 dyz0*and0 : so so2 swo sw2o sw2o2\n");
    for (int k = KMIN; k <= KMAX; k += KSTEP) for (int j = 0; j <= KMAX + 1; j++) {
        Cell *C = &GC[(size_t)k * (KMAX + 2) + j]; if (!C->cnt) continue;
        fprintf(fc, "%d %d %.0f %.17g %.17g %.17g %.17g", k, j, C->cnt, C->sw, C->sw2, C->slr, C->slr2);
        for (int o = 0; o < NO; o++) fprintf(fc, " %.17g %.17g %.17g %.17g %.17g", C->so[o], C->so2[o], C->swo[o], C->sw2o[o], C->sw2o2[o]);
        fprintf(fc, "\n");
    }
    fclose(fc);
    if (RECS) { FILE *fr = fopen(argv[8], "wb"); fwrite(RECS, sizeof(Rec), (size_t)nk * S, fr); fclose(fr); }
    return 0;
}
