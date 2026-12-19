/* Contrôle exhaustif du lemme du cas B (CYC-0096, explorateur A).
   Pour tout T dans (F_q^2)^{(x)d} dont tous les aplatissements sont de rang <= 2, on teste :
     (i)  rang de T sur la clôture algébrique <= 2  (T = x + y sur F_q, ou T = z + Frob(z), z de rang 1 sur F_{q^2}) ;
     (ii) il existe une contraction de T sur trois modes (formes linéaires sur F_q sur les d-3 autres modes)
          de rang 3 sur la clôture : tenseur 2x2x2 concis et discriminant de det(s M0 + t M1) nul.
   Le lemme affirme : (i) ou (ii) toujours, et jamais les deux (les contractions ne font pas croître le rang).
   Usage : ./lemme_cas_B q d    avec (q,d) dans {(2,4),(3,4),(2,5)}.  Compilation : cc -O2 -o lemme_cas_B lemme_cas_B.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int q, d, N; /* N = 2^d */

/* ---------- F_{q^2} : a + b*g ; q=2 : g^2 = g + 1 ; q=3 : g^2 = -1 ---------- */
typedef struct { int a, b; } E2;
static E2 e2mul(E2 x, E2 y) {
  E2 r;
  if (q == 2) { /* (a+bg)(c+dg) = ac + (ad+bc)g + bd(g+1) */
    r.a = (x.a*y.a + x.b*y.b) % 2; r.b = (x.a*y.b + x.b*y.a + x.b*y.b) % 2;
  } else {      /* g^2 = -1 */
    r.a = ((x.a*y.a - x.b*y.b) % 3 + 3) % 3; r.b = (x.a*y.b + x.b*y.a) % 3;
  }
  return r;
}
static int e2trace(E2 x) { /* z + z^q, élément de F_q */
  if (q == 2) return x.b % 2;     /* (a+bg) + ((a+b)+bg) = b */
  return (2*x.a) % 3;             /* (a+bg) + (a-bg) = 2a */
}

static uint64_t code(const int *T) { uint64_t c = 0; for (int i = N-1; i >= 0; i--) c = c*q + T[i]; return c; }
static void decode(uint64_t c, int *T) { for (int i = 0; i < N; i++) { T[i] = c % q; c /= q; } }

static int cmpu64(const void *a, const void *b) {
  uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b; return x < y ? -1 : x > y;
}

/* rang d'une matrice r x c sur F_q (q premier), <= 8 x 16 */
static int rank_mat(int r, int c, int M[8][16]) {
  int rk = 0;
  for (int col = 0; col < c && rk < r; col++) {
    int piv = -1;
    for (int i = rk; i < r; i++) if (M[i][col]) { piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < c; j++) { int t = M[rk][j]; M[rk][j] = M[piv][j]; M[piv][j] = t; }
    int inv = (q == 2) ? 1 : (M[rk][col] == 1 ? 1 : 2);
    for (int j = 0; j < c; j++) M[rk][j] = (M[rk][j]*inv) % q;
    for (int i = 0; i < r; i++) if (i != rk && M[i][col]) {
      int f = M[i][col];
      for (int j = 0; j < c; j++) M[i][j] = ((M[i][j] - f*M[rk][j]) % q + q) % q;
    }
    rk++;
  }
  return rk;
}

/* rang de l'aplatissement (A | complément), A = masque de modes ; bit t de l'indice = coordonnée du mode t */
static int flat_rank(const int *T, int A) {
  int M[8][16]; int rows[32], cols[32], nr = 0, nc = 0;
  int ma[8], na = 0, mb[8], nb = 0;
  for (int t = 0; t < d; t++) { if (A >> t & 1) ma[na++] = t; else mb[nb++] = t; }
  for (int x = 0; x < (1<<na); x++) rows[nr++] = x;
  for (int y = 0; y < (1<<nb); y++) cols[nc++] = y;
  for (int x = 0; x < nr; x++) for (int y = 0; y < nc; y++) {
    int idx = 0;
    for (int k = 0; k < na; k++) if (rows[x] >> k & 1) idx |= 1 << ma[k];
    for (int k = 0; k < nb; k++) if (cols[y] >> k & 1) idx |= 1 << mb[k];
    M[x][y] = T[idx];
  }
  if (nr > 8 || nc > 16) { fprintf(stderr, "taille\n"); exit(2); }
  return rank_mat(nr, nc, M);
}

