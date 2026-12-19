/* CYC-0098 · expérimentateur · contrôle brut d'un témoin dual, sur TOUS les monômes.
 *
 * Lit un témoin au format canonique (voir conv.py) : « n N p Dp taille » puis « valeur d v1..vd ».
 * Énumère tous les monômes m de degré <= Dp - 2 en les 2nN variables (sans graduation, sans
 * symétrie), et pour chaque couple (i, j) calcule L(m f_ij) = sum_k L(m x_ik y_kj) - delta_ij L(m),
 * avec f_ij reconstruit à partir de n et N. Exige L(1) != 0 et aucune valeur non nulle.
 * p = 0 : valeurs entières exactes (64 bits ; les témoins entiers contrôlés ici sont petits).
 * Usage : ./brut fichier
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unsigned __int128 u128;
static int n, N, P, Dp, NV;
static u128 *hk; static long long *hv; static unsigned char *hu; static uint64_t hmask;
static long long nmonos = 0, nproduits = 0, echecs = 0;

static uint64_t hachage(u128 k) {
  uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64);
  uint64_t h = a ^ (b * 0x9E3779B97F4A7C15ULL);
  h ^= h >> 31; h *= 0xD6E8FEB86659FD93ULL; h ^= h >> 32; return h;
}
static u128 cle(const int *v, int d) { u128 k = 0; for (int t = 0; t < d; t++) k = (k << 8) | (u128)(unsigned)(v[t] + 1); return k; }
static long long valeur(const int *v, int d) {
  u128 k = cle(v, d); uint64_t s = hachage(k) & hmask;
  while (hu[s]) { if (hk[s] == k) return hv[s]; s = (s + 1) & hmask; }
  return 0;
}
static void inserer(const int *v, int d, long long c) {
  u128 k = cle(v, d); uint64_t s = hachage(k) & hmask;
  while (hu[s] && hk[s] != k) s = (s + 1) & hmask;
  if (!hu[s]) { hu[s] = 1; hk[s] = k; hv[s] = 0; }
  hv[s] += c; if (P) hv[s] = ((hv[s] % P) + P) % P;
}
static int cmpint(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

static int m[24];
static void controler(int d) {
  nmonos++;
  int u[24];
  for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) {
    long long tot = 0;
    for (int k = 0; k < n; k++) {
      int a = i * n + k, b = N * n + k * N + j;
      /* insertion triée de a et b dans m */
      int q = 0, s = 0, ia = 0, ib = 0;
      int lo = a < b ? a : b, hi = a < b ? b : a;
      while (s < d || !ia || !ib) {
        if (!ia && (s >= d || lo <= m[s])) { u[q++] = lo; ia = 1; }
        else if (ia && !ib && (s >= d || hi <= m[s])) { u[q++] = hi; ib = 1; }
        else u[q++] = m[s++];
      }
      tot += valeur(u, d + 2); nproduits++;
    }
    if (i == j) tot -= valeur(m, d);
    if (P) tot = ((tot % P) + P) % P;
    if (tot) echecs++;
  }
}
static void enumerer(int d, int debut, int dmax) {
  controler(d);
  if (d == dmax) return;
  for (int v = debut; v < NV; v++) { m[d] = v; enumerer(d + 1, v, dmax); }
}

int main(int argc, char **argv) {
  FILE *fh = fopen(argv[1], "r"); long long t;
  if (!fh || fscanf(fh, "%d %d %d %d %lld", &n, &N, &P, &Dp, &t) != 5) { fprintf(stderr, "en-tête\n"); return 2; }
  NV = 2 * n * N;
  uint64_t cap = 1; while (cap < (uint64_t)(4 * t + 64)) cap <<= 1; hmask = cap - 1;
  hk = malloc(cap * sizeof(u128)); hv = malloc(cap * sizeof(long long)); hu = calloc(cap, 1);
  int degmax = 0;
  for (long long r = 0; r < t; r++) {
    long long v; int d, w[24];
    if (fscanf(fh, "%lld %d", &v, &d) != 2 || d > 20) { fprintf(stderr, "lecture\n"); return 2; }
    for (int q = 0; q < d; q++) if (fscanf(fh, "%d", &w[q]) != 1) return 2;
    qsort(w, d, sizeof(int), cmpint);
    if (d > degmax) degmax = d;
    inserer(w, d, v);
  }
  fclose(fh);
  long long un = valeur(m, 0);
  enumerer(0, 0, Dp - 2);
  int ok = un != 0 && echecs == 0 && degmax <= Dp;
  printf("{\"fichier\": \"%s\", \"n\": %d, \"N\": %d, \"p\": %d, \"Dp\": %d, \"support\": %lld, \"L(1)\": %lld, "
         "\"monomes_m\": %lld, \"produits\": %lld, \"echecs\": %lld, \"verdict\": \"%s\"}\n",
         argv[1], n, N, P, Dp, t, un, nmonos, nproduits, echecs, ok ? "VERIFIE" : "REJETE");
  return ok ? 0 : 1;
}
