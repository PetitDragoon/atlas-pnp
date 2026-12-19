/*
 * CYC-0086, test H, expérimentateur 2 : proxy « Q » et mesure de saturation.
 * Écrit de zéro.
 *
 * Proxy Q (marche de Metropolis sur les circuits irredondants, filtre local) :
 *  - État : circuit NON ORDONNÉ de k portes étiquetées (la porte k-1 est la
 *    sortie), chaque porte = un des cinq types normalisés (dix types de B2
 *    modulo la polarité des sorties) et une paire non ordonnée de fils
 *    distincts. Contraintes (« irredondance ») : graphe sans cycle, toutes
 *    les portes dans le cône de la sortie, aucune porte ne calcule 0, une
 *    variable, ou la même fonction (modulo négation) qu'une autre porte.
 *    Les circuits minimaux de taille k sont exactement les circuits
 *    irredondants de taille k qui calculent une fonction de complexité k.
 *  - Mouvement : porte v uniforme, type uniforme, paire uniforme parmi les
 *    fils qui ne descendent pas de v (variables et portes non descendantes,
 *    hors v et la sortie). Les descendants de v ne changent pas quand on
 *    recâble v : la proposition est symétrique. Acceptation si l'état reste
 *    irredondant. Loi stationnaire : uniforme sur les circuits irredondants
 *    étiquetés, donc uniforme sur leurs classes (aucun automorphisme, les
 *    fonctions des portes étant distinctes), au facteur constant 2^(k-1)
 *    des polarités près.
 *  - Filtre : le circuit est soumis à la réduction locale R ; on garde
 *    l'échantillon si R ne le raccourcit pas (taille réduite k' = k).
 *    Loi du proxy au niveau k : loi de F sachant k' = k. Sur les fonctions
 *    de complexité exactement k, elle est proportionnelle à r(F) (loi rho_k) ;
 *    elle est contaminée par les fonctions de complexité < k que R ne
 *    détecte pas.
 *
 * Réduction R (minimum local) : propagation des portes constantes,
 * littérales ou doublons (redirigées vers le fil équivalent), suppression des
 * portes hors du cône, puis élimination d'une porte v si chacun de ses
 * lecteurs u se recalcule par UNE porte à partir de fils existants qui ne
 * descendent pas de u, autres que v (resubstitution) ; on itère.
 *
 * Mode « p1 » (saturation) : programmes aléatoires ordonnés de taille K
 * (types et paires uniformes parmi les fils précédents), réduits par R ;
 * on rapporte la taille réduite k'.
 *
 * Usage :
 *   proxy q  n k nsamples seed nthreads burn thin [tables_prefix]
 *   proxy p1 n K nsamples seed nthreads
 * Sortie JSON sur stdout.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>

#define MAXG 200
#define MAXW (MAXG + 16)
typedef uint64_t T;

static int n, NW, t3, NT;
static T FULLW;                 /* masque du mot (n < 6) */
static T XV[10][16], M3[16];

static inline uint64_t mix(uint64_t x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31; return x;
}
/* générateur xoshiro256** */
typedef struct { uint64_t s[4]; } Rng;
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnext(Rng *r) {
    uint64_t *s = r->s, res = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return res;
}
static inline uint32_t rbelow(Rng *r, uint32_t m) { return (uint32_t)(((rnext(r) >> 32) * (uint64_t)m) >> 32); }
static void rseed(Rng *r, uint64_t seed) { for (int i = 0; i < 4; i++) { seed += 0x9e3779b97f4a7c15ULL; r->s[i] = mix(seed); } }

static inline void opw(int ty, const T *a, const T *b, T *o) {
    for (int w = 0; w < NW; w++) {
        T x = a[w], y = b[w], z;
        switch (ty) {
        case 0: z = x & y; break;
        case 1: z = x & ~y; break;
        case 2: z = ~x & y; break;
        case 3: z = x | y; break;
        default: z = x ^ y;
        }
        o[w] = z & FULLW;
    }
}
static inline int eqw(const T *a, const T *b) { for (int w = 0; w < NW; w++) if (a[w] != b[w]) return 0; return 1; }
static inline int zerow(const T *a) { for (int w = 0; w < NW; w++) if (a[w]) return 0; return 1; }
static inline uint64_t hashw(const T *a) { uint64_t h = 0x51ed27; for (int w = 0; w < NW; w++) h = mix(h ^ a[w]); return h; }

/* ---- circuits ---- */
typedef struct {
    int k;                 /* nombre de portes (vivantes après compactage) */
    int ty[MAXG], a[MAXG], b[MAXG];   /* fils : 0..n-1 variables, n+j porte j */
    int out;               /* porte de sortie */
} Circ;

