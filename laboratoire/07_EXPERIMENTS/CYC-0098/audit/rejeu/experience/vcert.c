/* CYC-0098 · expérimentateur · vérification exacte d'un certificat du Nullstellensatz de XY = I_N.
 *
 * Écrit pour ce contrôle, sans reprendre de code des explorateurs.
 *
 * Entrée : format canonique de l'expérimentateur (produit par les convertisseurs conv_*.py) :
 *   ligne 1 : n N p D nb
 *   puis nb lignes : i j c d v1 ... vd     (un terme c * x^v de g_{ij})
 * Variables : x_{i,k} -> i*n + k (i < N, k < n) ; y_{k,j} -> N*n + k*N + j.
 * p premier, ou p = 0 pour l'arithmétique entière exacte (sur Z, donc sur Q).
 *
 * Le programme reconstruit f_{ij} = sum_k x_{ik} y_{kj} - delta_{ij} à partir de n et N seuls,
 * développe sum_{ij} g_{ij} f_{ij} en arithmétique exacte (mod p, ou entiers 128 bits avec
 * contrôle de débordement), et exige :
 *   (a) la somme vaut exactement 1 (constante 1, tout autre monôme de coefficient nul) ;
 *   (b) deg g_{ij} + 2 <= D pour tout terme de coefficient non nul (f_{ij} est de degré 2 exactement,
 *       donc deg(g f) = deg g + 2).
 * Le développement se fait en P passes (partition des monômes produits par le hachage).
 * Usage : ./vcert fichier [passes]
 * Sortie : une ligne JSON ; code de retour 0 si VÉRIFIÉ.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef __int128 i128;
typedef unsigned __int128 u128;

static uint64_t hachage(u128 k) {
  uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64);
  uint64_t h = a ^ (b * 0x9E3779B97F4A7C15ULL);
  h ^= h >> 31; h *= 0xD6E8FEB86659FD93ULL; h ^= h >> 32; h *= 0xD6E8FEB86659FD93ULL; h ^= h >> 32;
  return h;
}

/* monôme trié -> clé : 8 bits par variable (indice + 1), au plus 16 variables */
static u128 cle(const int *v, int d) {
  u128 k = 0;
  for (int t = 0; t < d; t++) k = (k << 8) | (u128)(unsigned)(v[t] + 1);
  return k;
}

