/* CYC-0098 · B · vérification exacte d'un certificat modulo p, en C (gros certificats).
 *
 * Entrée (texte) : "n N p D nb" puis nb lignes "i j coef d v1 ... vd" (terme coef * m de g_{ij} ;
 * indices de variables x_{i,k} = i*n + k, y_{k,j} = N*n + k*N + j). Les équations
 * f_{ij} = sum_k x_{ik} y_{kj} - delta_{ij} sont reconstruites ici à partir de n et N.
 * Le programme développe sum g_{ij} f_{ij} en B passes (partition des monômes produits par
 * hachage, pour tenir en mémoire) et exige : somme = 1, et deg(m) + 2 <= D pour tout terme.
 * Usage : ./verif_cert fichier.txt [B]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 u128;
static uint64_t hh(u128 k) { uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64);
  uint64_t h = a * 0x9E3779B97F4A7C15ULL ^ (b + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
  h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32; return h; }
static u128 cle(const int *m, int d) { u128 k = 0; for (int t = 0; t < d; t++) k = (k << 8) | (u128)(m[t] + 1); return k; }

int main(int argc, char **argv) {
  int n, N, P, D; long long nb;
  FILE *fh = fopen(argv[1], "r");
  if (fscanf(fh, "%d %d %d %d %lld", &n, &N, &P, &D, &nb) != 5) return 1;
  int B = argc > 2 ? atoi(argv[2]) : 1;
  int *ti = malloc(sizeof(int) * nb), *tj = malloc(sizeof(int) * nb), *tc = malloc(sizeof(int) * nb), *td = malloc(sizeof(int) * nb);
  long long *off = malloc(sizeof(long long) * (nb + 1)); long long cap = nb * 10 + 16, used = 0; int *vars = malloc(sizeof(int) * cap);
  int degmax = 0;
  for (long long t = 0; t < nb; t++) {
    if (fscanf(fh, "%d %d %d %d", &ti[t], &tj[t], &tc[t], &td[t]) != 4) { fprintf(stderr, "lecture\n"); return 1; }
    if (ti[t] < 0 || ti[t] >= N || tj[t] < 0 || tj[t] >= N) { fprintf(stderr, "indice hors bornes\n"); return 1; }
    if (used + td[t] + 2 > cap) { cap *= 2; vars = realloc(vars, sizeof(int) * cap); }
    off[t] = used;
    for (int q = 0; q < td[t]; q++) { if (fscanf(fh, "%d", &vars[used + q]) != 1) return 1; if (vars[used+q] < 0 || vars[used+q] >= 2*n*N) { fprintf(stderr, "variable hors bornes\n"); return 1; } }
    /* tri du monôme */
    int *m = vars + used; for (int a = 1; a < td[t]; a++) { int x = m[a], b = a - 1; while (b >= 0 && m[b] > x) { m[b+1] = m[b]; b--; } m[b+1] = x; }
    used += td[t];
    tc[t] = ((tc[t] % P) + P) % P;
    if (tc[t] && td[t] + 2 > degmax) degmax = td[t] + 2;
  }
  fclose(fh);
  long long ok_total = 1; long long nmon_tot = 0;
  for (int pass = 0; pass < B; pass++) {
    uint64_t hcap = 1; while (hcap < (uint64_t)(nb * (n + 1) * 2 / B + 64)) hcap <<= 1; uint64_t mask = hcap - 1;
    u128 *hk = malloc(hcap * sizeof(u128)); int *hv = malloc(hcap * sizeof(int)); unsigned char *hu = calloc(hcap, 1);
    for (long long t = 0; t < nb; t++) {
      if (!tc[t]) continue;
      int d = td[t]; int *m = vars + off[t];
      for (int k = 0; k <= n; k++) {
        int u[48], dd, c;
        if (k < n) {
          int a = ti[t] * n + k, b = N * n + k * N + tj[t];
          int q = 0, ia = 0, ib = 0, s = 0;
          while (s < d || !ia || !ib) {
            if (!ia && (s >= d || a <= m[s])) { u[q++] = a; ia = 1; }
            else if (ia && !ib && (s >= d || b <= m[s])) { u[q++] = b; ib = 1; }
            else u[q++] = m[s++];
          }
          dd = d + 2; c = tc[t];
        } else {
          if (ti[t] != tj[t]) continue;
          memcpy(u, m, sizeof(int) * d); dd = d; c = P - tc[t];
        }
        u128 key = cle(u, dd) ^ ((u128)dd << 120);
        uint64_t h = hh(key);
        if ((int)(h % B) != pass) continue;
        h &= mask;
        while (hu[h] && hk[h] != key) h = (h + 1) & mask;
        if (!hu[h]) { hu[h] = 1; hk[h] = key; hv[h] = 0; }
        hv[h] = (hv[h] + c) % P;
      }
    }
    u128 un = (u128)0;
    for (uint64_t h = 0; h < hcap; h++) if (hu[h]) {
      nmon_tot++;
      int attendu = (hk[h] == un) ? 1 : 0;
      if (hv[h] != attendu) { ok_total = 0; }
    }
    /* le monôme 1 doit apparaître avec la valeur 1 dans sa passe */
    { uint64_t h = hh(un); if ((int)(h % B) == pass) { h &= mask; while (hu[h] && hk[h] != un) h = (h + 1) & mask; if (!hu[h] || hv[h] != 1) ok_total = 0; } }
    free(hk); free(hv); free(hu);
  }
  printf("n=%d N=%d p=%d termes=%lld deg max g*f=%d (borne %d) monômes produits=%lld somme==1 : %s\n",
         n, N, P, nb, degmax, D, nmon_tot, ok_total ? "oui" : "non");
  printf((ok_total && degmax <= D) ? "VÉRIFIÉ\n" : "ÉCHEC\n");
  return (ok_total && degmax <= D) ? 0 : 1;
}
