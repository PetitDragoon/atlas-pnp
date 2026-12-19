/* CYC-0098 · B · certificat H-équivariant (variante de temoin_H.c qui garde l'historique des réductions).
 * Si 1 devient pivot, écrit les coefficients lambda_O des représentants de couples (m, i, j) tels que
 * sum_O lambda_O L(m_O f_O) = L(1) pour tout L invariant ; le certificat explicite est la moyenne
 * (1/|H|) sum_h h.(sum_O lambda_O m_O f_O), développée et vérifiée par etendre_H.py puis verifier.py.
 * Usage : ./certificat_H n p D sortie.txt
 *
 * (texte d'origine de temoin_H.c :)
 *
 * H = C_N (décalage cyclique des indices extérieurs) x (C_2)^{floor(n/2)} (transpositions
 * (0 1)(2 3)... des indices intérieurs) x <tau>, tau : (X, Y) -> (Y^T, X^T), f_{ij} -> f_{ji}.
 * |H| = N * 2^{floor(n/2)} * 2. Si p ne divise pas |H| : un témoin au degré D existe si et
 * seulement si un témoin H-invariant existe (moyenne sur H). Donc « 1 pivot » (aucun témoin
 * invariant) prouve l'existence d'un certificat de degré D ; sinon on écrit le témoin invariant
 * déplié sur toutes les orbites de son support, à contrôler par dual.c sans symétrie.
 *
 * Inconnues : orbites de monômes de poids nul (graduations intérieure et extérieure), degré <= D.
 * Contraintes : une par orbite de couples (m, f_{ij}), deg m <= D - 2 :
 *   sum_k L(m x_{ik} y_{kj}) - delta_{ij} L(m) = 0.
 * Usage : ./temoin_H n p D sortie.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

typedef unsigned __int128 u128;
static int n, N, P, D, V, NH;
static int *vmap; /* vmap[h*V + v] */
static int *hswap; /* hswap[h] = 1 si tau */
static int *hout;  /* permutation extérieure de h : hout[h*N + i] */

static u128 cle(const int *m, int d) { u128 k = 0; for (int t = 0; t < d; t++) k = (k << 8) | (u128)(m[t] + 1); return k; }
static void trie(int *m, int d) { for (int a = 1; a < d; a++) { int x = m[a], b = a - 1; while (b >= 0 && m[b] > x) { m[b+1] = m[b]; b--; } m[b+1] = x; } }

/* image d'un monôme trié par h */
static u128 image(const int *m, int d, int h, int *out) {
  for (int t = 0; t < d; t++) out[t] = vmap[h * V + m[t]];
  trie(out, d); return cle(out, d);
}
static u128 canon(const int *m, int d) {
  int tmp[40]; u128 best = 0; int first = 1;
  for (int h = 0; h < NH; h++) { u128 k = image(m, d, h, tmp); if (first || k < best) { best = k; first = 0; } }
  return best;
}
/* clé de couple : (clé monôme, i, j) codée dans u128 : on décale la clé de 16 bits (degré <= 12 -> 96 bits) */
static u128 cle_couple(u128 km, int i, int j) { return (km << 16) | ((u128)i << 8) | (u128)j; }
static int est_rep_couple(const int *m, int d, int i, int j) {
  int tmp[40]; u128 k0 = cle_couple(cle(m, d), i, j);
  for (int h = 1; h < NH; h++) {
    u128 km = image(m, d, h, tmp);
    int ii = hout[h * N + i], jj = hout[h * N + j];
    if (hswap[h]) { int t = ii; ii = jj; jj = t; }
    if (cle_couple(km, ii, jj) < k0) return 0;
  }
  return 1;
}

/* ---- table des orbites (inconnues) ---- */
static u128 *tk; static int32_t *ti; static uint64_t tcap, tmask; static long long nunk = 0;
static u128 *ordre; static long long ocap = 0;
static uint64_t hh(u128 k) { uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64);
  uint64_t h = a * 0x9E3779B97F4A7C15ULL ^ (b + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
  h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32; return h; }
