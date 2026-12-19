/* Relance : cc -O2 -o bin/e2_pzm e2_pzm.c && bin/e2_pzm m n mode [tranche nbtranches]
   mode = full : tous les points de P(Z_m)^{2n} ;
   mode = red  : représentants (voir plus bas) ; m <= 7, n <= 4.
   Calcule le maximum de |D(z)|, l'histogramme de |D(z)| et un point qui réalise le maximum.
   Ordre naturel de P(Z_m) : x <= y ssi x inclus dans y. D(z) = {a : u_a^2 non inclus dans H}.
   Réduction (mode red) : |D(z)| est invariant
     (i) par échange des deux rails d'une coordonnée (translate D(z)),
     (ii) par permutation des coordonnées (permute les indices),
     (iii) par translation des deux rails d'une coordonnée i par un même t_i de Z_m
           (u_a devient u_a + T, H devient H + 2T, u_a^2 devient u_a^2 + 2T, T = somme des t_i ;
            x -> x + 2T est une bijection qui respecte l'inclusion).
   On énumère donc une paire canonique par orbite de (i)+(iii), et les multi-ensembles de n
   paires canoniques. Le mode red ne sert qu'à aller plus loin ; il est recoupé au mode full. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int m, n, N, K;
static unsigned char mul[128][128];
static long long hist[17];
static int best = -1;
static int bestz[8];
static int rot(int x, int t) { int r = 0; for (int a = 0; a < m; a++) if (x >> a & 1) r |= 1 << ((a + t) % m); return r; }
static int z[8];
static int evalD(void) {
  int u[16];
  for (int a = 0; a < N; a++) {
    int v = 1; /* {0} */
    for (int i = 0; i < n; i++) v = mul[v][z[2 * i + ((a >> (n - 1 - i)) & 1)]];
    u[a] = v;
  }
  int h = 0;
  for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) h |= mul[u[a]][u[b]];
  int c = 0;
  for (int a = 0; a < N; a++) if (mul[u[a]][u[a]] & ~h) c++;
  return c;
}
static void note(int c) {
  hist[c]++;
  if (c > best) { best = c; memcpy(bestz, z, sizeof(z)); }
}
int main(int argc, char **argv) {
  m = atoi(argv[1]); n = atoi(argv[2]); N = 1 << n; K = 1 << m;
  int red = strcmp(argv[3], "red") == 0;
  long long tr = argc > 4 ? atoll(argv[4]) : 0, ntr = argc > 5 ? atoll(argv[5]) : 1;
  for (int x = 0; x < K; x++) for (int y = 0; y < K; y++) {
    int r = 0;
    for (int a = 0; a < m; a++) if (x >> a & 1) for (int b = 0; b < m; b++) if (y >> b & 1) r |= 1 << ((a + b) % m);
    mul[x][y] = r;
  }
  if (!red) {
    long long tot = 1; for (int i = 0; i < 2 * n; i++) tot *= K;
    long long deb = tot / ntr * tr, fin = (tr == ntr - 1) ? tot : tot / ntr * (tr + 1);
    for (long long p = deb; p < fin; p++) {
      long long q = p; for (int i = 0; i < 2 * n; i++) { z[i] = q % K; q /= K; }
      note(evalD());
    }
  } else {
    /* paires canoniques */
    int *rep0 = malloc(sizeof(int) * K * K), *rep1 = malloc(sizeof(int) * K * K); int R = 0;
    for (int x = 0; x < K; x++) for (int y = 0; y < K; y++) {
      int code = x * K + y, mn = code;
      for (int t = 0; t < m; t++) {
        int a = rot(x, t), b = rot(y, t);
        if (a * K + b < mn) mn = a * K + b;
        if (b * K + a < mn) mn = b * K + a;
      }
      if (mn == code) { rep0[R] = x; rep1[R] = y; R++; }
    }
    fprintf(stderr, "paires canoniques : %d\n", R);
    int idx[4] = {0, 0, 0, 0};
    long long cnt = 0;
    /* multi-ensembles i1 <= i2 <= ... <= in */
    for (;;) {
      if (cnt % ntr == tr) {
        for (int i = 0; i < n; i++) { z[2 * i] = rep0[idx[i]]; z[2 * i + 1] = rep1[idx[i]]; }
        note(evalD());
      }
      cnt++;
      int i = n - 1;
      while (i >= 0 && idx[i] == R - 1) i--;
      if (i < 0) break;
      idx[i]++;
      for (int j = i + 1; j < n; j++) idx[j] = idx[i];
    }
  }
  printf("m=%d n=%d mode=%s tranche=%lld/%lld max|D|=%d histo:", m, n, argv[3], tr, ntr, best);
  for (int c = 0; c <= N; c++) if (hist[c]) printf(" %d:%lld", c, hist[c]);
  printf(" ; point max :");
  for (int i = 0; i < 2 * n; i++) { printf(" {"); int f = 1; for (int a = 0; a < m; a++) if (bestz[i] >> a & 1) { printf(f ? "%d" : ",%d", a); f = 0; } printf("}"); }
  printf("\n");
  return 0;
}
