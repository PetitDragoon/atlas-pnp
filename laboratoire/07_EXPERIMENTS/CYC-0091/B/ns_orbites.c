/* CYC-0091, explorateur B : degré du Nullstellensatz (codage booléen figé de l'énoncé)
 * pour G_{k,r} = M_r(C_{2k+1}) sur F_p, par le système dual réduit aux orbites.
 *
 * Même principe que laboratoire/07_EXPERIMENTS/CYC-0087/B/ns_orbites.py (relu, non modifié),
 * réécrit en C pour aller plus loin :
 *   une réfutation de degré d existe ssi aucune forme lambda sur les colorations partielles
 *   PROPRES d'au plus d sommets ne vérifie lambda(vide) = 1 et
 *       lambda(alpha) = somme_a lambda(alpha + {v=a})   (|alpha| <= d-1, v hors du domaine),
 *   les extensions impropres valant 0.
 * On se restreint aux lambda invariantes par un groupe H d'automorphismes (sommets x couleurs).
 *   - Si |H| est premier à p (mode par défaut), « pas de lambda invariante » équivaut à « pas de
 *     lambda » (moyenne sur H) : le programme décide alors exactement d_NS sur F_p.
 *   - Avec l'option plein (H = diédral x S3 quel que soit p), une lambda trouvée reste un design
 *     valide (minorant certain), mais « pas de lambda invariante » ne conclut rien.
 * Élimination de Gauss creuse modulo p, pivot = plus grande colonne (comme B au cycle 87).
 * Si aucune réfutation n'est trouvée au degré dmax, le programme construit un design explicite
 * (variables libres à 0) et REVÉRIFIE toutes les équations : c'est le certificat du minorant.
 *
 * Usage : ns_orbites k r p dmax [plein|premier|sommets] [plafond_secondes] [fichier_design]
 *   sommets : diédral plein et couleurs {id, (1 2)} (utile pour p = 3 : minorant seulement).
 * Compilation : cc -O2 -o ns_orbites ns_orbites.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64;
typedef uint32_t u32;

static int K, R, n, N, P, DMAX;
static int adjm[64][64];
static u64 adjmask[64];
#define MAXG 1024
static int NG;
static int NGV = 0, fastS3 = 0; static unsigned char tbv[MAXG][192]; /* sommets seuls */
static unsigned char tb[MAXG][192]; /* image de l'octet v*3+a par l'élément h */

static double t0;
static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }

static int idx(int v, int i) { v %= n; if (v < 0) v += n; return i * n + v; }

static u64 powmod(u64 a, u64 e) { u64 r = 1; a %= P; while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }

/* ---------- graphe et groupe ---------- */
static void build_graph(void) {
    n = 2 * K + 1; N = n * (R + 1) + 1;
    if (N > 64) { fprintf(stderr, "N > 64\n"); exit(1); }
    int z = N - 1;
    memset(adjm, 0, sizeof adjm);
#define ADD(a, b) do { adjm[a][b] = adjm[b][a] = 1; } while (0)
    for (int v = 0; v < n; v++) {
        ADD(idx(v, 0), idx(v + 1, 0));
        for (int i = 0; i < R; i++) { ADD(idx(v, i), idx(v + 1, i + 1)); ADD(idx(v + 1, i), idx(v, i + 1)); }
        ADD(z, idx(v, R));
    }
    for (int a = 0; a < N; a++) { adjmask[a] = 0; for (int b = 0; b < N; b++) if (adjm[a][b]) adjmask[a] |= 1ULL << b; }
}

