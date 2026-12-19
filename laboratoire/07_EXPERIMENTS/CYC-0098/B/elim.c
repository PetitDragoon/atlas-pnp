/* CYC-0098 · B · élimination creuse modulo p (p premier < 2^15) des colonnes m f_{ij}.
 *
 * Entrée (texte, produite par colonnes.py) : "n N p D nbcol", puis une colonne par ligne :
 *   "i j d v1 ... vd" (monôme m de degré d, indices de variables).
 * Chaque colonne est le vecteur m f_{ij} = sum_k m x_{ik} y_{kj} - delta_{ij} m.
 * Pivot = plus grand monôme (degré, puis ordre lexicographique) ; 1 est le plus petit.
 * Si 1 devient pivot, le certificat est reconstruit par l'historique des réductions et écrit
 * ("i j coef d v1..vd" par terme) ; sinon un témoin est écrit par remontée (format de dual.c).
 * Usage : ./elim colonnes.txt sortie.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

typedef unsigned __int128 u128;
static int n, N, P, D; static long long nbcol;

/* ---- table des monômes (lignes) ---- */
static u128 *mk; static int32_t *mid; static uint64_t mcap, mmask; static long long nmon = 0;
static u128 *ordre_de; static long long ordcap = 0; /* ordre (clé d'ordre) par id */
static uint64_t hh(u128 k) { uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64);
  uint64_t h = a * 0x9E3779B97F4A7C15ULL ^ (b + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
  h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32; return h; }
static void grow_m(void);
static int32_t monid(u128 key, int deg) {
  uint64_t h = hh(key) & mmask;
  while (mid[h] >= 0) { if (mk[h] == key) return mid[h]; h = (h + 1) & mmask; }
  if ((uint64_t)(nmon + 1) * 2 > mcap) { grow_m(); return monid(key, deg); }
  mk[h] = key; mid[h] = (int32_t)nmon;
  if (nmon >= ordcap) { ordcap = ordcap ? ordcap * 2 : 1 << 20; ordre_de = realloc(ordre_de, ordcap * sizeof(u128)); }
  ordre_de[nmon] = ((u128)deg << 112) | key;
  return (int32_t)(nmon++);
}
static void grow_m(void) {
  uint64_t oc = mcap; u128 *ok = mk; int32_t *oi = mid;
  mcap = oc * 2; mmask = mcap - 1; mk = malloc(mcap * sizeof(u128)); mid = malloc(mcap * sizeof(int32_t));
  memset(mid, 0xff, mcap * sizeof(int32_t));
  for (uint64_t t = 0; t < oc; t++) if (oi[t] >= 0) { uint64_t h = hh(ok[t]) & mmask; while (mid[h] >= 0) h = (h + 1) & mmask; mk[h] = ok[t]; mid[h] = oi[t]; }
  free(ok); free(oi);
}
static u128 cle(const int *m, int d) { u128 k = 0; for (int t = 0; t < d; t++) k = (k << 8) | (u128)(m[t] + 1); return k; }

/* ---- vecteurs creux triés par ordre décroissant ---- */
typedef struct { int32_t r; int32_t c; } ent;
typedef struct { ent *e; int len; int col; int nh; int32_t *hr; int32_t *hf; } vec; /* hr : pivots (lignes) employés, hf : facteurs */
static vec **piv; /* indexé par id de monôme */
static long long npiv = 0; static vec **ordre_piv; static long long cap_op = 0;

static int cmp_ord(int32_t a, int32_t b) { return ordre_de[a] > ordre_de[b] ? -1 : (ordre_de[a] < ordre_de[b] ? 1 : 0); }
static int cmp_ent(const void *x, const void *y) { return cmp_ord(((const ent*)x)->r, ((const ent*)y)->r); }

static int cmp_inc(const void *x, const void *y) { return -cmp_ord(*(const int32_t*)x, *(const int32_t*)y); }
static ent *buf1, *buf2; static int bufcap = 0;
static void ensure(int L) { if (L > bufcap) { bufcap = L * 2; buf1 = realloc(buf1, bufcap * sizeof(ent)); buf2 = realloc(buf2, bufcap * sizeof(ent)); } }