static void grow(void) {
  uint64_t oc = tcap; u128 *ok = tk; int32_t *oi = ti; tcap *= 2; tmask = tcap - 1;
  tk = malloc(tcap * sizeof(u128)); ti = malloc(tcap * sizeof(int32_t)); memset(ti, 0xff, tcap * sizeof(int32_t));
  for (uint64_t t = 0; t < oc; t++) if (oi[t] >= 0) { uint64_t h = hh(ok[t]) & tmask; while (ti[h] >= 0) h = (h + 1) & tmask; tk[h] = ok[t]; ti[h] = oi[t]; }
  free(ok); free(oi);
}
static int32_t unk(u128 key, int deg) {
  if ((uint64_t)(nunk + 1) * 2 > tcap) grow();
  uint64_t h = hh(key) & tmask;
  while (ti[h] >= 0) { if (tk[h] == key) return ti[h]; h = (h + 1) & tmask; }
  tk[h] = key; ti[h] = (int32_t)nunk;
  if (nunk >= ocap) { ocap = ocap ? ocap * 2 : 1 << 20; ordre = realloc(ordre, ocap * sizeof(u128)); }
  ordre[nunk] = ((u128)deg << 112) | key; return (int32_t)(nunk++);
}

/* ---- élimination ---- */
typedef struct { int32_t r; int32_t c; } ent;
typedef struct { ent *e; int len; int col; int nh; int32_t *hr; int32_t *hf; } vec;
static vec **ordre_piv; static long long cap_op = 0; static vec *final_v = NULL;
static int32_t *hr_b, *hf_b; static int hcap_b = 0;
static long long ncol_cour = -1;
static int **rep_m; static int *rep_d, *rep_i, *rep_j; static long long rep_cap = 0;
static vec **piv; static long long pcap = 0;
static int cmp_ord(int32_t a, int32_t b) { return ordre[a] > ordre[b] ? -1 : (ordre[a] < ordre[b] ? 1 : 0); }
static int cmp_ent(const void *x, const void *y) { return cmp_ord(((const ent*)x)->r, ((const ent*)y)->r); }
static int cmp_inc(const void *x, const void *y) { return -cmp_ord(*(const int32_t*)x, *(const int32_t*)y); }
static ent *b1, *b2; static int bcap = 0;
static void ensure(int L) { if (L > bcap) { bcap = 2 * L + 64; b1 = realloc(b1, bcap * sizeof(ent)); b2 = realloc(b2, bcap * sizeof(ent)); } }
static int32_t un; static int fini = 0; static long long ncontr = 0, npiv = 0;
static long long modinv(long long x) { long long r = 1, e = P - 2; x %= P; while (e) { if (e & 1) r = r * x % P; x = x * x % P; e >>= 1; } return r; }