typedef struct {
    T fn[MAXW][16];
    int order[MAXG];
    int alive[MAXG];
    uint64_t hh[MAXW];
} Work;

/* ordre topologique des portes vivantes (Kahn) ; renvoie le nombre ordonné */
static int topo(const Circ *c, const int *alive, int *order) {
    int indeg[MAXG], cnt = 0, q[MAXG], qh = 0, qt = 0;
    static __thread int readers[MAXG][MAXG], nr[MAXG];
    for (int j = 0; j < c->k; j++) { nr[j] = 0; indeg[j] = 0; }
    for (int j = 0; j < c->k; j++) if (alive[j]) {
        int in[2] = { c->a[j], c->b[j] };
        for (int s = 0; s < 2; s++) if (in[s] >= n) {
            int g = in[s] - n;
            readers[g][nr[g]++] = j; indeg[j]++;
        }
    }
    for (int j = 0; j < c->k; j++) if (alive[j] && indeg[j] == 0) q[qt++] = j;
    while (qh < qt) {
        int j = q[qh++]; order[cnt++] = j;
        for (int r = 0; r < nr[j]; r++) { int u = readers[j][r]; if (alive[u] && --indeg[u] == 0) q[qt++] = u; }
    }
    return cnt;
}
static void eval(const Circ *c, Work *W, const int *order, int cnt) {
    for (int i = 0; i < cnt; i++) {
        int j = order[i];
        opw(c->ty[j], W->fn[c->a[j]], W->fn[c->b[j]], W->fn[n + j]);
    }
}
static void init_inputs(Work *W) { for (int i = 0; i < n; i++) memcpy(W->fn[i], XV[i], sizeof(T) * 16); }

/* descendants de v (portes qui dépendent de v), marqués dans d[] */
static void descend(const Circ *c, const int *alive, int v, char *d) {
    memset(d, 0, c->k);
    d[v] = 1;
    int changed = 1;
    /* propagation simple (k <= 200) : itère dans l'ordre topologique */
    int order[MAXG]; int cnt = topo(c, alive, order);
    (void)changed;
    for (int i = 0; i < cnt; i++) {
        int j = order[i];
        if (j == v) continue;
        int x = c->a[j], y = c->b[j];
        if ((x >= n && d[x - n]) || (y >= n && d[y - n])) d[j] = 1;
    }
}

/* ---- validité (irredondance) ---- */
static int LOOSE = 0;
static int valid(const Circ *c, Work *W) {
    int al[MAXG]; for (int j = 0; j < c->k; j++) al[j] = 1;
    int cnt = topo(c, al, W->order);
    if (cnt != c->k) return 0;
    eval(c, W, W->order, cnt);
    /* cône de la sortie */
    char in[MAXG]; memset(in, 0, c->k); in[c->out] = 1;
    for (int i = cnt - 1; i >= 0; i--) {
        int j = W->order[i]; if (!in[j]) continue;
        if (c->a[j] >= n) in[c->a[j] - n] = 1;
        if (c->b[j] >= n) in[c->b[j] - n] = 1;
    }
    for (int j = 0; j < c->k; j++) if (!in[j]) return 0;
    if (LOOSE) return 1;   /* mode p0 : toutes les portes servent, rien d'autre */
    /* fonctions non nulles, non littérales, distinctes */
    static __thread uint64_t tab[1024]; static __thread int tid_[1024];
    memset(tab, 0, sizeof tab);
    for (int w = 0; w < n + c->k; w++) {
        if (w >= n && zerow(W->fn[w])) return 0;
        uint64_t h = hashw(W->fn[w]) | 1; int i = h & 1023;
        while (tab[i]) {
            if (tab[i] == h && eqw(W->fn[tid_[i]], W->fn[w])) return 0;
            i = (i + 1) & 1023;
        }
        tab[i] = h; tid_[i] = w;
    }
    return 1;
}

