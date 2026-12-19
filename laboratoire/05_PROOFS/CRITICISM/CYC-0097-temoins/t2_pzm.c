/* P(Z_m) : max |D(z)| exhaustif ou par échantillon. Usage : t2_pzm m n mode(0=exhaustif,1=aléatoire) nb graine */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int m, n, S; static unsigned MUL[64][64];
static uint64_t rs;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static unsigned sq(unsigned x){ return MUL[x][x]; }
static int countD(const unsigned *z, int *Dset){
  int N = 1 << n; unsigned u[64];
  for (int a = 0; a < N; a++){ unsigned r = 1; for (int i = 0; i < n; i++){ r = MUL[r][z[2*i + ((a>>i)&1)]]; } u[a] = r; }
  unsigned H = 0;
  for (int a = 0; a < N; a++) if (u[a]) for (int b = a+1; b < N; b++) if (u[b]) H |= MUL[u[a]][u[b]];
  int c = 0; for (int a = 0; a < N; a++){ if ((sq(u[a]) & ~H) != 0){ if (Dset) Dset[c] = a; c++; } }
  return c;
}
int main(int argc, char **argv){
  m = atoi(argv[1]); n = atoi(argv[2]); int mode = atoi(argv[3]); long long nb = atoll(argv[4]); rs = (uint64_t)atoll(argv[5]) * 2654435761ULL + 12345;
  S = 1 << m;
  for (int x = 0; x < S; x++) for (int y = 0; y < S; y++){ unsigned r = 0; for (int a = 0; a < m; a++) if (x>>a&1) for (int b = 0; b < m; b++) if (y>>b&1) r |= 1u << ((a+b)%m); MUL[x][y] = r; }
  unsigned z[32]; long long hist[65] = {0}; int best = 0; unsigned bz[32];
  if (mode == 0){
    long long tot = 1; for (int i = 0; i < 2*n; i++) tot *= S;
    for (long long k = 0; k < tot; k++){ long long t = k; for (int i = 0; i < 2*n; i++){ z[i] = t % S; t /= S; }
      int c = countD(z, NULL); hist[c]++; if (c > best){ best = c; for (int i=0;i<2*n;i++) bz[i]=z[i]; } }
  } else if (mode == 1) {
    for (long long k = 0; k < nb; k++){ for (int i = 0; i < 2*n; i++) z[i] = rnd() % S;
      int c = countD(z, NULL); hist[c]++; if (c > best){ best = c; for (int i=0;i<2*n;i++) bz[i]=z[i]; } }
  } else { /* recherche locale : maximiser |D| puis une fonction de score */
    for (long long k = 0; k < nb; k++){
      for (int i = 0; i < 2*n; i++) z[i] = rnd() % S;
      int c = countD(z, NULL);
      for (int it = 0; it < 4000; it++){ int i = rnd() % (2*n); unsigned old = z[i]; z[i] = rnd() % S; int c2 = countD(z, NULL); if (c2 >= c) c = c2; else z[i] = old; }
      hist[c]++; if (c > best){ best = c; for (int i=0;i<2*n;i++) bz[i]=z[i]; }
    }
  }
  printf("P(Z%d) n=%d mode=%d : max|D| = %d ; histogramme :", m, n, mode, best);
  for (int c = 0; c <= 64; c++) if (hist[c]) printf(" %d:%lld", c, hist[c]);
  printf(" ; témoin :"); for (int i = 0; i < 2*n; i++) printf(" %u", bz[i]); printf("\n");
  return 0;
}