static void inserer(ent *row, int L) {
  ncontr++;
  if (nunk > pcap) { long long np = pcap ? pcap : 1 << 20; while (np < nunk) np *= 2; piv = realloc(piv, np * sizeof(vec*)); memset(piv + pcap, 0, (np - pcap) * sizeof(vec*)); pcap = np; }
  ensure(L + 8); memcpy(b1, row, L * sizeof(ent));
  qsort(b1, L, sizeof(ent), cmp_ent);
  int q = 0; for (int t = 0; t < L; t++) { if (q && b1[q-1].r == b1[t].r) b1[q-1].c = (b1[q-1].c + b1[t].c) % P; else b1[q++] = b1[t]; }
  int q2 = 0; for (int t = 0; t < q; t++) if (b1[t].c % P) { b1[q2] = b1[t]; b1[q2].c %= P; q2++; } L = q2;
  int nh = 0;
  while (L > 0) {
    vec *pv = piv[b1[0].r]; if (!pv) break;
    int f = b1[0].c; ensure(L + pv->len);
    if (nh >= hcap_b) { hcap_b = hcap_b ? 2 * hcap_b : 4096; hr_b = realloc(hr_b, sizeof(int32_t) * hcap_b); hf_b = realloc(hf_b, sizeof(int32_t) * hcap_b); }
    hr_b[nh] = b1[0].r; hf_b[nh] = f; nh++;
    int a = 0, b = 0; q = 0;
    while (a < L || b < pv->len) {
      if (b >= pv->len || (a < L && cmp_ord(b1[a].r, pv->e[b].r) < 0)) b2[q++] = b1[a++];
      else if (a >= L || cmp_ord(b1[a].r, pv->e[b].r) > 0) { int v = (int)((long long)(P - f) * pv->e[b].c % P); if (v) { b2[q].r = pv->e[b].r; b2[q].c = v; q++; } b++; }
      else { int v = (int)((b1[a].c + (long long)(P - f) * pv->e[b].c) % P); if (v) { b2[q].r = b1[a].r; b2[q].c = v; q++; } a++; b++; }
    }
    ent *t = b1; b1 = b2; b2 = t; L = q;
  }
  if (!L) return;
  long long inv = modinv(b1[0].c);
  vec *nv = malloc(sizeof(vec)); nv->len = L; nv->e = malloc(L * sizeof(ent));
  for (int t = 0; t < L; t++) { nv->e[t].r = b1[t].r; nv->e[t].c = (int)(b1[t].c * inv % P); }
  nv->col = (int)ncol_cour; nv->nh = nh; nv->hr = malloc(sizeof(int32_t) * (nh + 1)); nv->hf = malloc(sizeof(int32_t) * (nh + 1));
  memcpy(nv->hr, hr_b, sizeof(int32_t) * nh); memcpy(nv->hf, hf_b, sizeof(int32_t) * nh); nv->hf[nh] = (int32_t)inv;
  piv[b1[0].r] = nv; npiv++;
  if (npiv > cap_op) { cap_op = cap_op ? 2 * cap_op : 1 << 20; ordre_piv = realloc(ordre_piv, cap_op * sizeof(vec*)); }
  ordre_piv[npiv - 1] = nv;
  if (b1[0].r == un) { fini = 1; final_v = nv; }
}

/* ---- énumération des couples (m, i, j) ---- */
static int Acnt[16][16], Bcnt[16][16]; /* par colonne k : multiplicités des lignes */
static int mono[40]; static int dmono = 0;
static long long nreps = 0, ncouples = 0; static clock_t t0;

static void traiter_couple(int i, int j) {
  ncouples++;
  int m[40]; memcpy(m, mono, dmono * sizeof(int)); trie(m, dmono);
  if (!est_rep_couple(m, dmono, i, j)) return;
  nreps++;
  if (nreps > rep_cap) { rep_cap = rep_cap ? 2 * rep_cap : 1 << 20; rep_m = realloc(rep_m, rep_cap * sizeof(int*)); rep_d = realloc(rep_d, rep_cap * sizeof(int)); rep_i = realloc(rep_i, rep_cap * sizeof(int)); rep_j = realloc(rep_j, rep_cap * sizeof(int)); }
  ncol_cour = nreps - 1; rep_m[ncol_cour] = malloc(sizeof(int) * (dmono + 1)); memcpy(rep_m[ncol_cour], m, sizeof(int) * dmono); rep_d[ncol_cour] = dmono; rep_i[ncol_cour] = i; rep_j[ncol_cour] = j;
  ent row[24]; int L = 0;
  for (int k = 0; k < n; k++) {
    int u[40]; memcpy(u, m, dmono * sizeof(int)); u[dmono] = i * n + k; u[dmono + 1] = N * n + k * N + j; trie(u, dmono + 2);
    row[L].r = unk(canon(u, dmono + 2), dmono + 2); row[L].c = 1; L++;
  }
  if (i == j) { row[L].r = unk(canon(m, dmono), dmono); row[L].c = P - 1; L++; }
  inserer(row, L);
  if (nreps % 200000 == 0) fprintf(stderr, "  %lld représentants de couples (sur %lld couples), %lld inconnues, %lld pivots, %.0f s\n", nreps, ncouples, nunk, npiv, (double)(clock() - t0) / CLOCKS_PER_SEC);
}

