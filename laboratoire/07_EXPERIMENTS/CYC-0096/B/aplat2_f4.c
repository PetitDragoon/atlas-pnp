/* CYC-0096, B : préfiltre exhaustif au format 2x2x2x2 sur F_4 = F_2[w]/(w^2+w+1).
 * Éléments 0, 1, 2 = w, 3 = w + 1 ; addition = ou exclusif.
 * Garde les tenseurs dont les trois aplatissements 4x4 sont de rang <= 2 ; les écrit en
 * 16 chiffres 0..3, indice i = a1 + 2 a2 + 4 a3 + 8 a4.
 * Force brute sur les 4^16 tenseurs (sortie anticipée au premier aplatissement de rang > 2).
 * Usage : aplat2_f4 > fichier ; compilation : cc -O2 -o aplat2_f4 aplat2_f4.c
 */
#include <stdio.h>
#include <stdlib.h>

static const int MUL[4][4] = {{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};
static const int INV[4] = {0,1,3,2};

static int rang(int nr, int nc, int M[4][4]) {
  int A[4][4], r = 0;
  for (int i = 0; i < nr; i++) for (int j = 0; j < nc; j++) A[i][j] = M[i][j];
  for (int c = 0; c < nc && r < nr; c++) {
    int k = -1;
    for (int i = r; i < nr; i++) if (A[i][c]) { k = i; break; }
    if (k < 0) continue;
    for (int j = 0; j < nc; j++) { int t = A[r][j]; A[r][j] = A[k][j]; A[k][j] = t; }
    int iv = INV[A[r][c]];
    for (int j = 0; j < nc; j++) A[r][j] = MUL[A[r][j]][iv];
    for (int i = 0; i < nr; i++) if (i != r && A[i][c]) {
      int f = A[i][c];
      for (int j = 0; j < nc; j++) A[i][j] ^= MUL[f][A[r][j]];
    }
    r++;
  }
  return r;
}

int main(void) {
  int P[3][4] = {{0,1,2,3},{0,2,1,3},{0,3,1,2}};
  long long garde = 0;
  int T[16];
  for (int x = 0; x < 65536; x++) {
    for (int i = 0; i < 8; i++) T[i] = (x >> (2 * i)) & 3;
    for (int y = 0; y < 65536; y++) {
      for (int i = 0; i < 8; i++) T[8 + i] = (y >> (2 * i)) & 3;
      int bon = 1;
      for (int f = 0; f < 3 && bon; f++) {
        int M[4][4];
        for (int i = 0; i < 16; i++) {
          int a[4]; for (int t = 0; t < 4; t++) a[t] = (i >> t) & 1;
          M[a[P[f][0]] + 2 * a[P[f][1]]][a[P[f][2]] + 2 * a[P[f][3]]] = T[i];
        }
        if (rang(4, 4, M) > 2) bon = 0;
      }
      if (bon) {
        garde++;
        for (int i = 0; i < 16; i++) putchar('0' + T[i]);
        putchar('\n');
      }
    }
  }
  fprintf(stderr, "F_4 : 4^16 tenseurs, %lld gardés\n", garde);
  return 0;
}
