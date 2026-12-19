/*
 * CYC-0086, test H, expérimentateur 2 : loi exacte de nu^=_k (n <= 6).
 * Écrit de zéro, sans lire les programmes du dossier CYC-0086.
 *
 * Méthode : recherche par niveaux sur les ÉTATS, c'est-à-dire les ensembles
 * de fonctions portées par les portes d'un circuit (et non les circuits).
 *  - Les fonctions sont des tables de vérité sur 64 bits, normalisées modulo
 *    la négation (f(0) = 0) : la base B2 est stable par négation des entrées
 *    et de la sortie, donc dix types non dégénérés -> cinq opérations
 *    normalisées : a&b, a&~b, ~a&b, a|b, a^b.
 *  - Un état de niveau j est un ensemble de j fonctions normalisées
 *    distinctes, non nulles, distinctes des variables, que l'on peut calculer
 *    dans un certain ordre, chacune par une porte à partir des variables et
 *    des précédentes. Toute fonction F de complexité C(F) = k >= 2 est portée
 *    par une porte d'un état de niveau k (les portes d'un circuit minimal
 *    sont non dégénérées, distinctes modulo négation, jamais littérales).
 *  - Les états sont dédoublonnés (table de hachage par fil d'exécution,
 *    propriétaire choisi par un hachage commutatif de l'ensemble).
 *  - Dernier niveau K : dans un circuit minimal g1..g_{K-1}, g_K rangé en
 *    ordre topologique, la porte g_{K-1} n'est lue que par la sortie. On
 *    énumère donc les couples (état S de niveau K-2, porte g ajoutée), puis
 *    les sorties op(g, w), w dans les variables et S : aucun état de niveau
 *    K-1 n'est stocké.
 *  - C(F) = plus petit niveau où la classe {F, ~F} apparaît. Pour k >= 2,
 *    |E^=_k| = 2 x (nombre de classes normalisées de niveau k).
 *
 * Sortie : pour chaque k, le nombre de fonctions et l'histogramme de
 * c = |F ∩ S3(0)| (le complément donne t - c ; on compte les deux).
 *
 * Usage : exact n K log2cap nthreads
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
static int t3;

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
static double now(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

/* ---- table des fonctions (concurrente, sans verrou) ---- */
static uint64_t Hmask;
static _Atomic uint64_t *Hkey;
static uint8_t *Hlev;
static _Atomic uint64_t Hcount;

static int hinsert(T f, int lev) {
    uint64_t i = mix(f) & Hmask;
    for (;;) {
        uint64_t k = atomic_load_explicit(&Hkey[i], memory_order_relaxed);
        if (k == f) return 0;
        if (k == 0) {
            uint64_t exp = 0;
            if (atomic_compare_exchange_strong(&Hkey[i], &exp, f)) {
                Hlev[i] = (uint8_t)lev;
                uint64_t c = atomic_fetch_add(&Hcount, 1) + 1;
                if (c > (Hmask + 1) / 10 * 7) {
                    fprintf(stderr, "table des fonctions pleine (%llu)\n", (unsigned long long)c);
                    exit(2);
                }
                return 1;
            }
            if (exp == f) return 0;
        }
        i = (i + 1) & Hmask;
    }
}

/* ---- états ---- */
static int L;            /* niveau des parents */
static T *P;             /* parents : cntP x L */
static uint64_t cntP;

typedef struct {         /* table d'états d'un fil (niveau L+1) */
    uint64_t cap, cnt;
    uint64_t *h;         /* 0 = vide */
    T *rec;              /* cap x (L+1) */
} STab;
static STab *tabs;

static void st_insert(STab *s, uint64_t h, const T *r, int len);
static void st_grow(STab *s, int len) {
    STab o = *s;
    s->cap = o.cap ? o.cap * 2 : (1u << 16);
    s->cnt = 0;
    s->h = calloc(s->cap, 8);
    s->rec = malloc(s->cap * len * sizeof(T));
    if (!s->h || !s->rec) { fprintf(stderr, "mémoire\n"); exit(3); }
    for (uint64_t i = 0; i < o.cap; i++)
        if (o.h && o.h[i]) st_insert(s, o.h[i], o.rec + i * len, len);
    free(o.h); free(o.rec);
}
static void st_insert(STab *s, uint64_t h, const T *r, int len) {
    if (2 * (s->cnt + 1) > s->cap) st_grow(s, len);
    uint64_t m = s->cap - 1, i = mix(h) & m;
    while (s->h[i]) {
        if (s->h[i] == h && memcmp(s->rec + i * len, r, len * sizeof(T)) == 0) return;
        i = (i + 1) & m;
    }
    s->h[i] = h; memcpy(s->rec + i * len, r, len * sizeof(T)); s->cnt++;
}

static _Atomic uint64_t next_chunk;
#define CHUNK 256

/* génère les enfants d'un parent ; appelle cb pour chaque porte g nouvelle */
static inline int wires(const T *S, T *W) {
    for (int i = 0; i < n; i++) W[i] = X[i];
    for (int i = 0; i < L; i++) W[n + i] = S[i];
    return n + L;
}
static inline int inW(const T *W, int nw, T g) {
    for (int i = 0; i < nw; i++) if (W[i] == g) return 1;
    return 0;
}