static void feuille(void) {
  int w[16] = {0};
  for (int k = 0; k < n; k++) for (int a = 0; a < N; a++) w[a] += Acnt[k][a] - Bcnt[k][a];
  int pos = -1, neg = -1, bad = 0, nz = 0;
  for (int a = 0; a < N; a++) { if (w[a] == 0) continue; nz++; if (w[a] == 1 && pos < 0) pos = a; else if (w[a] == -1 && neg < 0) neg = a; else bad = 1; }
  if (bad) return;
  if (nz == 0) { for (int i = 0; i < N && !fini; i++) traiter_couple(i, i); }
  else if (nz == 2 && pos >= 0 && neg >= 0) traiter_couple(neg, pos); /* poids(m) = e_j - e_i : j = pos, i = neg */
}
/* choix des multi-ensembles A_k puis B_k de taille d, par lignes croissantes */
static void rec_k(int k, int budget);
static void rec_B(int k, int d, int start, int left, int budget) {
  if (fini) return;
  if (left == 0) { rec_k(k + 1, budget - d); return; }
  for (int b = start; b < N; b++) { Bcnt[k][b]++; mono[dmono++] = N * n + k * N + b; rec_B(k, d, b, left - 1, budget); dmono--; Bcnt[k][b]--; }
}
static void rec_A(int k, int d, int start, int left, int budget) {
  if (fini) return;
  if (left == 0) { rec_B(k, d, 0, d, budget); return; }
  for (int a = start; a < N; a++) { Acnt[k][a]++; mono[dmono++] = a * n + k; rec_A(k, d, a, left - 1, budget); dmono--; Acnt[k][a]--; }
}
static void rec_k(int k, int budget) {
  if (fini) return;
  if (k == n) { feuille(); return; }
  for (int d = 0; d <= budget; d++) rec_A(k, d, 0, d, budget);
}