/* tenseur 2x2x2 S[i][j][k] : rang 3 sur la clôture ? */
static int rank3_222(int S[2][2][2]) {
  /* concision : chaque aplatissement 2x4 de rang 2 */
  for (int m = 0; m < 3; m++) {
    int M[8][16];
    for (int a = 0; a < 2; a++) for (int b = 0; b < 4; b++) {
      int i, j, k, u = b & 1, v = b >> 1;
      if (m == 0) { i = a; j = u; k = v; } else if (m == 1) { j = a; i = u; k = v; } else { k = a; i = u; j = v; }
      M[a][b] = S[i][j][k];
    }
    if (rank_mat(2, 4, M) < 2) return 0;
  }
  int al = (S[0][0][0]*S[1][1][0] - S[0][1][0]*S[1][0][0]);
  int ga = (S[0][0][1]*S[1][1][1] - S[0][1][1]*S[1][0][1]);
  int s00 = S[0][0][0]+S[0][0][1], s11 = S[1][1][0]+S[1][1][1], s01 = S[0][1][0]+S[0][1][1], s10 = S[1][0][0]+S[1][0][1];
  int be = s00*s11 - s01*s10 - al - ga;
  int disc = ((be*be - 4*al*ga) % q + q) % q;
  return disc == 0;
}

/* existe-t-il une contraction sur trois modes de rang 3 ? */
static int has_W_contraction(const int *T) {
  for (int keep = 0; keep < (1<<d); keep++) {
    if (__builtin_popcount(keep) != 3) continue;
    int km[3], cm[8], nk = 0, nc = 0;
    for (int t = 0; t < d; t++) { if (keep >> t & 1) km[nk++] = t; else cm[nc++] = t; }
    /* formes : pour chaque mode contracté, l = (l0, l1) non nul */
    int nforms = 1; for (int i = 0; i < nc; i++) nforms *= q*q;
    for (int fi = 0; fi < nforms; fi++) {
      int l[8][2], x = fi, zero = 0;
      for (int i = 0; i < nc; i++) { l[i][0] = x % q; x /= q; l[i][1] = x % q; x /= q; if (!l[i][0] && !l[i][1]) zero = 1; }
      if (zero) continue;
      int S[2][2][2]; memset(S, 0, sizeof S);
      for (int idx = 0; idx < N; idx++) {
        if (!T[idx]) continue;
        int w = T[idx];
        for (int i = 0; i < nc; i++) w = w * l[i][(idx >> cm[i]) & 1];
        S[(idx>>km[0])&1][(idx>>km[1])&1][(idx>>km[2])&1] += w;
      }
      for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) for (int c = 0; c < 2; c++) S[a][b][c] %= q;
      if (rank3_222(S)) return 1;
    }
  }
  return 0;
}