int main(int argc, char **argv) {
  FILE *fh = fopen(argv[1], "r");
  if (fscanf(fh, "%d %d %d %d %lld", &n, &N, &P, &D, &nbcol) != 5) return 1;
  mcap = 1 << 22; mmask = mcap - 1; mk = malloc(mcap * sizeof(u128)); mid = malloc(mcap * sizeof(int32_t)); memset(mid, 0xff, mcap * sizeof(int32_t));
  int un_deg0[1]; int32_t un = monid(cle(un_deg0, 0), 0);
  long long pcap = 1 << 22; piv = calloc(pcap, sizeof(vec*));
  int *ci = malloc(sizeof(int) * nbcol), *cj = malloc(sizeof(int) * nbcol); int *cd = malloc(sizeof(int) * nbcol);
  int **cm = malloc(sizeof(int*) * nbcol);
  clock_t t0 = clock();
  int trouve = 0; vec *final = NULL;
  int32_t *hr = malloc(sizeof(int32_t) * 4096), *hf = malloc(sizeof(int32_t) * 4096); int hcap = 4096;
  for (long long c = 0; c < nbcol; c++) {
    int i, j, d; if (fscanf(fh, "%d %d %d", &i, &j, &d) != 3) return 1;
    ci[c] = i; cj[c] = j; cd[c] = d; cm[c] = malloc(sizeof(int) * (d + 1));
    for (int t = 0; t < d; t++) if (fscanf(fh, "%d", &cm[c][t]) != 1) return 1;
    if (trouve) continue;
    /* construire m f_ij */
    int L = 0; ensure(n + 2);
    for (int k = 0; k < n; k++) {
      int a = i * n + k, b = N * n + k * N + j, u[40], q = 0, ia = 0, ib = 0, t = 0;
      while (t < d || !ia || !ib) {
        if (!ia && (t >= d || a <= cm[c][t])) { u[q++] = a; ia = 1; }
        else if (ia && !ib && (t >= d || b <= cm[c][t])) { u[q++] = b; ib = 1; }
        else u[q++] = cm[c][t++];
      }
      buf1[L].r = monid(cle(u, d + 2), d + 2); buf1[L].c = 1; L++;
    }
    if (i == j) { buf1[L].r = monid(cle(cm[c], d), d); buf1[L].c = P - 1; L++; }
    if (nmon > pcap) { long long np2 = pcap; while (np2 < nmon) np2 *= 2; piv = realloc(piv, np2 * sizeof(vec*)); memset(piv + pcap, 0, (np2 - pcap) * sizeof(vec*)); pcap = np2; }
    qsort(buf1, L, sizeof(ent), cmp_ent);
    /* fusion des doublons éventuels */
    { int q = 0; for (int t = 0; t < L; t++) { if (q && buf1[q-1].r == buf1[t].r) { buf1[q-1].c = (buf1[q-1].c + buf1[t].c) % P; } else buf1[q++] = buf1[t]; }
      int q2 = 0; for (int t = 0; t < q; t++) if (buf1[t].c) buf1[q2++] = buf1[t]; L = q2; }
    int nh = 0;
    while (L > 0) {
      int32_t top = buf1[0].r; vec *pv = (top < pcap) ? piv[top] : NULL;
      if (!pv) break;
      /* pivots normalisés : coefficient de tête 1 */
      int f = buf1[0].c;
      if (nh >= hcap) { hcap *= 2; hr = realloc(hr, sizeof(int32_t) * hcap); hf = realloc(hf, sizeof(int32_t) * hcap); }
      hr[nh] = top; hf[nh] = f; nh++;
      ensure(L + pv->len);
      int a = 0, b = 0, q = 0;
      while (a < L || b < pv->len) {
        if (b >= pv->len || (a < L && cmp_ord(buf1[a].r, pv->e[b].r) < 0)) buf2[q++] = buf1[a++];
        else if (a >= L || cmp_ord(buf1[a].r, pv->e[b].r) > 0) { buf2[q].r = pv->e[b].r; buf2[q].c = (int)((long long)(P - f) * pv->e[b].c % P); if (buf2[q].c) q++; b++; }
        else { int v = (int)((buf1[a].c + (long long)(P - f) * pv->e[b].c) % P); if (v) { buf2[q].r = buf1[a].r; buf2[q].c = v; q++; } a++; b++; }
      }
      ent *tmp = buf1; buf1 = buf2; buf2 = tmp; L = q;
    }
    if (L == 0) continue;
    /* nouveau pivot : normaliser */
    int inv = 1, base = buf1[0].c; { long long r = 1, x = base, e = P - 2; while (e) { if (e & 1) r = r * x % P; x = x * x % P; e >>= 1; } inv = (int)r; }
    vec *nv = malloc(sizeof(vec)); nv->len = L; nv->e = malloc(sizeof(ent) * L); nv->col = (int)c;
    for (int t = 0; t < L; t++) { nv->e[t].r = buf1[t].r; nv->e[t].c = (int)((long long)buf1[t].c * inv % P); }
    /* historique : v_final = inv * (col - sum hf * pivot_hr) */
    nv->nh = nh; nv->hr = malloc(sizeof(int32_t) * (nh + 1)); nv->hf = malloc(sizeof(int32_t) * (nh + 1));
    memcpy(nv->hr, hr, sizeof(int32_t) * nh); memcpy(nv->hf, hf, sizeof(int32_t) * nh);
    nv->hf[nh] = inv; /* facteur de normalisation, rangé après */
    piv[buf1[0].r] = nv; npiv++;
    if (npiv > cap_op) { cap_op = cap_op ? cap_op * 2 : 1 << 20; ordre_piv = realloc(ordre_piv, cap_op * sizeof(vec*)); }
    ordre_piv[npiv - 1] = nv;
    if (buf1[0].r == un) { trouve = 1; final = nv;
      fprintf(stderr, "1 est pivot après %lld colonnes ; %lld monômes ; %.1f s\n", c + 1, nmon, (double)(clock() - t0) / CLOCKS_PER_SEC); }
    if ((c + 1) % 100000 == 0) fprintf(stderr, "  %lld colonnes, %lld pivots, %lld monômes, %.1f s\n", c + 1, npiv, nmon, (double)(clock() - t0) / CLOCKS_PER_SEC);
  }
  fclose(fh);
  FILE *out = fopen(argv[2], "w");
  if (trouve) {
    /* coefficient de chaque pivot dans la combinaison ; parcours dans l'ordre inverse de création */
    long long np = npiv; int *acc = calloc(np, sizeof(int)); int *colcoef = calloc(nbcol, sizeof(int));
    /* index des pivots par adresse : on stocke la position dans ordre_piv via une table ligne -> rang */
    int32_t *rang = malloc(sizeof(int32_t) * (nmon + 1)); for (long long t = 0; t < nmon; t++) rang[t] = -1;
    for (long long t = 0; t < np; t++) rang[ordre_piv[t]->e[0].r] = (int32_t)t;
    acc[rang[final->e[0].r]] = 1;
    for (long long t = np - 1; t >= 0; t--) {
      if (!acc[t]) continue;
      vec *v = ordre_piv[t]; long long a = (long long)acc[t] * v->hf[v->nh] % P; /* a * col - a * sum hf * pivot */
      colcoef[v->col] = (int)((colcoef[v->col] + a) % P);
      for (int s = 0; s < v->nh; s++) { int32_t rr = rang[v->hr[s]]; acc[rr] = (int)((acc[rr] + (long long)(P - a) * v->hf[s]) % P); }
    }
    long long nt = 0; for (long long c = 0; c < nbcol; c++) if (colcoef[c]) nt++;
    fprintf(out, "certificat %d %d %d %d %lld\n", n, N, P, D, nt);
    for (long long c = 0; c < nbcol; c++) if (colcoef[c]) {
      fprintf(out, "%d %d %d %d", ci[c], cj[c], colcoef[c], cd[c]); for (int t = 0; t < cd[c]; t++) fprintf(out, " %d", cm[c][t]); fprintf(out, "\n"); }
    fprintf(stderr, "certificat : %lld termes ; %.1f s\n", nt, (double)(clock() - t0) / CLOCKS_PER_SEC);
  } else {
    /* témoin par remontée : L(1) = 1, L(non pivot) = 0, L(pivot) = -sum des autres */
    int *Lv = calloc(nmon, sizeof(int)); Lv[un] = 1;
    int32_t *ids = malloc(sizeof(int32_t) * nmon); long long q = 0; for (long long t = 0; t < nmon; t++) if (t < pcap && piv[t]) ids[q++] = (int32_t)t;
    /* tri croissant par ordre */
    qsort(ids, q, sizeof(int32_t), cmp_inc);
    for (long long t = 0; t < q; t++) { vec *v = piv[ids[t]]; long long s = 0; for (int u = 1; u < v->len; u++) s += (long long)v->e[u].c * Lv[v->e[u].r]; Lv[ids[t]] = (int)((P - s % P) % P); }
    long long ns = 0; for (long long t = 0; t < nmon; t++) if (Lv[t]) ns++;
    /* décodage des clés */
    u128 *keyof = malloc(sizeof(u128) * nmon); for (uint64_t h = 0; h < mcap; h++) if (mid[h] >= 0) keyof[mid[h]] = mk[h];
    fprintf(out, "%d %d %d %lld %d\n", n, P, D - 2, ns, N);
    for (long long t = 0; t < nmon; t++) if (Lv[t]) {
      int d = (int)(ordre_de[t] >> 112); u128 k = keyof[t]; int m[40];
      for (int s = d - 1; s >= 0; s--) { m[s] = (int)(k & 0xff) - 1; k >>= 8; }
      fprintf(out, "%d %d", Lv[t], d); for (int s = 0; s < d; s++) fprintf(out, " %d", m[s]); fprintf(out, "\n"); }
    fprintf(stderr, "pas de certificat ; témoin de support %lld ; %.1f s\n", ns, (double)(clock() - t0) / CLOCKS_PER_SEC);
  }
  fclose(out);
  return 0;
}