/* ---- recherche d'une porte qui calcule f à partir des fils autorisés ---- */
static int find_gate(Work *W, const T *f, const int *A, int m, int *rty, int *ra, int *rb) {
    static __thread uint64_t tab[1024]; static __thread int idx[1024];
    if (m > 400) m = 400;
    memset(tab, 0, sizeof tab);
    for (int i = 0; i < m; i++) {
        uint64_t h = hashw(W->fn[A[i]]) | 1; int s = h & 1023;
        while (tab[s]) s = (s + 1) & 1023;
        tab[s] = h; idx[s] = A[i];
    }
    T tmp[16];
    /* XOR */
    for (int i = 0; i < m; i++) {
        for (int w = 0; w < NW; w++) tmp[w] = W->fn[A[i]][w] ^ f[w];
        uint64_t h = hashw(tmp) | 1; int s = h & 1023;
        while (tab[s]) {
            if (tab[s] == h && idx[s] != A[i] && eqw(W->fn[idx[s]], tmp)) { *rty = 4; *ra = A[i]; *rb = idx[s]; return 1; }
            s = (s + 1) & 1023;
        }
    }
    /* listes : sur-ensembles de f, sous-ensembles de f, disjoints de f */
    int sup[400], sub[400], dis[400], ns = 0, nb = 0, nd = 0;
    for (int i = 0; i < m; i++) {
        const T *x = W->fn[A[i]]; int isup = 1, isub = 1, idis = 1;
        for (int w = 0; w < NW; w++) {
            if (f[w] & ~x[w]) isup = 0;
            if (x[w] & ~f[w]) isub = 0;
            if (x[w] & f[w]) idis = 0;
        }
        if (isup) sup[ns++] = A[i];
        if (isub) sub[nb++] = A[i];
        if (idis) dis[nd++] = A[i];
    }
    for (int i = 0; i < ns; i++) for (int j = i + 1; j < ns; j++) {
        opw(0, W->fn[sup[i]], W->fn[sup[j]], tmp);
        if (eqw(tmp, f)) { *rty = 0; *ra = sup[i]; *rb = sup[j]; return 1; }
    }
    for (int i = 0; i < nb; i++) for (int j = i + 1; j < nb; j++) {
        opw(3, W->fn[sub[i]], W->fn[sub[j]], tmp);
        if (eqw(tmp, f)) { *rty = 3; *ra = sub[i]; *rb = sub[j]; return 1; }
    }
    for (int i = 0; i < ns; i++) for (int j = 0; j < nd; j++) {
        if (sup[i] == dis[j]) continue;
        opw(1, W->fn[sup[i]], W->fn[dis[j]], tmp);
        if (eqw(tmp, f)) { *rty = 1; *ra = sup[i]; *rb = dis[j]; return 1; }
    }
    return 0;
}
/* type qui donne f à partir de (x, y) donnés, ou -1 */
static int retype(Work *W, const T *f, int x, int y) {
    T tmp[16];
    for (int ty = 0; ty < 5; ty++) { opw(ty, W->fn[x], W->fn[y], tmp); if (eqw(tmp, f)) return ty; }
    return -1;
}