static void *gen_states(void *arg) {
    int tid = (int)(intptr_t)arg;
    STab *st = &tabs[tid];
    T W[16], child[16];
    for (uint64_t p = 0; p < cntP; p++) {
        const T *S = P + p * L;
        uint64_t hS = 0;
        for (int i = 0; i < L; i++) hS += mix(S[i]);
        int nw = wires(S, W);
        for (int a = 0; a < nw; a++) for (int b = a + 1; b < nw; b++)
            for (int ty = 0; ty < 5; ty++) {
                T g = op(ty, W[a], W[b]);
                if (g == 0 || inW(W, nw, g)) continue;
                uint64_t h = hS + mix(g); if (!h) h = 1;
                if ((int)(((unsigned __int128)mix(h ^ 0x9e3779b97f4a7c15ULL) * NT) >> 64) != tid) continue;
                int j = 0, ins = 0;
                for (int i = 0; i < L; i++) {
                    if (!ins && g < S[i]) { child[j++] = g; ins = 1; }
                    child[j++] = S[i];
                }
                if (!ins) child[j++] = g;
                st_insert(st, h, child, L + 1);
                hinsert(g, L + 1);
            }
    }
    return NULL;
}

static int passB;
static void *final_pass(void *arg) {
    (void)arg;
    T W[16];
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
                    if (!passB) { hinsert(g, L + 1); continue; }
                    for (int w = 0; w < nw; w++)
                        for (int t2 = 0; t2 < 5; t2++) {
                            T o = op(t2, g, W[w]);
                            if (o) hinsert(o, L + 2);
                        }
                }
        }
    }
    return NULL;
}

static void run_threads(void *(*f)(void *)) {
    pthread_t th[64];
    for (int i = 0; i < NT; i++) pthread_create(&th[i], NULL, f, (void *)(intptr_t)i);
    for (int i = 0; i < NT; i++) pthread_join(th[i], NULL);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: exact n K log2cap nthreads\n"); return 1; }
    n = atoi(argv[1]); K = atoi(argv[2]); int lc = atoi(argv[3]); NT = atoi(argv[4]);
    if (n < 2 || n > 6 || K < 2) return 1;
    int N2 = 1 << n;
    FULL = (N2 == 64) ? ~0ULL : ((1ULL << N2) - 1);
    for (int i = 0; i < n; i++) {
        X[i] = 0;
        for (int x = 0; x < N2; x++) if (x >> i & 1) X[i] |= 1ULL << x;
    }
    M3 = 0; t3 = 0;
    for (int x = 0; x < N2; x++) if (__builtin_popcount(x) == 3) { M3 |= 1ULL << x; t3++; }

    Hmask = (1ULL << lc) - 1;
    Hkey = calloc(Hmask + 1, 8); Hlev = calloc(Hmask + 1, 1);
    if (!Hkey || !Hlev) { fprintf(stderr, "mémoire H\n"); return 3; }
    for (int i = 0; i < n; i++) hinsert(X[i], 0);

    double t0 = now();
    /* niveau 0 : l'état vide */
    L = 0; cntP = 1; P = malloc(sizeof(T));
    tabs = calloc(NT, sizeof(STab));
    while (L < K - 2) {
        double ta = now();
        memset(tabs, 0, NT * sizeof(STab));
        run_threads(gen_states);
        uint64_t tot = 0;
        for (int i = 0; i < NT; i++) tot += tabs[i].cnt;
        T *Q = malloc((tot ? tot : 1) * (L + 1) * sizeof(T));
        uint64_t q = 0;
        for (int i = 0; i < NT; i++) {
            for (uint64_t s = 0; s < tabs[i].cap; s++)
                if (tabs[i].h[s]) { memcpy(Q + q * (L + 1), tabs[i].rec + s * (L + 1), (L + 1) * sizeof(T)); q++; }
            free(tabs[i].h); free(tabs[i].rec);
        }
        free(P); P = Q; cntP = q; L++;
        fprintf(stderr, "# niveau %d : %llu états (%.1f s)\n", L, (unsigned long long)cntP, now() - ta);
    }
    double ta = now();
    passB = 0; atomic_store(&next_chunk, 0); run_threads(final_pass);
    fprintf(stderr, "# passe A (niveau %d) : %.1f s\n", K - 1, now() - ta);
    ta = now();
    passB = 1; atomic_store(&next_chunk, 0); run_threads(final_pass);
    fprintf(stderr, "# passe B (niveau %d) : %.1f s\n", K, now() - ta);

    /* histogrammes */
    static uint64_t hist[16][65];
    static uint64_t cnt[16];
    memset(hist, 0, sizeof hist); memset(cnt, 0, sizeof cnt);
    for (uint64_t i = 0; i <= Hmask; i++) {
        uint64_t f = Hkey[i];
        if (!f) continue;
        int lv = Hlev[i];
        int c = __builtin_popcountll(f & M3);
        cnt[lv]++; hist[lv][c]++; hist[lv][t3 - c]++;
    }
    printf("{\"n\": %d, \"K\": %d, \"t\": %d, \"secondes\": %.2f, \"niveaux\": [\n", n, K, t3, now() - t0);
    for (int lv = 0; lv <= K; lv++) {
        printf("  {\"k\": %d, \"classes\": %llu, \"hist\": [", lv, (unsigned long long)cnt[lv]);
        for (int c = 0; c <= t3; c++) printf("%s%llu", c ? ", " : "", (unsigned long long)hist[lv][c]);
        printf("]}%s\n", lv < K ? "," : "");
    }
    printf("]}\n");
    return 0;
}
