/* CYC-0091, auditeur : degré NS de Tseitin_2 sur le dual G*_{k,r}, convention de l'énoncé
   (deg(g·p) ≤ d), par la caractérisation d = 4 + W de la v2 (§ 6.4), relue par l'auditeur.
   Code neuf. Le graphe G_{k,r} est construit d'après l'énoncé figé ; les faces d'après le § 5.1
   de la v2 ; on contrôle que chaque face est un 4-cycle de G et que chaque arête est dans
   exactement deux faces, puis le dual est lu sur les faces (et non sur la formule du § 5.3).
   W = plus petit t tel qu'une suite de bascules S -> S Δ {Q} mène de ∅ à toutes les faces,
   chaque pas vérifiant min(|E(S)|, |E(S')|) ≤ t. Les états de bord > t ne sont jamais stockés :
   ils ne servent que de relais entre deux états de bord ≤ t.
   Usage : ts_audit k r t   (rend « atteint » ou « non atteint » et le nombre d'états stockés). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n, r, NV, NF, NE;
static int eu[256], ev[256], ef[256][2], nf_e[256];
static int fv[64][4];
static uint64_t fmask_edges_lo[64], fmask_edges_hi[64]; /* arêtes de chaque face (≤ 128 arêtes) */

static int vid(int i, int j) { return i * n + ((j % n) + n) % n; }
static int arete(int a, int b) {
  for (int e = 0; e < NE; e++) if ((eu[e]==a && ev[e]==b) || (eu[e]==b && ev[e]==a)) return e;
  return -1;
}
static void add_edge(int a, int b) { if (arete(a,b) < 0) { eu[NE]=a; ev[NE]=b; NE++; } }

static int bord(uint64_t S) { /* |E(S)| */
  int b = 0;
  for (int e = 0; e < NE; e++) b += (((S >> ef[e][0]) ^ (S >> ef[e][1])) & 1);
  return b;
}

/* table de hachage ouverte, clés uint64 + 1 (0 = vide) */
static uint64_t *T; static uint64_t CAP, NB;
static int inserer(uint64_t x) {
  uint64_t k = x + 1, h = (k * 0x9E3779B97F4A7C15ULL) & (CAP - 1);
  while (T[h]) { if (T[h] == k) return 0; h = (h + 1) & (CAP - 1); }
  T[h] = k; NB++; return 1;
}

int main(int argc, char **argv) {
  int k = atoi(argv[1]); r = atoi(argv[2]); int t = atoi(argv[3]);
  n = 2*k + 1; int z = (r + 1) * n; NV = z + 1; NE = 0;
  for (int j = 0; j < n; j++) add_edge(vid(0,j), vid(0,j+1));
  for (int i = 0; i < r; i++) for (int j = 0; j < n; j++) { add_edge(vid(i,j), vid(i+1,j+1)); add_edge(vid(i,j+1), vid(i+1,j)); }
  for (int j = 0; j < n; j++) add_edge(z, vid(r,j));
  if (NE != n*(2*r+2)) { printf("ERREUR nb arêtes %d\n", NE); return 1; }
  NF = 0;
  for (int j = 0; j < n; j++) { int f[4] = {vid(0,j-1), r>=1? vid(1,j):0, vid(0,j+1), vid(0,j)}; memcpy(fv[NF++], f, sizeof f); }
  for (int i = 1; i <= r-1; i++) for (int j = 0; j < n; j++) { int f[4] = {vid(i-1,j), vid(i,j-1), vid(i+1,j), vid(i,j+1)}; memcpy(fv[NF++], f, sizeof f); }
  for (int j = 0; j < n; j++) { int f[4] = {z, vid(r,j-1), vid(r-1,j), vid(r,j+1)}; memcpy(fv[NF++], f, sizeof f); }
  if (NF != n*(r+1) || NF > 63) { printf("ERREUR nb faces %d\n", NF); return 1; }
  for (int e = 0; e < NE; e++) nf_e[e] = 0;
  for (int q = 0; q < NF; q++) for (int s = 0; s < 4; s++) {
    int e = arete(fv[q][s], fv[q][(s+1)%4]);
    if (e < 0) { printf("ERREUR face %d : côté %d-%d absent\n", q, fv[q][s], fv[q][(s+1)%4]); return 1; }
    if (nf_e[e] >= 2) { printf("ERREUR arête %d dans plus de deux faces\n", e); return 1; }
    ef[e][nf_e[e]++] = q;
  }
  for (int e = 0; e < NE; e++) if (nf_e[e] != 2 || ef[e][0] == ef[e][1]) { printf("ERREUR arête %d : %d faces\n", e, nf_e[e]); return 1; }
  /* connexité du dual */
  { uint64_t vu = 1, av; do { av = vu; for (int e = 0; e < NE; e++) if (((vu>>ef[e][0])|(vu>>ef[e][1])) & 1) vu |= (1ULL<<ef[e][0]) | (1ULL<<ef[e][1]); } while (vu != av);
    if (vu != ((NF==64)? ~0ULL : ((1ULL<<NF)-1))) { printf("ERREUR dual non connexe\n"); return 1; } }
  uint64_t PLEIN = (1ULL << NF) - 1;
  CAP = 1ULL << 27; T = calloc(CAP, sizeof(uint64_t));
  uint64_t QCAP = 1ULL << 26; uint64_t *Q = malloc(QCAP * sizeof(uint64_t)); uint64_t qh = 0, qt = 0;
  if (!T || !Q) { printf("ERREUR mémoire\n"); return 1; }
  inserer(0); Q[qt++] = 0; int atteint = 0;
  while (qh < qt && !atteint) {
    uint64_t S = Q[qh++];
    for (int q = 0; q < NF && !atteint; q++) {
      uint64_t S1 = S ^ (1ULL << q);
      int b1 = bord(S1);
      if (b1 <= t) {
        if (inserer(S1)) { if (S1 == PLEIN) atteint = 1; if (qt >= QCAP) { printf("PLAFOND file\n"); return 2; } Q[qt++] = S1; }
      } else { /* relais : S (bord ≤ t) -> S1 (bord > t) -> S2 (bord ≤ t) */
        for (int q2 = 0; q2 < NF; q2++) { if (q2 == q) continue;
          uint64_t S2 = S1 ^ (1ULL << q2);
          if (bord(S2) <= t && inserer(S2)) { if (S2 == PLEIN) { atteint = 1; break; } if (qt >= QCAP) { printf("PLAFOND file\n"); return 2; } Q[qt++] = S2; }
        }
      }
    }
    if (NB > CAP / 2) { printf("PLAFOND table\n"); return 2; }
  }
  printf("G*_{%d,%d} : %d faces, %d arêtes, seuil t = %d : %s ; états de bord <= t stockés : %llu\n",
         k, r, NF, NE, t, atteint ? "atteint" : "non atteint", (unsigned long long)NB);
  return 0;
}