/* ---- réduction R ; renvoie la taille réduite (0 si la sortie est un fil) ---- */
#define CONSTW (-2)
static int cone_size(Circ *c, int *alive, int prune) {
    int order[MAXG]; int cnt = topo(c, alive, order);
    char inc[MAXG]; memset(inc, 0, c->k); inc[c->out] = 1;
    for (int i = cnt - 1; i >= 0; i--) {
        int j = order[i]; if (!inc[j]) continue;
        if (c->a[j] >= n) inc[c->a[j] - n] = 1;
        if (c->b[j] >= n) inc[c->b[j] - n] = 1;
    }
    int kk = 0, ch = 0;
    for (int j = 0; j < c->k; j++) if (alive[j]) { if (inc[j]) kk++; else if (prune) { alive[j] = 0; ch = 1; } }
    return prune ? ch : kk;
}
static int reduce(Circ *c0, Work *W) {
    Circ c = *c0;
    int alive[MAXG]; for (int j = 0; j < c.k; j++) alive[j] = 1;
    int rep[MAXW];
    static __thread uint64_t tab[1024]; static __thread int tw[1024];
    for (int iter = 0; iter < 100000; iter++) {
        int order[MAXG]; int cnt = topo(&c, alive, order);
        eval(&c, W, order, cnt);
        /* 1. représentants : constante, ou premier fil (variable, porte antérieure) de même fonction normalisée */
        memset(tab, 0, sizeof tab);
        for (int w = 0; w < n; w++) {
            uint64_t h = hashw(W->fn[w]) | 1; int s = h & 1023;
            while (tab[s]) s = (s + 1) & 1023;
            tab[s] = h; tw[s] = w; rep[w] = w;
        }
        int changed = 0;
        for (int i = 0; i < cnt; i++) {
            int j = order[i], w = n + j;
            if (zerow(W->fn[w])) { rep[w] = CONSTW; continue; }
            uint64_t h = hashw(W->fn[w]) | 1; int s = h & 1023, found = -1;
            while (tab[s]) { if (tab[s] == h && eqw(W->fn[tw[s]], W->fn[w])) { found = tw[s]; break; } s = (s + 1) & 1023; }
            if (found >= 0) rep[w] = found; else { tab[s] = h; tw[s] = w; rep[w] = w; }
        }
        int ow = n + c.out;
        if (rep[ow] != ow) {
            if (rep[ow] == CONSTW || rep[ow] < n) { *c0 = c; return 0; }
            c.out = rep[ow] - n; changed = 1;
        }
        /* les portes gardées lisent les représentants (même fonction normalisée : type inchangé) */
        for (int i = 0; i < cnt; i++) {
            int j = order[i]; if (rep[n + j] != n + j) continue;
            int rx = rep[c.a[j]], ry = rep[c.b[j]];
            if (rx == CONSTW || ry == CONSTW || rx == ry) { fprintf(stderr, "incohérence R\n"); exit(5); }
            if (rx != c.a[j] || ry != c.b[j]) { c.a[j] = rx; c.b[j] = ry; changed = 1; }
        }
        for (int i = 0; i < cnt; i++) { int j = order[i]; if (rep[n + j] != n + j) { alive[j] = 0; changed = 1; } }
        /* 2. cône de la sortie */
        if (cone_size(&c, alive, 1)) changed = 1;
        if (changed) continue;
        /* 3. resubstitution : élimine v si chacun de ses lecteurs se recalcule sans v */
        int done = 0;
        for (int vi = 0; vi < cnt && !done; vi++) {
            int v = order[vi]; if (v == c.out || !alive[v]) continue;
            Circ save = c; int ok = 1;
            int rds[MAXG], nrd = 0;
            for (int j = 0; j < c.k; j++) if (alive[j] && (c.a[j] == n + v || c.b[j] == n + v)) rds[nrd++] = j;
            for (int r = 0; r < nrd && ok; r++) {
                int u = rds[r];
                char d[MAXG]; descend(&c, alive, u, d);
                int A[MAXW], m = 0;
                for (int i = 0; i < n; i++) A[m++] = i;
                for (int j = 0; j < c.k; j++) if (alive[j] && !d[j] && j != v) A[m++] = n + j;
                int ty, x, y;
                if (find_gate(W, W->fn[n + u], A, m, &ty, &x, &y)) { c.ty[u] = ty; c.a[u] = x; c.b[u] = y; }
                else ok = 0;
            }
            if (ok) { alive[v] = 0; done = 1; } else c = save;
        }
        if (!done) break;
    }
    int kk = cone_size(&c, alive, 0);
    *c0 = c;
    return kk;
}

/* ---- tables exactes (n <= 6) : représentants canoniques sous S_n ---- */
static uint64_t *TB[16]; static uint64_t TN[16]; static int TK = -1;
static int swp[800], NPERM; static T swm[8]; static int swd[8];
static inline T tswap(T f, int i) { T m = swm[i]; int d = swd[i]; return (f & ~(m | (m << d))) | ((f & m) << d) | ((f >> d) & m); }
static void init_perm(void) {
    int N2 = 1 << n;
    for (int i = 0; i + 1 < n; i++) { swm[i] = 0; swd[i] = (1 << (i + 1)) - (1 << i);
        for (int x = 0; x < N2; x++) if ((x >> i & 1) && !(x >> (i + 1) & 1)) swm[i] |= 1ULL << x; }
    int perm[8], dir[8]; NPERM = 1;
    for (int i = 0; i < n; i++) { perm[i] = i; dir[i] = -1; NPERM *= i + 1; }
    for (int s = 0; s < NPERM - 1; s++) {
        int mi = -1;
        for (int i = 0; i < n; i++) { int j = i + dir[perm[i]]; if (j >= 0 && j < n && perm[j] < perm[i] && (mi < 0 || perm[i] > perm[mi])) mi = i; }
        int j = mi + dir[perm[mi]], v = perm[mi]; perm[mi] = perm[j]; perm[j] = v; swp[s] = mi < j ? mi : j;
        for (int i = 0; i < n; i++) if (perm[i] > v) dir[perm[i]] = -dir[perm[i]];
    }
}
static int exactC(T f) {
    T cur = f, best = f;
    for (int p = 0; p < NPERM - 1; p++) { cur = tswap(cur, swp[p]); if (cur < best) best = cur; }
    for (int lv = 0; lv <= TK; lv++) {
        int64_t lo = 0, hi = (int64_t)TN[lv] - 1;
        while (lo <= hi) { int64_t mid = (lo + hi) / 2; if (TB[lv][mid] == best) return lv; if (TB[lv][mid] < best) lo = mid + 1; else hi = mid - 1; }
    }
    return 99; /* complexité > TK */
}