static int cmpint(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage : vcert fichier [passes]\n"); return 2; }
  int n, N, P, D; long long nb;
  FILE *fh = fopen(argv[1], "r");
  if (!fh) { perror("ouverture"); return 2; }
  if (fscanf(fh, "%d %d %d %d %lld", &n, &N, &P, &D, &nb) != 5) { fprintf(stderr, "en-tête\n"); return 2; }
  int passes = argc > 2 ? atoi(argv[2]) : 1;
  int NV = 2 * n * N;
  if (NV > 254) { fprintf(stderr, "trop de variables\n"); return 2; }
  int *ti = malloc(sizeof(int) * nb), *tj = malloc(sizeof(int) * nb), *td = malloc(sizeof(int) * nb);
  long long *tc = malloc(sizeof(long long) * nb);
  long long *off = malloc(sizeof(long long) * (nb + 1));
  long long cap = nb * 8 + 64, used = 0;
  int *vars = malloc(sizeof(int) * cap);
  int degmax = 0; long long nonnuls = 0;
  for (long long t = 0; t < nb; t++) {
    long long c;
    if (fscanf(fh, "%d %d %lld %d", &ti[t], &tj[t], &c, &td[t]) != 4) { fprintf(stderr, "lecture terme %lld\n", t); return 2; }
    if (ti[t] < 0 || ti[t] >= N || tj[t] < 0 || tj[t] >= N || td[t] < 0 || td[t] > 14) { fprintf(stderr, "terme hors bornes %lld\n", t); return 2; }
    if (used + td[t] + 4 > cap) { cap *= 2; vars = realloc(vars, sizeof(int) * cap); }
    off[t] = used;
    for (int q = 0; q < td[t]; q++) {
      if (fscanf(fh, "%d", &vars[used + q]) != 1) { fprintf(stderr, "lecture variable\n"); return 2; }
      if (vars[used + q] < 0 || vars[used + q] >= NV) { fprintf(stderr, "variable hors bornes\n"); return 2; }
    }
    qsort(vars + used, td[t], sizeof(int), cmpint);
    used += td[t];
    if (P) { c %= P; if (c < 0) c += P; }
    tc[t] = c;
    if (c) { nonnuls++; if (td[t] + 2 > degmax) degmax = td[t] + 2; }
  }
  off[nb] = used;
  fclose(fh);

  long long nmonos = 0, mauvais = 0; int debord = 0; i128 constante = 0;
  for (int pass = 0; pass < passes; pass++) {
    uint64_t hcap = 1;
    while (hcap < (uint64_t)((nonnuls * (n + 1)) / passes * 2 + 1024)) hcap <<= 1;
    uint64_t mask = hcap - 1;
    u128 *hk = malloc(hcap * sizeof(u128));
    i128 *hv = malloc(hcap * sizeof(i128));
    unsigned char *hu = calloc(hcap, 1);
    if (!hk || !hv || !hu) { fprintf(stderr, "mémoire\n"); return 2; }
    for (long long t = 0; t < nb; t++) {
      if (!tc[t]) continue;
      int d = td[t]; int *m = vars + off[t];
      for (int k = 0; k <= n; k++) {
        int u[20]; int dd; i128 c;
        if (k < n) {
          int a = ti[t] * n + k, b = N * n + k * N + tj[t];
          for (int q = 0; q < d; q++) u[q] = m[q];
          u[d] = a; u[d + 1] = b; dd = d + 2;
          /* insertion triée des deux nouvelles variables */
          for (int z = d; z < dd; z++) { int x = u[z], w = z - 1; while (w >= 0 && u[w] > x) { u[w + 1] = u[w]; w--; } u[w + 1] = x; }
          c = tc[t];
        } else {
          if (ti[t] != tj[t]) continue;
          for (int q = 0; q < d; q++) u[q] = m[q];
          dd = d; c = -(i128)tc[t];
        }
        u128 key = cle(u, dd);
        uint64_t h = hachage(key);
        if (passes > 1 && (int)((h >> 40) % (uint64_t)passes) != pass) continue;
        uint64_t s = h & mask;
        while (hu[s] && hk[s] != key) s = (s + 1) & mask;
        if (!hu[s]) { hu[s] = 1; hk[s] = key; hv[s] = 0; }
        if (P) { long long v = (long long)(hv[s] + c) % P; if (v < 0) v += P; hv[s] = v; }
        else {
          hv[s] += c;
          if (hv[s] > ((i128)1 << 120) || hv[s] < -((i128)1 << 120)) debord = 1;
        }
      }
    }
    for (uint64_t s = 0; s < hcap; s++) {
      if (!hu[s]) continue;
      nmonos++;
      if (hk[s] == 0) { constante = hv[s]; if (hv[s] != 1) mauvais++; }
      else if (hv[s] != 0) mauvais++;
    }
    free(hk); free(hv); free(hu);
  }
  int vu_constante = 1;
  /* si la constante n'apparaît jamais, la somme ne vaut pas 1 */
  {
    /* recompte : la constante n'est produite que par les termes constants de g_ii */
    int trouve = 0;
    for (long long t = 0; t < nb; t++) if (tc[t] && td[t] == 0 && ti[t] == tj[t]) trouve = 1;
    vu_constante = trouve;
  }
  int deg_ok = degmax <= D;
  int somme_ok = (mauvais == 0) && vu_constante && !debord;
  int ok = deg_ok && somme_ok;
  printf("{\"fichier\": \"%s\", \"n\": %d, \"N\": %d, \"p\": %d, \"D\": %d, \"termes\": %lld, \"termes_non_nuls\": %lld, "
         "\"deg_max_gf\": %d, \"monomes_produits\": %lld, \"monomes_en_defaut\": %lld, \"constante\": %lld, \"debordement\": %d, "
         "\"verdict\": \"%s\"}\n",
         argv[1], n, N, P, D, nb, nonnuls, degmax, nmonos, mauvais, (long long)constante, debord,
         ok ? "VERIFIE" : "REJETE");
  return ok ? 0 : 1;
}
