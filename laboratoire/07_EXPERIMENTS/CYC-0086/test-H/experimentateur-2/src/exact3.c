/*
 * CYC-0086, test H, expérimentateur 2 : loi exacte de nu^=_k, version
 * réduite par la symétrie des permutations des variables (n <= 6).
 * Écrit de zéro. Même modèle et même représentation que exact.c :
 * états = ensembles de fonctions de portes, normalisées modulo négation,
 * cinq opérations a&b, a&~b, ~a&b, a|b, a^b.
 *
 * Réduction : le groupe S_n agit sur les tables de vérité et sur les états ;
 * il préserve la normalisation f(0) = 0, la complexité et la densité sur la
 * sphère S3(0). On ne garde à chaque niveau qu'un représentant canonique
 * (plus petit n-uplet trié sur les n! permutations) de chaque orbite d'états.
 *  - Les enfants des représentants, recanonisés, donnent tous les
 *    représentants du niveau suivant (si S' = S + g et sigma S = rep(S),
 *    alors sigma S' est un enfant de rep(S)).
 *  - Les fonctions nouvelles trouvées depuis les représentants sont closes
 *    par S_n avant d'entrer dans la table complète H (qui sert au test
 *    « déjà de complexité < k »).
 *  - Au dernier niveau K, on garde seulement les classes canoniques des
 *    fonctions nouvelles, avec la taille de leur orbite (n!/|stab|) : la
 *    densité sur S3(0) est invariante par permutation.
 * Dernier niveau : astuce des couples (état de niveau K-2, porte g), sortie
 * lisant g (la dernière porte interne d'un ordre topologique d'un circuit
 * minimal n'est lue que par la sortie).
 *
 * Usage : exact3 n K log2capH log2capF nthreads
 *
 * exact3 : même programme que exact2, mais le groupe est S_n x (Z/2)^n
 * (permutations ET translations des entrées, x -> x xor e), qui agit sur les
 * classes {f, ~f} et préserve la complexité. La densité sur S3(0) n'est
 * invariante que par permutation : pour une classe de représentant f, la
 * loi de D sur l'orbite est celle de D(f o tau_e), e uniforme (calcul exact
 * en entiers : n!/|stab| x nombre de translations par valeur de c).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>
#include <time.h>

typedef uint64_t T;
static int n, K, NT;
static T FULL, X[8], M3;
static int t3, NPERM;
static int swp[800];     /* suite de transpositions adjacentes (Steinhaus-Johnson-Trotter) */
static T swm[8];         /* masque des positions avec x_i = 1, x_{i+1} = 0 */
static int swd[8];