/* ---- échantillonnage ---- */
static char mode[8];
static int K, NS, BURN, THIN; static uint64_t SEED;
typedef struct {
    uint64_t hall[1100], hirr[1100], hex[1100], hirr_ex[1100];
    uint64_t nall, nirr, nex, acc, prop, nR;
    double sumkp;
    uint64_t kp[MAXG + 1];
    uint64_t Cirr[100];     /* complexité exacte des échantillons gardés (n <= 6) */
} Acc;
static Acc acc[64];

/* ---- réécriture exacte de fenêtres à au plus 4 feuilles (filtre W4) ---- */
static int8_t C4[65536];
static int C4ok = 0;
static void build_C4(const char *prefix) {
    uint64_t *R[16]; uint64_t RN[16]; int RK = -1;
    for (int lv = 0; lv < 16; lv++) {
        char nm[512]; snprintf(nm, sizeof nm, "%s_%d.bin", prefix, lv);
        FILE *f = fopen(nm, "rb"); if (!f) break;
        fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
        R[lv] = malloc(sz + 8); RN[lv] = fread(R[lv], 8, sz / 8, f); fclose(f); RK = lv;
    }
    if (RK < 7) { fprintf(stderr, "table n4 incomplète\n"); exit(6); }
    int perms[24][4], np = 0;
    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) for (int c = 0; c < 4; c++) for (int d = 0; d < 4; d++)
        if (a != b && a != c && a != d && b != c && b != d && c != d) { perms[np][0] = a; perms[np][1] = b; perms[np][2] = c; perms[np][3] = d; np++; }
    for (int f = 0; f < 65536; f++) {
        int g = (f & 1) ? (~f & 0xFFFF) : f;
        if (g == 0) { C4[f] = 0; continue; }
        int best = 1 << 20;
        for (int p = 0; p < 24; p++) {
            int h = 0;
            for (int x = 0; x < 16; x++) if (g >> x & 1) {
                int y = 0; for (int i = 0; i < 4; i++) if (x >> i & 1) y |= 1 << perms[p][i];
                h |= 1 << y;
            }
            if (h < best) best = h;
        }
        int lvf = -1;
        for (int lv = 0; lv <= RK && lvf < 0; lv++) for (uint64_t i = 0; i < RN[lv]; i++) if ((int)R[lv][i] == best) { lvf = lv; break; }
        if (lvf < 0) { fprintf(stderr, "fonction à 4 variables absente : %x\n", best); exit(6); }
        C4[f] = lvf;
    }
    C4ok = 1;
}
#define MAXC 40
typedef struct { int m; int l[4]; } Cut;
/* renvoie 1 si une fenêtre (racine u, coupe <= 4 feuilles) se recalcule avec moins de portes que son cône libre */
static int w4_reducible(const Circ *c, Work *W) {
    static __thread Cut cuts[MAXW][MAXC]; static __thread int nc[MAXW];
    int al[MAXG]; for (int j = 0; j < c->k; j++) al[j] = 1;
    int order[MAXG]; int cnt = topo(c, al, order);
    int refc[MAXG]; memset(refc, 0, sizeof(int) * c->k);
    for (int j = 0; j < c->k; j++) { if (c->a[j] >= n) refc[c->a[j] - n]++; if (c->b[j] >= n) refc[c->b[j] - n]++; }
    refc[c->out]++;
    for (int i = 0; i < n; i++) { nc[i] = 1; cuts[i][0].m = 1; cuts[i][0].l[0] = i; }
    for (int oi = 0; oi < cnt; oi++) {
        int u = order[oi], w = n + u, x = c->a[u], y = c->b[u];
        nc[w] = 0;
        for (int p = 0; p < nc[x] && nc[w] < MAXC - 1; p++) for (int q = 0; q < nc[y] && nc[w] < MAXC - 1; q++) {
            Cut z; z.m = 0; const Cut *A = &cuts[x][p], *B = &cuts[y][q];
            int i = 0, j = 0, bad = 0;
            while ((i < A->m || j < B->m) && !bad) {
                int v;
                if (j >= B->m || (i < A->m && A->l[i] < B->l[j])) v = A->l[i++];
                else if (i >= A->m || B->l[j] < A->l[i]) v = B->l[j++];
                else { v = A->l[i]; i++; j++; }
                if (z.m == 4) bad = 1; else z.l[z.m++] = v;
            }
            if (bad) continue;
            int dup = 0;
            for (int r = 0; r < nc[w] && !dup; r++) if (cuts[w][r].m == z.m && !memcmp(cuts[w][r].l, z.l, sizeof(int) * z.m)) dup = 1;
            if (dup) continue;
            cuts[w][nc[w]++] = z;
            /* fenêtre : portes entre les feuilles et u */
            int win[MAXG], nw = 0; char inw[MAXW]; memset(inw, 0, n + c->k);
            char isleaf[MAXW]; memset(isleaf, 0, n + c->k);
            for (int r = 0; r < z.m; r++) isleaf[z.l[r]] = 1;
            int st[MAXG], sp = 0; st[sp++] = u; inw[w] = 1;
            while (sp) {
                int g = st[--sp]; win[nw++] = g;
                int in2[2] = { c->a[g], c->b[g] };
                for (int s2 = 0; s2 < 2; s2++) { int ww = in2[s2]; if (isleaf[ww] || inw[ww]) continue;
                    if (ww < n) { nw = -1; break; } inw[ww] = 1; st[sp++] = ww - n; }
                if (nw < 0) break;
            }
            if (nw < 0) continue;
            /* simulation locale sur 16 points */
            uint16_t val[MAXW];
            static const uint16_t VP[4] = { 0xAAAA, 0xCCCC, 0xF0F0, 0xFF00 };
            for (int r = 0; r < z.m; r++) val[z.l[r]] = VP[r];
            for (int oj = 0; oj < cnt; oj++) {
                int g = order[oj]; if (!inw[n + g]) continue;
                uint16_t A1 = val[c->a[g]], B1 = val[c->b[g]], o;
                switch (c->ty[g]) { case 0: o = A1 & B1; break; case 1: o = A1 & ~B1; break; case 2: o = ~A1 & B1; break; case 3: o = A1 | B1; break; default: o = A1 ^ B1; }
                val[n + g] = o;
            }
            int cost = C4[val[w]];
            if (cost >= nw) continue;   /* borne grossière : le cône libre est inclus dans la fenêtre */
            /* cône libre (MFFC) de u dans la fenêtre */
            int rc[MAXG]; memcpy(rc, refc, sizeof(int) * c->k);
            int ff = 0, st2[MAXG], sp2 = 0; st2[sp2++] = u;
            while (sp2) {
                int g = st2[--sp2]; ff++;
                int in2[2] = { c->a[g], c->b[g] };
                for (int s2 = 0; s2 < 2; s2++) { int ww = in2[s2]; if (ww < n || isleaf[ww]) continue;
                    if (--rc[ww - n] == 0) st2[sp2++] = ww - n; }
            }
            if (cost < ff) return 1;
        }
        if (nc[w] < MAXC) { cuts[w][nc[w]].m = 1; cuts[w][nc[w]].l[0] = w; nc[w]++; }
    }
    return 0;
}

