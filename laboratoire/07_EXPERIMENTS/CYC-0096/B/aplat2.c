/* CYC-0096, B : préfiltre exhaustif au format 2x2x2x2 sur F_q (q premier).
 * Énumère les q^16 tenseurs, garde ceux dont les trois aplatissements 4x4 (12|34, 13|24, 14|23)
 * sont de rang <= 2 sur F_q (le rang ne change pas par extension ; les aplatissements 1|234 etc.
 * sont 2x8, de rang <= 2 d'office). Écrit chaque tenseur gardé en base q sur 16 chiffres,
 * indice i = a1 + 2 a2 + 4 a3 + 8 a4 (a_t in {0,1}).
 * Usage : aplat2 q > fichier ; compilation : cc -O2 -o aplat2 aplat2.c
 */
#include <stdio.h>
#include <stdlib.h>

static int q;

static int rang4(int M[4][4]) {
  int A[4][4], r = 0;
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) A[i][j] = M[i][j];
  for (int c = 0; c < 4 && r < 4; c++) {
    int k = -1;
    for (int i = r; i < 4; i++) if (A[i][c]) { k = i; break; }
    if (k < 0) continue;
    for (int j = 0; j < 4; j++) { int t = A[r][j]; A[r][j] = A[k][j]; A[k][j] = t; }
    int inv = 1; while ((A[r][c] * inv) % q != 1) inv++;
    for (int j = 0; j < 4; j++) A[r][j] = (A[r][j] * inv) % q;
    for (int i = 0; i < 4; i++) if (i != r && A[i][c]) {
      int f = A[i][c];
      for (int j = 0; j < 4; j++) A[i][j] = ((A[i][j] - f * A[r][j]) % q + q) % q;
    }
    r++;
  }
  return r;
}

int main(int argc, char **argv) {
  q = atoi(argv[1]);
  long long N = 1; for (int i = 0; i < 16; i++) N *= q;
  int T[16];
  /* paires de modes (s, u) | reste (v, w) */
  int P[3][4] = {{0,1,2,3},{0,2,1,3},{0,3,1,2}};
  long long garde = 0;
  for (long long x = 0; x < N; x++) {
    long long y = x;
    for (int i = 0; i < 16; i++) { T[i] = y % q; y /= q; }
    int ok = 1;
    for (int f = 0; f < 3 && ok; f++) {
      int M[4][4];
      for (int i = 0; i < 16; i++) {
        int a[4]; for (int t = 0; t < 4; t++) a[t] = (i >> t) & 1;
        int r = a[P[f][0]] + 2 * a[P[f][1]], c = a[P[f][2]] + 2 * a[P[f][3]];
        M[r][c] = T[i];
      }
      if (rang4(M) > 2) ok = 0;
    }
    if (ok) {
      garde++;
      for (int i = 0; i < 16; i++) putchar('0' + T[i]);
      putchar('\n');
    }
  }
  fprintf(stderr, "q=%d : %lld tenseurs, %lld gardés\n", q, N, garde);
  return 0;
}