static inline uint64_t mix(uint64_t x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31; return x;
}
static inline T op(int ty, T a, T b) {
    switch (ty) {
    case 0: return a & b;
    case 1: return a & ~b & FULL;
    case 2: return ~a & b & FULL;
    case 3: return a | b;
    default: return a ^ b;
    }
}
/* échange des variables i et i+1 */
static inline T tswap(T f, int i) {
    T m = swm[i]; int d = swd[i];
    return (f & ~(m | (m << d))) | ((f & m) << d) | ((f >> d) & m);
}
static T trm[8]; static int trd[8];
/* translation de l'entrée i (x_i -> ~x_i), puis normalisation f(0) = 0 */
static inline T ttr(T f, int i) { T m = trm[i]; int d = trd[i]; return ((f & m) << d) | ((f >> d) & m); }
static inline T nrm(T f) { return (f & 1) ? (~f & FULL) : f; }
static double now(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

/* ---- table concurrente de fonctions ---- */
typedef struct { uint64_t mask; _Atomic uint64_t *key; uint8_t *lev; _Atomic uint64_t cnt; const char *nom; } FTab;
static FTab H, F;
static void ft_init(FTab *t, int lc, const char *nom) {
    t->mask = (1ULL << lc) - 1; t->key = calloc(t->mask + 1, 8); t->lev = calloc(t->mask + 1, 1);
    t->cnt = 0; t->nom = nom;
    if (!t->key || !t->lev) { fprintf(stderr, "mémoire %s\n", nom); exit(3); }
}
static inline int ft_has(FTab *t, T f) {
    uint64_t i = mix(f) & t->mask;
    for (;;) {
        uint64_t k = atomic_load_explicit(&t->key[i], memory_order_relaxed);
        if (k == f) return 1;
        if (k == 0) return 0;
        i = (i + 1) & t->mask;
    }
}
static int ft_insert(FTab *t, T f, int lev) {
    uint64_t i = mix(f) & t->mask;
    for (;;) {
        uint64_t k = atomic_load_explicit(&t->key[i], memory_order_relaxed);
        if (k == f) return 0;
        if (k == 0) {
            uint64_t exp = 0;
            if (atomic_compare_exchange_strong(&t->key[i], &exp, f)) {
                t->lev[i] = (uint8_t)lev;
                uint64_t c = atomic_fetch_add(&t->cnt, 1) + 1;
                if (c > (t->mask + 1) / 10 * 7) { fprintf(stderr, "table %s pleine\n", t->nom); exit(2); }
                return 1;
            }
            if (exp == f) return 0;
        }
        i = (i + 1) & t->mask;
    }
}

/* ---- canonisation ---- */
static inline void sort_small(T *a, int m) {
    for (int i = 1; i < m; i++) { T v = a[i]; int j = i - 1; while (j >= 0 && a[j] > v) { a[j + 1] = a[j]; j--; } a[j + 1] = v; }
}
static inline int lexless(const T *a, const T *b, int m) {
    for (int i = 0; i < m; i++) if (a[i] != b[i]) return a[i] < b[i];
    return 0;
}
static void canon_state(T *s, int m) {
    T cur[16], tmp[16], best[16], base[16];
    memcpy(best, s, m * sizeof(T)); sort_small(best, m);
    for (int e = 0; e < (1 << n); e++) {
        for (int j = 0; j < m; j++) { T f = s[j]; for (int i = 0; i < n; i++) if (e >> i & 1) f = ttr(f, i); base[j] = f; }
        for (int j = 0; j < m; j++) cur[j] = nrm(base[j]);
        memcpy(tmp, cur, m * sizeof(T)); sort_small(tmp, m);
        if (lexless(tmp, best, m)) memcpy(best, tmp, m * sizeof(T));
        for (int p = 0; p < NPERM - 1; p++) {
            int i = swp[p];
            for (int j = 0; j < m; j++) cur[j] = tswap(cur[j], i);
            memcpy(tmp, cur, m * sizeof(T)); sort_small(tmp, m);
            if (lexless(tmp, best, m)) memcpy(best, tmp, m * sizeof(T));
        }
    }
    memcpy(s, best, m * sizeof(T));
}
/* forme canonique d'une fonction et nombre de permutations qui la fixent */
/* forme canonique sous S_n x translations ; stab = taille du stabilisateur ;
   ce[c] = nombre de translations e avec |f o tau_e ∩ S3(0)| = c */
static T canon_fun_e(T f, int *stab, int *ce) {
    T best = f; int st = 0;
    for (int e = 0; e < (1 << n); e++) {
        T g = f; for (int i = 0; i < n; i++) if (e >> i & 1) g = ttr(g, i);
        if (ce) ce[__builtin_popcountll(g & M3)]++;
        T cur = nrm(g);
        if (cur < best) best = cur;
        if (cur == f) st++;
        for (int p = 0; p < NPERM - 1; p++) {
            cur = tswap(cur, swp[p]);
            if (cur < best) best = cur;
            if (cur == f) st++;
        }
    }
    *stab = st; return best;
}
static T canon_fun(T f, int *stab) { return canon_fun_e(f, stab, NULL); }
static void close_into_H(T f, int lev) {
    for (int e = 0; e < (1 << n); e++) {
        T g = f; for (int i = 0; i < n; i++) if (e >> i & 1) g = ttr(g, i);
        T cur = nrm(g); ft_insert(&H, cur, lev);
        for (int p = 0; p < NPERM - 1; p++) { cur = tswap(cur, swp[p]); ft_insert(&H, cur, lev); }
    }
}

/* ---- tables d'états locales ---- */
typedef struct { uint64_t cap, cnt; uint64_t *h; T *rec; } STab;
static void st_insert(STab *s, uint64_t h, const T *r, int len);
static void st_grow(STab *s, int len) {
    STab o = *s;
    s->cap = o.cap ? o.cap * 2 : (1u << 14); s->cnt = 0;
    s->h = calloc(s->cap, 8); s->rec = malloc(s->cap * len * sizeof(T));
    if (!s->h || !s->rec) { fprintf(stderr, "mémoire états\n"); exit(3); }
    for (uint64_t i = 0; i < o.cap; i++) if (o.h[i]) st_insert(s, o.h[i], o.rec + i * len, len);
    free(o.h); free(o.rec);
}
static void st_insert(STab *s, uint64_t h, const T *r, int len) {
    if (2 * (s->cnt + 1) > s->cap) st_grow(s, len);
    uint64_t m = s->cap - 1, i = h & m;
    while (s->h[i]) {
        if (s->h[i] == h && memcmp(s->rec + i * len, r, len * sizeof(T)) == 0) return;
        i = (i + 1) & m;
    }
    s->h[i] = h; memcpy(s->rec + i * len, r, len * sizeof(T)); s->cnt++;
}
static uint64_t hrec(const T *r, int len) { uint64_t h = 0x1234567; for (int i = 0; i < len; i++) h = mix(h ^ r[i]); return h ? h : 1; }

static int L; static T *P; static uint64_t cntP;
static STab *tabs;
static _Atomic uint64_t next_chunk;
#define CHUNK 16
static int mode; /* 0 : états du niveau suivant ; 1 : passe A ; 2 : passe B */

static inline int wires(const T *S, T *W) {
    for (int i = 0; i < n; i++) W[i] = X[i];
    for (int i = 0; i < L; i++) W[n + i] = S[i];
    return n + L;
}
static inline int inW(const T *W, int nw, T g) { for (int i = 0; i < nw; i++) if (W[i] == g) return 1; return 0; }

static void *worker(void *arg) {
    int tid = (int)(intptr_t)arg;
    T W[16], child[16];
    for (;;) {
        uint64_t c0 = atomic_fetch_add(&next_chunk, CHUNK);
        if (c0 >= cntP) break;
        uint64_t c1 = c0 + CHUNK < cntP ? c0 + CHUNK : cntP;
        for (uint64_t p = c0; p < c1; p++) {
            const T *S = P + p * L;
            int nw = wires(S, W);
            for (int a = 0; a < nw; a++) for (int b = a + 1; b < nw; b++)
                for (int ty = 0; ty < 5; ty++) {
                    T g = op(ty, W[a], W[b]);
                    if (g == 0 || inW(W, nw, g)) continue;
                    if (mode == 0) {
                        memcpy(child, S, L * sizeof(T)); child[L] = g;
                        canon_state(child, L + 1);
                        st_insert(&tabs[tid], hrec(child, L + 1), child, L + 1);
                        if (!ft_has(&H, g)) ft_insert(&F, g, L + 1);
                    } else if (mode == 1) {
                        if (!ft_has(&H, g)) ft_insert(&F, g, L + 1);
                    } else {
                        for (int w = 0; w < nw; w++)
                            for (int t2 = 0; t2 < 5; t2++) {
                                T o = op(t2, g, W[w]);
                                if (o && !ft_has(&H, o)) ft_insert(&F, o, L + 2);
                            }
                    }
                }
        }
    }
    return NULL;
}
static void run(void *(*f)(void *)) {
    pthread_t th[64]; atomic_store(&next_chunk, 0);
    for (int i = 0; i < NT; i++) pthread_create(&th[i], NULL, f, (void *)(intptr_t)i);
    for (int i = 0; i < NT; i++) pthread_join(th[i], NULL);
}

/* clôture de F (fonctions trouvées) dans H, au niveau lev ; vide F */
static uint64_t *Flist; static uint64_t Fn; static int closelev;
static void *closer(void *arg) {
    (void)arg;
    for (;;) {
        uint64_t c0 = atomic_fetch_add(&next_chunk, 1024);
        if (c0 >= Fn) break;
        uint64_t c1 = c0 + 1024 < Fn ? c0 + 1024 : Fn;
        for (uint64_t i = c0; i < c1; i++) close_into_H(Flist[i], closelev);
    }
    return NULL;
}
static void collectF(void) {
    Fn = 0;
    for (uint64_t i = 0; i <= F.mask; i++) if (F.key[i]) Fn++;
    Flist = malloc((Fn ? Fn : 1) * 8); uint64_t j = 0;
    for (uint64_t i = 0; i <= F.mask; i++) if (F.key[i]) { Flist[j++] = F.key[i]; F.key[i] = 0; }
    F.cnt = 0;
}
static void close_level(int lev) {
    collectF(); closelev = lev;
    uint64_t saveP = cntP; cntP = Fn;  /* réutilise le compteur de blocs */
    pthread_t th[64]; atomic_store(&next_chunk, 0);
    for (int i = 0; i < NT; i++) pthread_create(&th[i], NULL, closer, NULL);
    for (int i = 0; i < NT; i++) pthread_join(th[i], NULL);
    cntP = saveP; free(Flist);
}

/* classes du dernier niveau */
static uint64_t histK[65], classesK, normK;
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static FTab C; /* classes canoniques */
static void *classer(void *arg) {
    (void)arg;
    uint64_t hl[65] = {0}, cl = 0, nl = 0;
    for (;;) {
        uint64_t c0 = atomic_fetch_add(&next_chunk, 1024);
        if (c0 >= Fn) break;
        uint64_t c1 = c0 + 1024 < Fn ? c0 + 1024 : Fn;
        for (uint64_t i = c0; i < c1; i++) {
            int st; T c = canon_fun(Flist[i], &st);
            if (ft_insert(&C, c, K)) {
                int ce[65]; memset(ce, 0, sizeof ce); int st2;
                canon_fun_e(c, &st2, ce);
                uint64_t orb = ((uint64_t)NPERM << n) / st2;
                /* T[c] = n! (ce[c] + ce[t-c]) / |stab| : la fonction et sa négation */
                for (int cc = 0; cc <= t3; cc++) {
                    uint64_t num = (uint64_t)NPERM * (ce[cc] + ce[t3 - cc]);
                    if (num % st2) { fprintf(stderr, "division non entière\n"); exit(7); }
                    hl[cc] += num / st2;
                }
                cl++; nl += orb;
            }
        }
    }
    pthread_mutex_lock(&mu);
    for (int c = 0; c <= t3; c++) histK[c] += hl[c];
    classesK += cl; normK += nl;
    pthread_mutex_unlock(&mu);
    return NULL;
}

/* écrit les représentants canoniques (sous S_n) de chaque niveau : prefix_k.bin, triés */
static uint64_t *Dl[16]; static uint64_t Dn[16];
static void *dumper(void *arg) {
    int tid = (int)(intptr_t)arg;
    uint64_t lo = (H.mask + 1) / NT * tid, hi = (tid == NT - 1) ? H.mask + 1 : (H.mask + 1) / NT * (tid + 1);
    for (uint64_t i = lo; i < hi; i++) {
        uint64_t f = H.key[i]; if (!f) continue;
        int st; if (canon_fun(f, &st) != f) continue;
        int lv = H.lev[i];
        pthread_mutex_lock(&mu); Dl[lv][Dn[lv]++] = f; pthread_mutex_unlock(&mu);
    }
    return NULL;
}
static int cmpu(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }
static void dump(const char *prefix) {
    for (int lv = 0; lv < K; lv++) { Dl[lv] = malloc(sizeof(uint64_t) * (H.cnt + 1)); Dn[lv] = 0; }
    pthread_t th[64];
    for (int i = 0; i < NT; i++) pthread_create(&th[i], NULL, dumper, (void *)(intptr_t)i);
    for (int i = 0; i < NT; i++) pthread_join(th[i], NULL);
    Dn[K] = 0; Dl[K] = malloc(sizeof(uint64_t) * (C.cnt + 1));
    for (uint64_t i = 0; i <= C.mask; i++) if (C.key[i]) Dl[K][Dn[K]++] = C.key[i];
    for (int lv = 0; lv <= K; lv++) {
        qsort(Dl[lv], Dn[lv], 8, cmpu);
        char nm[512]; snprintf(nm, sizeof nm, "%s_%d.bin", prefix, lv);
        FILE *fo = fopen(nm, "wb"); fwrite(Dl[lv], 8, Dn[lv], fo); fclose(fo);
        fprintf(stderr, "# %s : %llu représentants\n", nm, (unsigned long long)Dn[lv]);
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: exact3 n K log2capH log2capF nthreads\n"); return 1; }
    n = atoi(argv[1]); K = atoi(argv[2]); int lh = atoi(argv[3]), lf = atoi(argv[4]); NT = atoi(argv[5]);
    if (n < 2 || n > 6 || K < 2) return 1;
    int N2 = 1 << n;
    FULL = (N2 == 64) ? ~0ULL : ((1ULL << N2) - 1);
    for (int i = 0; i < n; i++) { X[i] = 0; for (int x = 0; x < N2; x++) if (x >> i & 1) X[i] |= 1ULL << x; }
    M3 = 0; t3 = 0;
    for (int x = 0; x < N2; x++) if (__builtin_popcount(x) == 3) { M3 |= 1ULL << x; t3++; }
    for (int i = 0; i + 1 < n; i++) {
        swm[i] = 0; swd[i] = (1 << (i + 1)) - (1 << i);
        for (int x = 0; x < N2; x++) if ((x >> i & 1) && !(x >> (i + 1) & 1)) swm[i] |= 1ULL << x;
    }
    for (int i = 0; i < n; i++) { trd[i] = 1 << i; trm[i] = 0; for (int x = 0; x < N2; x++) if (!(x >> i & 1)) trm[i] |= 1ULL << x; }
    /* Steinhaus-Johnson-Trotter : n!-1 transpositions adjacentes */
    {
        int perm[8], dir[8], pos; NPERM = 1;
        for (int i = 0; i < n; i++) { perm[i] = i; dir[i] = -1; NPERM *= (i + 1); }
        for (int s = 0; s < NPERM - 1; s++) {
            int mi = -1;
            for (int i = 0; i < n; i++) {
                int j = i + dir[perm[i]];
                if (j >= 0 && j < n && perm[j] < perm[i] && (mi < 0 || perm[i] > perm[mi])) mi = i;
            }
            int j = mi + dir[perm[mi]]; int v = perm[mi];
            perm[mi] = perm[j]; perm[j] = v; pos = mi < j ? mi : j;
            swp[s] = pos;
            for (int i = 0; i < n; i++) if (perm[i] > v) dir[perm[i]] = -dir[perm[i]];
        }
    }
    ft_init(&H, lh, "H"); ft_init(&F, lf, "F");
    for (int i = 0; i < n; i++) ft_insert(&H, X[i], 0);
    double t0 = now();
    L = 0; cntP = 1; P = malloc(sizeof(T));
    tabs = calloc(NT, sizeof(STab));
    while (L < K - 2) {
        double ta = now();
        memset(tabs, 0, NT * sizeof(STab));
        mode = 0; run(worker);
        /* fusion des tables locales */
        STab g = {0};
        for (int i = 0; i < NT; i++) {
            for (uint64_t s = 0; s < tabs[i].cap; s++) if (tabs[i].h[s]) st_insert(&g, tabs[i].h[s], tabs[i].rec + s * (L + 1), L + 1);
            free(tabs[i].h); free(tabs[i].rec);
        }
        T *Q = malloc((g.cnt ? g.cnt : 1) * (L + 1) * sizeof(T)); uint64_t q = 0;
        for (uint64_t s = 0; s < g.cap; s++) if (g.h[s]) { memcpy(Q + q * (L + 1), g.rec + s * (L + 1), (L + 1) * sizeof(T)); q++; }
        free(g.h); free(g.rec);
        close_level(L + 1);
        free(P); P = Q; cntP = q; L++;
        fprintf(stderr, "# niveau %d : %llu représentants d'états, |H| = %llu (%.1f s)\n", L, (unsigned long long)cntP, (unsigned long long)H.cnt, now() - ta);
    }
    double ta = now();
    mode = 1; run(worker); close_level(K - 1);
    fprintf(stderr, "# passe A (niveau %d) : |H| = %llu (%.1f s)\n", K - 1, (unsigned long long)H.cnt, now() - ta);
    ta = now();
    mode = 2; run(worker);
    fprintf(stderr, "# passe B (niveau %d) : %llu fonctions nouvelles trouvées (%.1f s)\n", K, (unsigned long long)F.cnt, now() - ta);
    ta = now();
    collectF(); free(F.key); free(F.lev);
    ft_init(&C, lf, "C");
    { uint64_t saveP = cntP; cntP = Fn; run(classer); cntP = saveP; }
    fprintf(stderr, "# classes du niveau %d : %llu (%.1f s)\n", K, (unsigned long long)classesK, now() - ta);

    static uint64_t hist[16][65], cnt[16];
    for (uint64_t i = 0; i <= H.mask; i++) {
        uint64_t f = H.key[i]; if (!f) continue;
        int lv = H.lev[i], c = __builtin_popcountll(f & M3);
        cnt[lv]++; hist[lv][c]++; hist[lv][t3 - c]++;
    }
    cnt[K] = normK; for (int c = 0; c <= t3; c++) hist[K][c] = histK[c];
    printf("{\"n\": %d, \"K\": %d, \"t\": %d, \"secondes\": %.2f, \"classes_perm_K\": %llu, \"niveaux\": [\n",
           n, K, t3, now() - t0, (unsigned long long)classesK);
    for (int lv = 0; lv <= K; lv++) {
        printf("  {\"k\": %d, \"classes\": %llu, \"hist\": [", lv, (unsigned long long)cnt[lv]);
        for (int c = 0; c <= t3; c++) printf("%s%llu", c ? ", " : "", (unsigned long long)hist[lv][c]);
        printf("]}%s\n", lv < K ? "," : "");
    }
    printf("]}\n");
    if (argc >= 7) dump(argv[6]);
    return 0;
}
