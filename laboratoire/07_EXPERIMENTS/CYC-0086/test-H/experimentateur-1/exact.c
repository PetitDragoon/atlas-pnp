/* CYC-0086, test H, expérimentateur 1 — loi exacte ν⁼ₖ et ρₖ (n ≤ 6).
 *
 * Énumère, pour chaque niveau k, toutes les classes de circuits minimaux
 * (base B₂, constantes et sortie sur fil gratuites) :
 *   - portes internes normalisées (c = 0 : 4 types ET + XOR), la polarité
 *     interne donne le facteur 2^(k−1) ;
 *   - sortie normalisée (c = 0) : F et ¬F partagent la clé min(F, ¬F) ;
 *   - paire de fils non ordonnée (l'échange des fils avec transposition
 *     du type est une identification) ;
 *   - ordre topologique canonique : glouton lexicographique sur la clé
 *     min(g, ¬g) des fonctions des portes (toutes distinctes dans un
 *     circuit minimal) ;
 *   - élagages valides pour un circuit minimal : porte non constante, ni
 *     ±littéral, ni ± une porte antérieure ; toute porte sert.
 * Un circuit de taille k dont la sortie F ∉ E_{k−1} est minimal.
 * r(F) = 2^(k−1) · cnt[min(F, ¬F)].
 *
 * Usage : exact n kmax capacite_log2 [dossier_sortie] [passes_dernier_niveau] [capacite_log2_dernier_niveau]
 * Le dernier niveau peut être réparti en passes (clés filtrées par une
 * empreinte modulo le nombre de passes) pour tenir en mémoire ; il n'est
 * alors pas écrit sur disque.
 * Sortie : une ligne de statistiques par niveau, et un fichier binaire
 * niveau_n{n}_k{k}.bin : (clé u64, cnt u32, cntET u32, sYZ u64) par clé.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <time.h>

typedef uint64_t u64;
static int n, N, KMAX, NTHR = 12;
static u64 FULL, X[6], S3;
static int t3;

static inline u64 keyof(u64 f) { u64 g = f ^ FULL; return f < g ? f : g; }

/* ---- ensemble E_{k-1} (clés normalisées) ---- */
static u64 *setT; static u64 setMask;
#define EMPTY (~0ULL)
static inline u64 hsh(u64 x) { x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; x *= 0xBF58476D1CE4E5B9ULL; x ^= x >> 32; return x; }
static int set_has(u64 k) { u64 h = hsh(k) & setMask; while (setT[h] != EMPTY) { if (setT[h] == k) return 1; h = (h + 1) & setMask; } return 0; }
static void set_add(u64 k) { u64 h = hsh(k) & setMask; while (setT[h] != EMPTY) { if (setT[h] == k) return; h = (h + 1) & setMask; } setT[h] = k; }

/* ---- table du niveau k ---- */
static u64 *lvK; static uint32_t *lvC, *lvA; static u64 *lvS; static u64 lvMask; static u64 lvUsed;
static void lv_add(u64 k, int isand, u64 syz) {
    u64 h = hsh(k) & lvMask;
    for (;;) {
        u64 cur = __atomic_load_n(&lvK[h], __ATOMIC_ACQUIRE);
        if (cur == k) break;
        if (cur == EMPTY) {
            u64 exp = EMPTY;
            if (__atomic_compare_exchange_n(&lvK[h], &exp, k, 0, __ATOMIC_ACQ_REL, __ATOMIC_ACQUIRE)) { __atomic_add_fetch(&lvUsed, 1, __ATOMIC_RELAXED); break; }
            if (exp == k) break;
        }
        h = (h + 1) & lvMask;
    }
    __atomic_add_fetch(&lvC[h], 1, __ATOMIC_RELAXED);
    if (isand) { __atomic_add_fetch(&lvA[h], 1, __ATOMIC_RELAXED); __atomic_add_fetch(&lvS[h], syz, __ATOMIC_RELAXED); }
}

/* types normalisés : 0..3 ET (y^a)(z^b) avec a = ty>>1, b = ty&1 ; 4 XOR */
static inline u64 gatef(int ty, u64 y, u64 z) {
    if (ty == 4) return y ^ z;
    u64 yy = (ty & 2) ? (y ^ FULL) : y, zz = (ty & 1) ? (z ^ FULL) : z;
    return yy & zz;
}
static inline int absdev(u64 f) { int c = __builtin_popcountll(f & S3); int d = 2 * c - t3; return d < 0 ? -d : d; }