static int popc3(const T *f) { int c = 0; for (int w = 0; w < NW; w++) c += __builtin_popcountll(f[w] & M3[w]); return c; }

static void init_chain(Circ *c, Work *W, Rng *r) {
    for (;;) {
        c->k = K; c->out = K - 1;
        for (int j = 0; j < K; j++) {
            int tries = 0;
            for (;;) {
                int x, y;
                if (j == 0) { x = rbelow(r, n); do y = rbelow(r, n); while (y == x); }
                else { x = n + j - 1; do y = rbelow(r, n + j - 1); while (y == x); }
                c->ty[j] = rbelow(r, 5); c->a[j] = x < y ? x : y; c->b[j] = x < y ? y : x;
                if (x > y && c->ty[j] == 1) c->ty[j] = 2; else if (x > y && c->ty[j] == 2) c->ty[j] = 1;
                opw(c->ty[j], W->fn[c->a[j]], W->fn[c->b[j]], W->fn[n + j]);
                int bad = LOOSE ? 0 : zerow(W->fn[n + j]);
                for (int w = 0; w < n + j && !bad && !LOOSE; w++) if (eqw(W->fn[w], W->fn[n + j])) bad = 1;
                if (!bad) break;
                if (++tries > 10000) break;
            }
        }
        if (valid(c, W)) return;
    }
}
static void move(Circ *c, Work *W, Rng *r, Acc *A) {
    int v = rbelow(r, c->k);
    int al[MAXG]; for (int j = 0; j < c->k; j++) al[j] = 1;
    char d[MAXG]; descend(c, al, v, d);
    int cand[MAXW], m = 0;
    for (int i = 0; i < n; i++) cand[m++] = i;
    for (int j = 0; j < c->k; j++) if (!d[j] && j != c->out) cand[m++] = n + j;
    if (m < 2) return;
    int i1 = rbelow(r, m), i2; do i2 = rbelow(r, m); while (i2 == i1);
    int x = cand[i1], y = cand[i2]; if (x > y) { int t = x; x = y; y = t; }
    int ty = rbelow(r, 5);
    int oty = c->ty[v], oa = c->a[v], ob = c->b[v];
    c->ty[v] = ty; c->a[v] = x; c->b[v] = y;
    A->prop++;
    if (valid(c, W)) A->acc++;
    else { c->ty[v] = oty; c->a[v] = oa; c->b[v] = ob; }
}
static void *qworker(void *arg) {
    int tid = (int)(intptr_t)arg;
    Acc *A = &acc[tid]; memset(A, 0, sizeof *A);
    Rng r; rseed(&r, SEED * 1000003ULL + tid);
    Work *W = malloc(sizeof(Work)); init_inputs(W);
    Circ c; init_chain(&c, W, &r);
    int ns = NS / NT + (tid < NS % NT);
    for (int s = 0; s < BURN * c.k; s++) move(&c, W, &r, A);
    for (int s = 0; s < ns; s++) {
        for (int t = 0; t < THIN * c.k; t++) move(&c, W, &r, A);
        valid(&c, W);  /* recalcule les fonctions */
        T F[16]; memcpy(F, W->fn[n + c.out], sizeof F);
        int cc = popc3(F);
        A->hall[cc]++; A->nall++;
        Circ cr = c; int kp = reduce(&cr, W);
        A->sumkp += kp; A->kp[kp]++;
        int Cx = (TK >= 0) ? exactC(F[0]) : -1;
        int keep = (kp == c.k) && !(C4ok && w4_reducible(&c, W));
        if (kp == c.k) A->nR++;
        if (keep) {
            A->hirr[cc]++; A->nirr++;
            if (TK >= 0) { A->Cirr[Cx < 99 ? Cx : 99]++; }
        }
        if (TK >= 0 && Cx == c.k) { A->hex[cc]++; A->nex++; }
    }
    free(W);
    return NULL;
}
static void *p1worker(void *arg) {
    int tid = (int)(intptr_t)arg;
    Acc *A = &acc[tid]; memset(A, 0, sizeof *A);
    Rng r; rseed(&r, SEED * 1000003ULL + tid + 77);
    Work *W = malloc(sizeof(Work)); init_inputs(W);
    int ns = NS / NT + (tid < NS % NT);
    for (int s = 0; s < ns; s++) {
        Circ c; c.k = K; c.out = K - 1;
        for (int j = 0; j < K; j++) {
            int m = n + j, x = rbelow(&r, m), y; do y = rbelow(&r, m); while (y == x);
            c.ty[j] = rbelow(&r, 5); c.a[j] = x < y ? x : y; c.b[j] = x < y ? y : x;
        }
        int al[MAXG]; for (int j = 0; j < K; j++) al[j] = 1;
        int order[MAXG]; int cnt = topo(&c, al, order); eval(&c, W, order, cnt);
        T F[16]; memcpy(F, W->fn[n + c.out], sizeof F);
        int kp = reduce(&c, W);
        A->sumkp += kp; A->kp[kp]++; A->nall++;
        int cc = popc3(F); A->hall[cc]++;
        if (TK >= 0) { int Cx = exactC(F[0]); A->Cirr[Cx < 99 ? Cx : 99]++; }
    }
    free(W);
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: proxy q|p1 n k nsamples seed nthreads [burn thin [tables]]\n"); return 1; }
    strncpy(mode, argv[1], 7);
    if (!strcmp(mode, "p0")) LOOSE = 1;
    n = atoi(argv[2]); K = atoi(argv[3]); NS = atoi(argv[4]); SEED = strtoull(argv[5], 0, 10); NT = atoi(argv[6]);
    BURN = argc > 7 ? atoi(argv[7]) : 0; THIN = argc > 8 ? atoi(argv[8]) : 1;
    const char *tp = argc > 9 ? argv[9] : NULL;
    if (argc > 10) build_C4(argv[10]);
    if (n < 3 || n > 10 || K < 1 || K > MAXG - 1) return 1;
    int N2 = 1 << n; NW = N2 >= 64 ? N2 / 64 : 1;
    FULLW = N2 >= 64 ? ~0ULL : ((1ULL << N2) - 1);
    memset(XV, 0, sizeof XV); memset(M3, 0, sizeof M3); t3 = 0;
    for (int x = 0; x < N2; x++) {
        for (int i = 0; i < n; i++) if (x >> i & 1) XV[i][x >> 6] |= 1ULL << (x & 63);
        if (__builtin_popcount(x) == 3) { M3[x >> 6] |= 1ULL << (x & 63); t3++; }
    }
    if (tp && n <= 6) {
        init_perm();
        for (int lv = 0; lv < 16; lv++) {
            char nm[512]; snprintf(nm, sizeof nm, "%s_%d.bin", tp, lv);
            FILE *f = fopen(nm, "rb"); if (!f) break;
            fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
            TB[lv] = malloc(sz + 8); TN[lv] = fread(TB[lv], 8, sz / 8, f); fclose(f); TK = lv;
        }
    }
    struct timespec t0, t1; clock_gettime(CLOCK_MONOTONIC, &t0);
    pthread_t th[64];
    for (int i = 0; i < NT; i++) pthread_create(&th[i], NULL, strcmp(mode, "p1") ? qworker : p1worker, (void *)(intptr_t)i);
    for (int i = 0; i < NT; i++) pthread_join(th[i], NULL);
    clock_gettime(CLOCK_MONOTONIC, &t1);
    Acc S; memset(&S, 0, sizeof S);
    for (int i = 0; i < NT; i++) {
        for (int c = 0; c <= t3; c++) { S.hall[c] += acc[i].hall[c]; S.hirr[c] += acc[i].hirr[c]; S.hex[c] += acc[i].hex[c]; }
        S.nall += acc[i].nall; S.nR += acc[i].nR; S.nirr += acc[i].nirr; S.nex += acc[i].nex; S.acc += acc[i].acc; S.prop += acc[i].prop;
        S.sumkp += acc[i].sumkp; for (int j = 0; j <= MAXG; j++) S.kp[j] += acc[i].kp[j];
        for (int j = 0; j < 100; j++) S.Cirr[j] += acc[i].Cirr[j];
    }
    printf("{\"mode\": \"%s\", \"n\": %d, \"k\": %d, \"t\": %d, \"seed\": %llu, \"threads\": %d, \"burn\": %d, \"thin\": %d, \"secondes\": %.2f,\n",
           mode, n, K, t3, (unsigned long long)SEED, NT, BURN, THIN, (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
    printf(" \"n_tous\": %llu, \"n_irr_R\": %llu, \"n_irr\": %llu, \"n_exact\": %llu, \"acceptation\": %.4f, \"kprime_moy\": %.4f,\n",
           (unsigned long long)S.nall, (unsigned long long)S.nR, (unsigned long long)S.nirr, (unsigned long long)S.nex, S.prop ? (double)S.acc / S.prop : 0.0, S.nall ? S.sumkp / S.nall : 0.0);
#define PH(name, h) do { printf(" \"%s\": [", name); for (int c = 0; c <= t3; c++) printf("%s%llu", c ? ", " : "", (unsigned long long)h[c]); printf("],\n"); } while (0)
    PH("hist_tous", S.hall); PH("hist_irr", S.hirr); PH("hist_exact", S.hex);
    printf(" \"kprime\": {"); { int first = 1; for (int j = 0; j <= MAXG; j++) if (S.kp[j]) { printf("%s\"%d\": %llu", first ? "" : ", ", j, (unsigned long long)S.kp[j]); first = 0; } } printf("},\n");
    printf(" \"par_fil\": [");
    for (int i = 0; i < NT; i++) {
        uint64_t a1 = 0, nz = 0; for (int c = 0; c <= t3; c++) { int d2 = abs(2 * c - t3); if (5 * d2 >= t3) a1 += acc[i].hirr[c]; nz += acc[i].hirr[c]; }
        uint64_t e1 = 0, ne = 0; for (int c = 0; c <= t3; c++) { int d2 = abs(2 * c - t3); if (5 * d2 >= t3) e1 += acc[i].hex[c]; ne += acc[i].hex[c]; }
        printf("%s[%llu, %llu, %llu, %llu]", i ? ", " : "", (unsigned long long)nz, (unsigned long long)a1, (unsigned long long)ne, (unsigned long long)e1);
    }
    printf("],\n");
    printf(" \"C_exact_gardes\": {"); { int first = 1; for (int j = 0; j < 100; j++) if (S.Cirr[j]) { printf("%s\"%d\": %llu", first ? "" : ", ", j, (unsigned long long)S.Cirr[j]); first = 0; } } printf("}}\n");
    return 0;
}