static int mode_sommets = 0; /* diédral plein, couleurs {id, (1 2)} : pour p = 3, minorants seulement */
static void build_group(int plein) {
    /* sommets : rotations par multiples de s (s = partie p-primaire de n en mode premier), réflexion si p != 2 */
    int s = 1;
    if (!plein && !mode_sommets) { int m = n; while (P > 1 && m % P == 0) { m /= P; s *= P; } }
    int use_ref = plein || (P != 2);
    int colgrp[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    int cols[6], nc = 0;
    if (mode_sommets) { cols[nc++] = 0; cols[nc++] = 1; }
    else if (plein || P > 3) { for (int i = 0; i < 6; i++) cols[nc++] = i; }
    else if (P == 3) { cols[nc++] = 0; cols[nc++] = 1; }            /* {id, (1 2)} */
    else if (P == 2) { cols[nc++] = 0; cols[nc++] = 3; cols[nc++] = 4; } /* 3-cycles */
    NG = 0;
    int z = N - 1;
    for (int t = 0; t < n; t += s)
        for (int f = 0; f < (use_ref ? 2 : 1); f++)
            for (int c = 0; c < nc; c++) {
                int g[64];
                for (int i = 0; i <= R; i++) for (int v = 0; v < n; v++) {
                    int w = f ? (-v + t) : (v + t);
                    g[idx(v, i)] = idx(w, i);
                }
                g[z] = z;
                /* contrôle : automorphisme */
                for (int a = 0; a < N; a++) for (int b = 0; b < N; b++)
                    if (adjm[a][b] != adjm[g[a]][g[b]]) { fprintf(stderr, "pas un automorphisme\n"); exit(1); }
                for (int v = 0; v < N; v++) for (int a = 0; a < 3; a++)
                    tb[NG][v * 3 + a] = (unsigned char)(g[v] * 3 + colgrp[cols[c]][a]);
                NG++;
                if (c == 0) { for (int v = 0; v < N; v++) for (int a = 0; a < 3; a++) tbv[NGV][v * 3 + a] = (unsigned char)(g[v] * 3 + a); NGV++; }
            }
}

/* ---------- colorations partielles : tableaux triés d'octets v*3+a ---------- */
static inline u64 pack(const unsigned char *b, int m) {
    u64 k = (u64)m << 56;
    for (int i = 0; i < m; i++) k |= (u64)b[i] << (8 * (6 - i));
    return k;
}
static inline void unpack(u64 k, unsigned char *b, int *m) {
    *m = (int)(k >> 56);
    for (int i = 0; i < *m; i++) b[i] = (unsigned char)(k >> (8 * (6 - i)));
}
static inline u64 canon_s3(const unsigned char *b, int m) {
    /* groupe = (sommets) x S3 : après tri par sommet, le minimum sur S3 renomme les couleurs
       par ordre de première apparition (les octets se comparent d'abord par sommet). */
    u64 best = ~0ULL;
    unsigned char t[8];
    for (int h = 0; h < NGV; h++) {
        for (int i = 0; i < m; i++) {
            unsigned char x = tbv[h][b[i]]; int j = i;
            while (j > 0 && t[j - 1] > x) { t[j] = t[j - 1]; j--; }
            t[j] = x;
        }
        int ren[3] = {-1, -1, -1}, nx = 0;
        for (int i = 0; i < m; i++) { int a = t[i] % 3; if (ren[a] < 0) ren[a] = nx++; t[i] = (unsigned char)(t[i] - a + ren[a]); }
        u64 k = pack(t, m);
        if (k < best) best = k;
    }
    return best;
}
static inline u64 canon(const unsigned char *b, int m) {
    if (fastS3) return canon_s3(b, m);
    u64 best = ~0ULL;
    unsigned char t[8];
    for (int h = 0; h < NG; h++) {
        for (int i = 0; i < m; i++) {
            unsigned char x = tb[h][b[i]]; int j = i;
            while (j > 0 && t[j - 1] > x) { t[j] = t[j - 1]; j--; }
            t[j] = x;
        }
        u64 k = pack(t, m);
        if (k < best) best = k;
    }
    return best;
}

/* ---------- table de hachage clé -> identifiant ---------- */
static u64 *hkeys; static u32 *hvals; static u64 hcap, hcount;
static u64 *orb; static u64 norb, orbcap; /* clés dans l'ordre des identifiants */
static inline u64 hmix(u64 x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static void hinsert_raw(u64 k, u32 v) {
    u64 i = hmix(k) & (hcap - 1);
    while (hkeys[i] != 0) i = (i + 1) & (hcap - 1);
    hkeys[i] = k; hvals[i] = v;
}
static void hgrow(void) {
    u64 oc = hcap; u64 *ok = hkeys; u32 *ov = hvals;
    hcap *= 2; hkeys = calloc(hcap, 8); hvals = malloc(hcap * 4);
    if (!hkeys || !hvals) { fprintf(stderr, "mémoire (hachage)\n"); exit(2); }
    for (u64 i = 0; i < oc; i++) if (ok[i]) hinsert_raw(ok[i], ov[i]);
    free(ok); free(ov);
}
/* la clé 0 est réservée : la coloration vide a la clé 0 et l'identifiant 0, traitée à part */
static u32 lookup_or_add(u64 k) {
    if (k == 0) return 0;
    u64 i = hmix(k) & (hcap - 1);
    while (hkeys[i] != 0) { if (hkeys[i] == k) return hvals[i]; i = (i + 1) & (hcap - 1); }
    if (norb >= orbcap) { orbcap *= 2; orb = realloc(orb, orbcap * 8); if (!orb) { fprintf(stderr, "mémoire\n"); exit(2); } }
    u32 id = (u32)norb; orb[norb++] = k;
    hkeys[i] = k; hvals[i] = id; hcount++;
    if (hcount * 2 > hcap) hgrow();
    return id;
}
static long long hfind(u64 k) {
    if (k == 0) return 0;
    u64 i = hmix(k) & (hcap - 1);
    while (hkeys[i] != 0) { if (hkeys[i] == k) return hvals[i]; i = (i + 1) & (hcap - 1); }
    return -1;
}

/* ---------- élimination creuse ---------- */
typedef struct { u32 c, v; } ent;
static ent *arena; static u64 arlen, arcap;
static u64 *pvoff; static u32 *pvlen; static unsigned char *haspv;
static u32 *acc; static u32 *mark; static u32 stamp = 1;
static u32 *heap; static u64 hn, hcapx;
static u64 colcap;
static u64 rank_ = 0;

static void ensure_cols(u64 need) {
    if (need <= colcap) return;
    u64 nc = colcap; while (nc < need) nc *= 2;
    pvoff = realloc(pvoff, nc * 8); pvlen = realloc(pvlen, nc * 4);
    haspv = realloc(haspv, nc); acc = realloc(acc, nc * 4); mark = realloc(mark, nc * 4);
    if (!pvoff || !pvlen || !haspv || !acc || !mark) { fprintf(stderr, "mémoire (colonnes)\n"); exit(2); }
    memset(haspv + colcap, 0, nc - colcap); memset(acc + colcap, 0, (nc - colcap) * 4); memset(mark + colcap, 0, (nc - colcap) * 4);
    colcap = nc;
}
static inline void hpush(u32 c) {
    if (hn >= hcapx) { hcapx *= 2; heap = realloc(heap, hcapx * 4); }
    u64 i = hn++;
    while (i > 0) { u64 pa = (i - 1) / 2; if (heap[pa] >= c) break; heap[i] = heap[pa]; i = pa; }
    heap[i] = c;
}
static inline u32 hpop(void) {
    u32 top = heap[0]; u32 x = heap[--hn]; u64 i = 0;
    for (;;) { u64 l = 2 * i + 1; if (l >= hn) break; u64 rr = l + 1; u64 m = (rr < hn && heap[rr] > heap[l]) ? rr : l; if (heap[m] <= x) break; heap[i] = heap[m]; i = m; }
    if (hn) heap[i] = x;
    return top;
}
static inline void addacc(u32 c, u32 v) {
    if (mark[c] != stamp) { mark[c] = stamp; acc[c] = v; hpush(c); }
    else { acc[c] = (u32)(((u64)acc[c] + v) % P); }
}
/* réduit la ligne présente dans l'accumulateur ; renvoie 1 si nouveau pivot */
static int reduce_acc(void) {
    int res = 0;
    while (hn) {
        u32 c = hpop();
        if (mark[c] != stamp) continue; /* déjà traité (doublon impossible ici, sécurité) */
        u32 x = acc[c]; mark[c] = 0;
        if (x == 0) continue;
        if (haspv[c]) {
            u64 f = P - x; ent *pr = arena + pvoff[c]; u32 L = pvlen[c];
            for (u32 j = 0; j < L; j++) {
                u32 cc = pr[j].c; u32 val = (u32)(f * pr[j].v % P);
                if (mark[cc] != stamp) { mark[cc] = stamp; acc[cc] = val; hpush(cc); }
                else acc[cc] = (u32)(((u64)acc[cc] + val) % P);
            }
        } else {
            /* nouveau pivot en c */
            u64 inv = powmod(x, P - 2);
            u64 start = arlen;
            while (hn) {
                u32 cc = hpop();
                if (mark[cc] != stamp) continue;
                u32 y = acc[cc]; mark[cc] = 0;
                if (y == 0) continue;
                if (arlen >= arcap) { arcap *= 2; arena = realloc(arena, arcap * sizeof(ent)); if (!arena) { fprintf(stderr, "mémoire (arène)\n"); exit(2); } }
                arena[arlen].c = cc; arena[arlen].v = (u32)(y * inv % P); arlen++;
            }
            haspv[c] = 1; pvoff[c] = start; pvlen[c] = (u32)(arlen - start); rank_++;
            res = 1;
            break;
        }
    }
    hn = 0; stamp++;
    if (stamp == 0) { memset(mark, 0, colcap * 4); stamp = 1; }
    return res;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage : ns_orbites k r p dmax [plein|premier] [plafond_s] [design]\n"); return 1; }
    K = atoi(argv[1]); R = atoi(argv[2]); P = atoi(argv[3]); DMAX = atoi(argv[4]);
    int plein = (argc > 5 && strcmp(argv[5], "plein") == 0);
    mode_sommets = (argc > 5 && strcmp(argv[5], "sommets") == 0);
    double cap = argc > 6 ? atof(argv[6]) : 900.0;
    const char *fdesign = argc > 7 ? argv[7] : NULL;
    if (DMAX > 7) { fprintf(stderr, "dmax <= 7\n"); return 1; }
    t0 = now();
    build_graph(); build_group(plein);
    int ordre_premier = (NG % P) != 0;
    fastS3 = (NGV * 6 == NG);
    printf("G_{%d,%d} : %d sommets, p = %d, |H| = %d (%s, %s)\n", K, R, N, P, NG, plein ? "plein" : (mode_sommets ? "sommets" : "premier"),
           ordre_premier ? "ordre premier à p : décision exacte" : "ordre divisible par p : seul un design trouvé conclut");
    hcap = 1 << 20; hkeys = calloc(hcap, 8); hvals = malloc(hcap * 4);
    orbcap = 1 << 20; orb = malloc(orbcap * 8); norb = 1; orb[0] = 0; /* vide */
    colcap = 1 << 20; pvoff = malloc(colcap * 8); pvlen = malloc(colcap * 4); haspv = calloc(colcap, 1);
    acc = calloc(colcap, 4); mark = calloc(colcap, 4);
    hcapx = 1 << 16; heap = malloc(hcapx * 4);
    arcap = 1 << 22; arena = malloc(arcap * sizeof(ent));
    u64 lvl_start[9]; lvl_start[0] = 0; lvl_start[1] = 1;
    int refute = 0, dfin = 0; u64 rows_total = 0;
    for (int d = 1; d <= DMAX && !refute; d++) {
        u64 a0 = lvl_start[d - 1], a1 = lvl_start[d]; /* orbites de taille d-1 : identifiants [a0, a1) */
        u64 rows = 0;
        for (u64 id = a0; id < a1 && !haspv[0]; id++) {
            unsigned char b[8]; int m; unpack(orb[id], b, &m);
            u64 dom = 0; int colv[64]; for (int i = 0; i < m; i++) { int v = b[i] / 3; dom |= 1ULL << v; colv[v] = b[i] % 3; }
            for (int v = 0; v < N; v++) {
                if (dom >> v & 1) continue;
                u64 nb = adjmask[v] & dom;
                ensure_cols(norb + 8);
                addacc((u32)id, (u32)(P - 1));
                for (int a = 0; a < 3; a++) {
                    int bad = 0; u64 t = nb;
                    while (t) { int w = __builtin_ctzll(t); t &= t - 1; if (colv[w] == a) { bad = 1; break; } }
                    if (bad) continue;
                    unsigned char bb[8]; int j = 0, x = v * 3 + a, ins = 0;
                    for (int i = 0; i < m; i++) { if (!ins && b[i] > x) { bb[j++] = (unsigned char)x; ins = 1; } bb[j++] = b[i]; }
                    if (!ins) bb[j++] = (unsigned char)x;
                    u32 cid = lookup_or_add(canon(bb, m + 1));
                    ensure_cols(norb + 8);
                    addacc(cid, 1);
                }
                reduce_acc(); rows++;
                if (haspv[0]) break; /* réfutation trouvée : inutile de finir le niveau */
                if ((rows & 0xFFFF) == 0 && (double)norb * 45.0 + (double)arlen * 8.0 > 10e9) {
                    printf("GARDE MÉMOIRE (~10 Go estimés) au degré %d : %llu orbites, %llu entrées d'arène, rang %llu ; arrêt sans conclusion [%.0f s]\n",
                           d, (unsigned long long)norb, (unsigned long long)arlen, (unsigned long long)rank_, now() - t0);
                    return 4;
                }
                if ((rows & 0xFFFF) == 0 && now() - t0 > cap) {
                    printf("PLAFOND atteint (%.0f s) au degré %d : %llu orbites de taille <= %d vues, %llu lignes, rang %llu, arène %llu entrées ; réfutation : %s\n",
                           now() - t0, d, (unsigned long long)norb, d, (unsigned long long)(rows_total + rows), (unsigned long long)rank_, (unsigned long long)arlen,
                           haspv[0] ? "OUI" : "non trouvée à ce stade");
                    return 3;
                }
            }
        }
        rows_total += rows;
        lvl_start[d + 1] = norb;
        refute = haspv[0];
        dfin = d;
        printf("d=%d : orbites de taille d = %llu, inconnues = %llu, lignes ajoutées = %llu, rang = %llu, arène = %llu, réfutation = %s  [%.1f s]\n",
               d, (unsigned long long)(norb - a1), (unsigned long long)norb, (unsigned long long)rows, (unsigned long long)rank_,
               (unsigned long long)arlen, refute ? "OUI" : "non", now() - t0);
        fflush(stdout);
    }
    if (refute) {
        printf("RÉSULTAT : d_NS <= %d sur F_%d%s\n", dfin, P, ordre_premier ? "" : " pour les designs invariants seulement (non concluant)");
        if (ordre_premier) printf("RÉSULTAT : d_NS = %d sur F_%d (le degré %d n'avait pas de réfutation)\n", dfin, P, dfin - 1);
        return 0;
    }
    /* construction du design : colonnes libres à 0, lambda(vide) = 1 */
    u32 *lam = calloc(norb, 4);
    lam[0] = 1;
    for (u64 c = 1; c < norb; c++) {
        if (!haspv[c]) { lam[c] = 0; continue; }
        u64 s = 0; ent *pr = arena + pvoff[c];
        for (u32 j = 0; j < pvlen[c]; j++) s = (s + (u64)pr[j].v * lam[pr[j].c]) % P;
        lam[c] = (u32)((P - s) % P);
    }
    /* revérification complète, indépendante de l'élimination */
    u64 bad = 0, checked = 0;
    for (int d = 1; d <= DMAX; d++) {
        for (u64 id = lvl_start[d - 1]; id < lvl_start[d]; id++) {
            unsigned char b[8]; int m; unpack(orb[id], b, &m);
            u64 dom = 0; int colv[64]; for (int i = 0; i < m; i++) { int v = b[i] / 3; dom |= 1ULL << v; colv[v] = b[i] % 3; }
            for (int v = 0; v < N; v++) {
                if (dom >> v & 1) continue;
                u64 s = 0;
                for (int a = 0; a < 3; a++) {
                    int badc = 0; u64 t = adjmask[v] & dom;
                    while (t) { int w = __builtin_ctzll(t); t &= t - 1; if (colv[w] == a) { badc = 1; break; } }
                    if (badc) continue;
                    unsigned char bb[8]; int j = 0, x = v * 3 + a, ins = 0;
                    for (int i = 0; i < m; i++) { if (!ins && b[i] > x) { bb[j++] = (unsigned char)x; ins = 1; } bb[j++] = b[i]; }
                    if (!ins) bb[j++] = (unsigned char)x;
                    long long cid = hfind(canon(bb, m + 1));
                    if (cid < 0) { bad++; continue; }
                    s += lam[cid];
                }
                if (s % P != lam[id]) bad++;
                checked++;
            }
        }
    }
    printf("DESIGN de degré %d sur F_%d : %llu équations revérifiées, %llu fausses ; lambda(vide) = 1\n", DMAX, P,
           (unsigned long long)checked, (unsigned long long)bad);
    if (bad == 0) printf("RÉSULTAT : d_NS >= %d sur F_%d (certificat : design invariant vérifié)\n", DMAX + 1, P);
    if (fdesign) {
        FILE *f = fopen(fdesign, "w");
        fprintf(f, "# design G_{%d,%d} F_%d degre %d ; ligne : taille, octets v*3+a du representant canonique (|H|=%d, %s), valeur\n", K, R, P, DMAX, NG, plein ? "plein" : "premier");
        for (u64 c = 0; c < norb; c++) {
            unsigned char b[8]; int m; unpack(orb[c], b, &m);
            fprintf(f, "%d", m); for (int i = 0; i < m; i++) fprintf(f, " %d", b[i]); fprintf(f, " : %u\n", lam[c]);
        }
        fclose(f);
    }
    printf("[%.1f s]\n", now() - t0);
    return 0;
}