static int K; /* niveau en cours */
static int NPASS = 1, PASS = 0;
typedef struct { u64 w[20]; u64 key[8]; int unread[20]; } St;

static void dfs(St *s, int l, int u) {
    int W = n + l;
    /* sufmax[q] = max(key[q..l-1]) */
    u64 suf[9]; suf[l] = 0;
    int haveSuf[9]; haveSuf[l] = 0;
    for (int q = l - 1; q >= 0; q--) { suf[q] = (haveSuf[q + 1] && suf[q + 1] > s->key[q]) ? suf[q + 1] : s->key[q]; haveSuf[q] = 1; }
    int last = (l == K - 1);
    int need = u + 1 - (K - l); /* lectures de portes non lues nécessaires */
    if (last) need = u; /* la sortie doit lire toutes les non lues */
    if (need > 2) return;
    for (int i = 0; i < W; i++) {
        int ri = (i >= n) && s->unread[i];
        for (int j = i + 1; j < W; j++) {
            int rj = (j >= n) && s->unread[j];
            if (ri + rj < need) continue;
            int p = (j >= n) ? j - n : ((i >= n) ? i - n : -1); /* j > i, donc j domine */
            int hs = haveSuf[p + 1]; u64 bound = suf[p + 1];
            u64 y = s->w[i], z = s->w[j];
            for (int ty = 0; ty < 5; ty++) {
                u64 g = gatef(ty, y, z);
                u64 kg = keyof(g);
                if (hs && kg <= bound) continue;
                if (last) {
                    if (NPASS > 1 && (int)((hsh(kg ^ 0x5bd1e995ULL) >> 40) % (u64)NPASS) != PASS) continue;
                    if (set_has(kg)) continue;
                    int isand = ty < 4;
                    u64 syz = isand ? (u64)(absdev(y) + absdev(z)) : 0;
                    lv_add(kg, isand, syz);
                } else {
                    if (kg == 0) continue;
                    int bad = 0;
                    for (int v = 0; v < n; v++) if (kg == keyof(X[v])) { bad = 1; break; }
                    if (bad) continue;
                    for (int q = 0; q < l; q++) if (s->key[q] == kg) { bad = 1; break; }
                    if (bad) continue;
                    s->w[W] = g; s->key[l] = kg; s->unread[W] = 1;
                    int ou_i = s->unread[i], ou_j = s->unread[j];
                    if (i >= n) s->unread[i] = 0;
                    if (j >= n) s->unread[j] = 0;
                    dfs(s, l + 1, u - ri - rj + 1);
                    s->unread[i] = ou_i; s->unread[j] = ou_j;
                }
            }
        }
    }
}

/* parallélisation : préfixes des deux premières portes */
typedef struct { St s; int l, u; } Job;
static Job *jobs; static int njobs, capjobs; static int nextjob;
static void gen_prefix(St *s, int l, int u, int depth) {
    if (l == depth || l == K - 1) {
        if (njobs == capjobs) { capjobs = capjobs ? 2 * capjobs : 1024; jobs = realloc(jobs, sizeof(Job) * capjobs); }
        jobs[njobs].s = *s; jobs[njobs].l = l; jobs[njobs].u = u; njobs++;
        return;
    }
    int W = n + l;
    u64 suf[9]; int haveSuf[9]; suf[l] = 0; haveSuf[l] = 0;
    for (int q = l - 1; q >= 0; q--) { suf[q] = (haveSuf[q + 1] && suf[q + 1] > s->key[q]) ? suf[q + 1] : s->key[q]; haveSuf[q] = 1; }
    int need = u + 1 - (K - l);
    if (need > 2) return;
    for (int i = 0; i < W; i++) {
        int ri = (i >= n) && s->unread[i];
        for (int j = i + 1; j < W; j++) {
            int rj = (j >= n) && s->unread[j];
            if (ri + rj < need) continue;
            int p = (j >= n) ? j - n : ((i >= n) ? i - n : -1);
            for (int ty = 0; ty < 5; ty++) {
                u64 g = gatef(ty, s->w[i], s->w[j]); u64 kg = keyof(g);
                if (haveSuf[p + 1] && kg <= suf[p + 1]) continue;
                if (kg == 0) continue;
                int bad = 0;
                for (int v = 0; v < n; v++) if (kg == keyof(X[v])) { bad = 1; break; }
                for (int q = 0; q < l && !bad; q++) if (s->key[q] == kg) bad = 1;
                if (bad) continue;
                St s2 = *s; s2.w[W] = g; s2.key[l] = kg; s2.unread[W] = 1;
                if (i >= n) s2.unread[i] = 0;
                if (j >= n) s2.unread[j] = 0;
                gen_prefix(&s2, l + 1, u - ri - rj + 1, depth);
            }
        }
    }
}
static void *worker(void *arg) {
    (void)arg;
    for (;;) {
        int j = __atomic_fetch_add(&nextjob, 1, __ATOMIC_RELAXED);
        if (j >= njobs) break;
        St s = jobs[j].s;
        dfs(&s, jobs[j].l, jobs[j].u);
    }
    return NULL;
}