int main(int argc, char **argv) {
  n = atoi(argv[1]); P = atoi(argv[2]); D = atoi(argv[3]); N = n + 1; V = 2 * n * N;
  int nt = n / 2; NH = N * (1 << nt) * 2;
  if (NH % P == 0) { fprintf(stderr, "p divise |H| = %d\n", NH); return 1; }
  vmap = malloc(sizeof(int) * NH * V); hswap = malloc(sizeof(int) * NH); hout = malloc(sizeof(int) * NH * N);
  int h = 0;
  for (int s = 0; s < N; s++) for (int msk = 0; msk < (1 << nt); msk++) for (int t = 0; t < 2; t++) {
    int pi[16]; for (int k = 0; k < n; k++) pi[k] = k;
    for (int b = 0; b < nt; b++) if (msk >> b & 1) { pi[2*b] = 2*b + 1; pi[2*b+1] = 2*b; }
    for (int i = 0; i < N; i++) hout[h * N + i] = (i + s) % N;
    hswap[h] = t;
    for (int i = 0; i < N; i++) for (int k = 0; k < n; k++) {
      int si = (i + s) % N, pk = pi[k];
      int vx = i * n + k, vy = N * n + k * N + i;
      /* x_{i,k} -> x_{s(i), pi(k)} ; y_{k,i} -> y_{pi(k), s(i)} ; puis tau : x_{a,b} <-> y_{b,a} */
      int ix = si * n + pk, iy = N * n + pk * N + si;
      if (!t) { vmap[h * V + vx] = ix; vmap[h * V + vy] = iy; }
      else { vmap[h * V + vx] = N * n + pk * N + si; vmap[h * V + vy] = si * n + pk; }
    }
    h++;
  }
  /* contrôle : h = 0 est l'identité */
  for (int v = 0; v < V; v++) if (vmap[v] != v) { fprintf(stderr, "h0 non identité\n"); return 1; }
  tcap = 1 << 22; tmask = tcap - 1; tk = malloc(tcap * sizeof(u128)); ti = malloc(tcap * sizeof(int32_t)); memset(ti, 0xff, tcap * sizeof(int32_t));
  int vide[1]; un = unk(cle(vide, 0), 0);
  t0 = clock();
  rec_k(0, (D - 2) / 2);
  double tt = (double)(clock() - t0) / CLOCKS_PER_SEC;
  fprintf(stderr, "n=%d p=%d D=%d |H|=%d : %lld couples, %lld représentants, %lld inconnues, %lld pivots, %.0f s\n", n, P, D, NH, ncouples, nreps, nunk, npiv, tt);
  if (!fini) { printf("témoin H-invariant : pas de certificat de degré %d\n", D); return 0; }
  {
    long long np = npiv; int *acc = calloc(np, sizeof(int)); int *lam = calloc(nreps, sizeof(int));
    int32_t *rang = malloc(sizeof(int32_t) * (nunk + 1)); for (long long t = 0; t < nunk; t++) rang[t] = -1;
    for (long long t = 0; t < np; t++) rang[ordre_piv[t]->e[0].r] = (int32_t)t;
    acc[rang[final_v->e[0].r]] = 1;
    for (long long t = np - 1; t >= 0; t--) {
      if (!acc[t]) continue;
      vec *v = ordre_piv[t]; long long a = (long long)acc[t] * v->hf[v->nh] % P;
      lam[v->col] = (int)((lam[v->col] + a) % P);
      for (int s2 = 0; s2 < v->nh; s2++) { int32_t rr = rang[v->hr[s2]]; acc[rr] = (int)((acc[rr] + (long long)(P - a) * v->hf[s2]) % P); }
    }
    long long nl = 0; for (long long c = 0; c < nreps; c++) if (lam[c]) nl++;
    FILE *out = fopen(argv[4], "w");
    fprintf(out, "%d %d %d %d %lld %d\n", n, N, P, D, nl, NH);
    for (long long c = 0; c < nreps; c++) if (lam[c]) { fprintf(out, "%d %d %d %d", rep_i[c], rep_j[c], lam[c], rep_d[c]); for (int t = 0; t < rep_d[c]; t++) fprintf(out, " %d", rep_m[c][t]); fprintf(out, "\n"); }
    fclose(out);
    printf("certificat H-équivariant : %lld représentants à coefficient non nul -> %s\n", nl, argv[4]);
    return 0;
  }
  /* témoin invariant par remontée */
  int *Lv = calloc(nunk, sizeof(int)); Lv[un] = 1;
  int32_t *ids = malloc(sizeof(int32_t) * nunk); long long q = 0;
  for (long long t = 0; t < nunk; t++) if (t < pcap && piv[t]) ids[q++] = (int32_t)t;
  qsort(ids, q, sizeof(int32_t), cmp_inc);
  for (long long t = 0; t < q; t++) { vec *v = piv[ids[t]]; long long s = 0; for (int u = 1; u < v->len; u++) s += (long long)v->e[u].c * Lv[v->e[u].r]; Lv[ids[t]] = (int)((P - s % P) % P); }
  /* dépliage : toutes les images des orbites du support */
  u128 *keyof = malloc(sizeof(u128) * nunk); for (uint64_t x = 0; x < tcap; x++) if (ti[x] >= 0) keyof[ti[x]] = tk[x];
  FILE *out = fopen(argv[4], "w");
  long long nsup = 0, norb = 0;
  /* compter d'abord */
  for (int pass = 0; pass < 2; pass++) {
    if (pass == 1) fprintf(out, "%d %d %d %lld %d\n", n, P, D - 2, nsup, N);
    for (long long t = 0; t < nunk; t++) if (Lv[t]) {
      if (pass == 0) norb++;
      int d = (int)(ordre[t] >> 112); u128 k = keyof[t]; int m[40];
      for (int s = d - 1; s >= 0; s--) { m[s] = (int)(k & 0xff) - 1; k >>= 8; }
      u128 vus[512]; int nv = 0; int img[40];
      for (int hh2 = 0; hh2 < NH; hh2++) {
        u128 key = image(m, d, hh2, img); int dup = 0;
        for (int z = 0; z < nv; z++) if (vus[z] == key) { dup = 1; break; }
        if (dup) continue; vus[nv++] = key;
        if (pass == 0) nsup++;
        else { fprintf(out, "%d %d", Lv[t], d); for (int s = 0; s < d; s++) fprintf(out, " %d", img[s]); fprintf(out, "\n"); }
      }
    }
  }
  fclose(out);
  printf("témoin H-invariant : %lld orbites, %lld monômes dans le support -> %s\n", norb, nsup, argv[4]);
  return 0;
}
