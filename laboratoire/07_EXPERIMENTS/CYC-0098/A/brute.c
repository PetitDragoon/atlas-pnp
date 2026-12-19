/* CYC-0098 · explorateur A : contrôle brut d'un témoin dual sur TOUS les monômes.
   Entrée (stdin) : "n N p D S" puis S lignes "deg v1 ... vdeg valeur" (indices de variables :
   x[i][k] -> i*n+k, y[k][j] -> N*n + k*N + j). Contrôle L(1) != 0 et L(m f_ij) = 0 mod p
   pour tout monôme m de degré <= D-2 en les 2nN variables et tout (i,j). Aucune graduation. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXD 16
typedef struct { uint64_t h; int deg; unsigned char v[MAXD]; int val; int used; } Ent;
static Ent *tab; static uint64_t cap;
static int n, N, p, D, NV;
static uint64_t hsh(const unsigned char *v, int d) {
  uint64_t h = 1469598103934665603ULL ^ (uint64_t)d;
  for (int i = 0; i < d; i++) { h ^= v[i] + 1; h *= 1099511628211ULL; h ^= h >> 29; }
  return h;
}
static void ins(const unsigned char *v, int d, int val) {
  uint64_t h = hsh(v, d), k = h & (cap - 1);
  while (tab[k].used) k = (k + 1) & (cap - 1);
  tab[k].used = 1; tab[k].h = h; tab[k].deg = d; memcpy(tab[k].v, v, d); tab[k].val = val;
}
static int get(const unsigned char *v, int d) {
  uint64_t h = hsh(v, d), k = h & (cap - 1);
  while (tab[k].used) {
    if (tab[k].h == h && tab[k].deg == d && !memcmp(tab[k].v, v, d)) return tab[k].val;
    k = (k + 1) & (cap - 1);
  }
  return 0;
}
static unsigned char m[MAXD]; static long long nmono = 0, nprod = 0, nbad = 0;
static int insert2(unsigned char *out, int d, int a, int b) { /* m + {a,b} trié, a<=b */
  int i = 0, o = 0, ia = 0, ib = 0;
  while (i < d || !ia || !ib) {
    int nxt = (i < d) ? m[i] : 1 << 20;
    int c = !ia ? a : (!ib ? b : 1 << 20);
    if (c <= nxt) { out[o++] = c; if (!ia) ia = 1; else ib = 1; }
    else out[o++] = m[i++];
  }
  return o;
}
static void check(int d) {
  nmono++;
  unsigned char buf[MAXD];
  int Lm = get(m, d);
  for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) {
    long s = 0;
    for (int k = 0; k < n; k++) {
      int a = i * n + k, b = N * n + k * N + j;
      int o = insert2(buf, d, a < b ? a : b, a < b ? b : a);
      s += get(buf, o); nprod++;
    }
    if (i == j) s -= Lm;
    if (((s % p) + p) % p) nbad++;
  }
}
static void rec(int d, int start) {
  check(d);
  if (d == D - 2) return;
  for (int v = start; v < NV; v++) { m[d] = v; rec(d + 1, v); }
}
int main(void) {
  int S;
  if (scanf("%d %d %d %d %d", &n, &N, &p, &D, &S) != 5) return 2;
  NV = 2 * n * N; cap = 1; while (cap < 4ULL * S + 16) cap <<= 1;
  tab = calloc(cap, sizeof(Ent));
  for (int s = 0; s < S; s++) {
    int d, val; unsigned char v[MAXD];
    if (scanf("%d", &d) != 1) return 2;
    for (int i = 0; i < d; i++) { int x; if (scanf("%d", &x) != 1) return 2; v[i] = x; }
    if (scanf("%d", &val) != 1) return 2;
    /* tri */
    for (int a = 0; a < d; a++) for (int b = a + 1; b < d; b++) if (v[b] < v[a]) { unsigned char t = v[a]; v[a] = v[b]; v[b] = t; }
    ins(v, d, ((val % p) + p) % p);
  }
  int L1 = get(m, 0);
  rec(0, 0);
  printf("{\"L(1)\": %d, \"monomes\": %lld, \"produits\": %lld, \"echecs\": %lld, \"ok\": %s}\n",
         L1, nmono, nprod, nbad, (L1 % p && nbad == 0) ? "true" : "false");
  return (L1 % p && nbad == 0) ? 0 : 1;
}