/* filtre rapide q = 2 : lignes de l'aplatissement en masques de bits, rang <= 2 ? */
static int nparts_g; static int prow[64][32], pcol[64][32], pnr[64], pnc[64];
static void prep_parts(int *parts, int np) {
  nparts_g = np;
  for (int i = 0; i < np; i++) {
    int A = parts[i], ma[8], na = 0, mb[8], nb = 0;
    for (int t = 0; t < d; t++) { if (A >> t & 1) ma[na++] = t; else mb[nb++] = t; }
    pnr[i] = 1 << na; pnc[i] = 1 << nb;
    for (int x = 0; x < pnr[i]; x++) { int idx = 0; for (int k = 0; k < na; k++) if (x >> k & 1) idx |= 1 << ma[k]; prow[i][x] = idx; }
    for (int y = 0; y < pnc[i]; y++) { int idx = 0; for (int k = 0; k < nb; k++) if (y >> k & 1) idx |= 1 << mb[k]; pcol[i][y] = idx; }
  }
}
static int rank_le2_bits(uint64_t c, int i) {
  uint32_t b[32]; int nr = pnr[i], nc = pnc[i];
  for (int x = 0; x < nr; x++) { uint32_t r = 0; for (int y = 0; y < nc; y++) r |= (uint32_t)((c >> (prow[i][x] | pcol[i][y])) & 1) << y; b[x] = r; }
  uint32_t basis[3]; int nb = 0;
  for (int x = 0; x < nr; x++) {
    uint32_t v = b[x];
    for (int k = 0; k < nb; k++) { uint32_t hb = 1u << (31 - __builtin_clz(basis[k])); if (v & hb) v ^= basis[k]; }
    if (v) { if (nb == 2) return 0; basis[nb++] = v;
      /* garder la base réduite : trier par bit de tête décroissant */
      if (nb == 2 && (31 - __builtin_clz(basis[0])) < (31 - __builtin_clz(basis[1]))) { uint32_t t = basis[0]; basis[0] = basis[1]; basis[1] = t; }
      if (nb == 2) { uint32_t hb = 1u << (31 - __builtin_clz(basis[1])); if (basis[0] & hb) basis[0] ^= basis[1]; }
    }
  }
  return 1;
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: q d\n"); return 2; }
  q = atoi(argv[1]); d = atoi(argv[2]); N = 1 << d;
  /* ---- ensemble des tenseurs de rang <= 2 sur la clôture ---- */
  int nv = q*q; /* vecteurs de F_q^2 */
  int nr1 = 1; for (int t = 0; t < d; t++) nr1 *= nv;
  uint64_t *r1 = malloc(sizeof(uint64_t) * nr1);
  int T[64];
  for (int i = 0; i < nr1; i++) {
    int x = i, v[8][2];
    for (int t = 0; t < d; t++) { int c = x % nv; x /= nv; v[t][0] = c % q; v[t][1] = c / q; }
    for (int idx = 0; idx < N; idx++) { int w = 1; for (int t = 0; t < d; t++) w = w * v[t][(idx>>t)&1] % q; T[idx] = w; }
    r1[i] = code(T);
  }
  qsort(r1, nr1, sizeof(uint64_t), cmpu64);
  int u = 0; for (int i = 0; i < nr1; i++) if (i == 0 || r1[i] != r1[i-1]) r1[u++] = r1[i];
  nr1 = u;
  int nv2 = q*q*q*q; long nz = 1; for (int t = 0; t < d; t++) nz *= nv2;
  size_t cap = (size_t)nr1 * nr1 + nz + 16;
  uint64_t *R2 = malloc(sizeof(uint64_t) * cap); size_t n2 = 0;
  int A[64], B[64];
  for (int i = 0; i < nr1; i++) { decode(r1[i], A);
    for (int j = i; j < nr1; j++) { decode(r1[j], B);
      for (int k = 0; k < N; k++) T[k] = (A[k] + B[k]) % q;
      R2[n2++] = code(T); } }
  for (long z = 0; z < nz; z++) {
    long x = z; E2 v[8][2];
    for (int t = 0; t < d; t++) { int c = x % nv2; x /= nv2;
      v[t][0].a = c % q; v[t][0].b = (c / q) % q; v[t][1].a = (c / (q*q)) % q; v[t][1].b = c / (q*q*q); }
    for (int idx = 0; idx < N; idx++) { E2 w = {1, 0}; for (int t = 0; t < d; t++) w = e2mul(w, v[t][(idx>>t)&1]); T[idx] = e2trace(w); }
    R2[n2++] = code(T);
  }
  qsort(R2, n2, sizeof(uint64_t), cmpu64);
  size_t m2 = 0; for (size_t i = 0; i < n2; i++) if (i == 0 || R2[i] != R2[i-1]) R2[m2++] = R2[i];
  fprintf(stderr, "tenseurs de rang <= 2 sur la clôture (rationnels) : %zu\n", m2);
  /* ---- parcours exhaustif ---- */
  uint64_t total = 1; for (int i = 0; i < N; i++) total *= q;
  /* bipartitions à tester : |A| >= 2 et |A^c| >= 2, A contenant le mode 0 pour ne pas doubler */
  int parts[64], np = 0;
  for (int Am = 0; Am < (1<<d); Am++) { int c = __builtin_popcount(Am);
    if ((Am & 1) && c >= 2 && d - c >= 2) parts[np++] = Am; }
  uint64_t nflat = 0, nr2 = 0, nW = 0, both = 0, neither = 0;
  prep_parts(parts, np);
  for (uint64_t c = 0; c < total; c++) {
    if (q == 2) { int okb = 1; for (int i = 0; i < np && okb; i++) if (!rank_le2_bits(c, i)) okb = 0; if (!okb) continue; }
    decode(c, T);
    int okf = 1;
    for (int i = 0; i < np && okf; i++) if (flat_rank(T, parts[i]) > 2) okf = 0;   /* recontrôle exact */
    if (!okf) { fprintf(stderr, "filtre rapide incohérent\n"); return 3; }
    nflat++;
    int inR2 = bsearch(&c, R2, m2, sizeof(uint64_t), cmpu64) != NULL;
    int hasW = has_W_contraction(T);
    nr2 += inR2; nW += hasW;
    if (inR2 && hasW) both++;
    if (!inR2 && !hasW) { neither++; if (neither <= 5) { printf("CONTRE-EXEMPLE ? T = "); for (int k = 0; k < N; k++) printf("%d", T[k]); printf("\n"); } }
  }
  printf("q=%d d=%d : tenseurs %llu ; aplatissements tous <= 2 : %llu ; dont rang <= 2 : %llu ; "
         "dont contraction de rang 3 : %llu ; les deux : %llu ; ni l'un ni l'autre : %llu\n",
         q, d, (unsigned long long)total, (unsigned long long)nflat, (unsigned long long)nr2,
         (unsigned long long)nW, (unsigned long long)both, (unsigned long long)neither);
  printf("VERDICT : %s\n", (both == 0 && neither == 0) ? "lemme confirmé exhaustivement" : "ÉCART");
  return (both == 0 && neither == 0) ? 0 : 1;
}