static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: exact n kmax caplog2 [dossier]\n"); return 1; }
    n = atoi(argv[1]); KMAX = atoi(argv[2]); int caplog = atoi(argv[3]);
    const char *dir = argc > 4 ? argv[4] : ".";
    if (getenv("NTHR")) NTHR = atoi(getenv("NTHR"));
    N = 1 << n; FULL = (N == 64) ? ~0ULL : ((1ULL << N) - 1);
    S3 = 0; t3 = 0;
    for (int v = 0; v < n; v++) { X[v] = 0; for (int x = 0; x < N; x++) if ((x >> v) & 1) X[v] |= 1ULL << x; }
    for (int x = 0; x < N; x++) if (__builtin_popcount(x) == 3) { S3 |= 1ULL << x; t3++; }
    setMask = (1ULL << caplog) - 1; setT = malloc(sizeof(u64) << caplog); memset(setT, 0xff, sizeof(u64) << caplog);
    lvMask = setMask; lvK = malloc(sizeof(u64) << caplog); lvC = malloc(4ULL << caplog); lvA = malloc(4ULL << caplog); lvS = malloc(8ULL << caplog);
    /* E_0 */
    set_add(keyof(0)); for (int v = 0; v < n; v++) set_add(keyof(X[v]));
    u64 setCount = 1 + n;
    printf("# exact n=%d t=%d kmax=%d threads=%d\n", n, t3, KMAX, NTHR);
    printf("# colonnes: n k |E=k| cles sum_cnt rmin rmax rmoy CV Lambda varlnr | nu: p01 p025 pz ED partET dYZ | rho: p01 p025 pz ED partET dYZ | temps\n");
    fflush(stdout);
    int caplast = argc > 6 ? atoi(argv[6]) : caplog;
    int npl = argc > 5 ? atoi(argv[5]) : 1;
    for (K = 1; K <= KMAX; K++) {
        double t0 = now();
        NPASS = (K == KMAX) ? npl : 1;
        if (K == KMAX && caplast != caplog) {
            free(lvK); free(lvC); free(lvA); free(lvS);
            lvMask = (1ULL << caplast) - 1; lvK = malloc(sizeof(u64) << caplast); lvC = malloc(4ULL << caplast); lvA = malloc(4ULL << caplast); lvS = malloc(8ULL << caplast);
        }
        /* accumulateurs du niveau */
        u64 keys = 0; double sumc = 0, sumc2 = 0; uint32_t cmin = 0xffffffff, cmax = 0;
        double nu[6] = {0}, rho[6] = {0};
        double p2k = ldexp(1.0, K - 1);
        double dyzN = 0, dyzR = 0, andN = 0, andR = 0;
        static u64 hist[1 << 22]; memset(hist, 0, sizeof hist); u64 histover = 0;
        char fn[512]; snprintf(fn, sizeof fn, "%s/niveau_n%d_k%d.bin", dir, n, K);
        FILE *fo = (NPASS == 1) ? fopen(fn, "wb") : NULL;
        for (PASS = 0; PASS < NPASS; PASS++) {
            double tp = now();
            memset(lvK, 0xff, sizeof(u64) * (lvMask + 1)); memset(lvC, 0, 4 * (lvMask + 1)); memset(lvA, 0, 4 * (lvMask + 1)); memset(lvS, 0, 8 * (lvMask + 1)); lvUsed = 0;
            St s0; memset(&s0, 0, sizeof s0);
            for (int v = 0; v < n; v++) s0.w[v] = X[v];
            njobs = 0; nextjob = 0;
            int depth = K >= 4 ? 3 : (K >= 2 ? 1 : 0);
            gen_prefix(&s0, 0, 0, depth);
            pthread_t th[64];
            for (int i = 0; i < NTHR; i++) pthread_create(&th[i], NULL, worker, NULL);
            for (int i = 0; i < NTHR; i++) pthread_join(th[i], NULL);
            if ((double)lvUsed > 0.75 * (double)(lvMask + 1)) { fprintf(stderr, "table trop pleine\n"); return 2; }
            for (u64 h = 0; h <= lvMask; h++) if (lvK[h] != EMPTY) {
                u64 f = lvK[h]; double c = lvC[h];
                keys++; sumc += c; sumc2 += c * c; if (lvC[h] < cmin) cmin = lvC[h]; if (lvC[h] > cmax) cmax = lvC[h];
                if (lvC[h] < (1u << 22)) hist[lvC[h]]++; else histover++;
                int c3 = __builtin_popcountll(f & S3); int d = 2 * c3 - t3; if (d < 0) d = -d;
                double D = d / (2.0 * t3);
                int e1 = (5 * d >= t3), e2 = (2 * d >= t3), ez = ((double)d * d >= 9.0 * t3);
                nu[0] += e1; nu[1] += e2; nu[2] += ez; nu[3] += D;
                rho[0] += c * e1; rho[1] += c * e2; rho[2] += c * ez; rho[3] += c * D;
                nu[4] += lvA[h] / c; rho[4] += lvA[h];
                if (lvA[h]) { andN += 1; dyzN += (double)lvS[h] / (2.0 * 2 * t3 * lvA[h]); dyzR += (double)lvS[h] / (2.0 * 2 * t3); andR += lvA[h]; }
                if (fo) { fwrite(&f, 8, 1, fo); fwrite(&lvC[h], 4, 1, fo); fwrite(&lvA[h], 4, 1, fo); fwrite(&lvS[h], 8, 1, fo); }
                if (K < KMAX) set_add(f);
            }
            if (NPASS > 1) { fprintf(stderr, "passe %d/%d : %llu clés, %.1fs\n", PASS + 1, NPASS, (unsigned long long)lvUsed, now() - tp); }
        }
        if (fo) fclose(fo);
        if (histover) fprintf(stderr, "attention : %llu comptes hors histogramme\n", (unsigned long long)histover);
        double meanc = sumc / keys, lam = 0, slr = 0, slr2 = 0;
        for (u64 c = 1; c < (1u << 22); c++) if (hist[c]) {
            double hc = hist[c]; lam += hc * fabs(c / sumc - 1.0 / keys);
            double lr = log(c * p2k); slr += hc * lr; slr2 += hc * lr * lr;
        }
        lam *= 0.5;
        double ml = slr / keys, vl = slr2 / keys - ml * ml;
        double cv = sqrt(sumc2 / keys - meanc * meanc) / meanc;
        double dt = now() - t0;
        printf("%d %d %llu %llu %.0f %.0f %.0f %.4f %.4f %.6f %.4f | %.6f %.6f %.6f %.6f %.6f %.6f | %.6f %.6f %.6f %.6f %.6f %.6f | %.1fs\n",
               n, K, (unsigned long long)(2 * keys), (unsigned long long)keys, sumc,
               cmin * p2k, cmax * p2k, meanc * p2k, cv, lam, vl,
               nu[0] / keys, nu[1] / keys, nu[2] / keys, nu[3] / keys, nu[4] / keys, andN ? dyzN / andN : 0,
               rho[0] / sumc, rho[1] / sumc, rho[2] / sumc, rho[3] / sumc, rho[4] / sumc, andR ? dyzR / andR : 0, dt);
        fflush(stdout);
        if (K < KMAX) {
            setCount += keys;
            if ((double)setCount > 0.75 * (double)(setMask + 1)) { fprintf(stderr, "ensemble trop plein\n"); return 2; }
        }
    }
    return 0;
}
