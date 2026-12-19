/* CYC-0098 · expérimentateur · borne par blocs de C contre la plus grande part de Jordan de J_r ⊗ J_s.
 *
 * Pour p ∈ {2,3,5,7} et 1 <= r, s <= RMAX :
 *   - formule de C : N_p(r,s) = 1 + max{k : il existe i <= r-1, k-i <= s-1, C(k,i) ≢ 0 mod p} ;
 *   - calcul direct : indice de nilpotence (= taille de la plus grande part de Jordan) de
 *       S = A⊗I + I⊗B       (A = J_r(0), B = J_s(0), somme de nilpotents) et de
 *       U = (I+A)⊗(I+B) - I (bloc unipotent J_r(1) ⊗ J_s(1), moins l'identité),
 *     obtenu en formant les puissances M^k (matrices rs × rs denses mod p) jusqu'à M^k = 0.
 * Les binomiaux C(k,i) mod p sont calculés par le triangle de Pascal modulo p (pas par Lucas).
 * Usage : ./jordan [RMAX]   (défaut 20) ; affiche les désaccords et un résumé.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int binmod[200][200];

static int formule(int p, int r, int s) {
  int best = -1;
  for (int k = 0; k <= r + s - 2; k++)
    for (int i = 0; i <= r - 1 && i <= k; i++)
      if (k - i <= s - 1 && binmod[k][i] % p) { if (k > best) best = k; }
  return best + 1;
}

/* indice de nilpotence de M (dimension d, donnée par listes creuses) mod p */
static int indice(int p, int d, int nnz, const int *ri, const int *ci, const int *val) {
  unsigned char *V = calloc((size_t)d * d, 1), *W = malloc((size_t)d * d);
  for (int a = 0; a < d; a++) V[(size_t)a * d + a] = 1; /* M^0 = I */
  for (int k = 1; k <= 4 * d + 2; k++) {
    memset(W, 0, (size_t)d * d);
    /* W = M V : W[r][*] += M[r][c] V[c][*] */
    for (int t = 0; t < nnz; t++) {
      unsigned char *wr = W + (size_t)ri[t] * d, *vc = V + (size_t)ci[t] * d; int m = val[t];
      for (int z = 0; z < d; z++) wr[z] = (unsigned char)((wr[z] + m * vc[z]) % p);
    }
    int nul = 1;
    for (size_t z = 0; z < (size_t)d * d; z++) if (W[z]) { nul = 0; break; }
    unsigned char *tmp = V; V = W; W = tmp;
    if (nul) { free(V); free(W); return k; }
  }
  free(V); free(W); return -1;
}

int main(int argc, char **argv) {
  int RMAX = argc > 1 ? atoi(argv[1]) : 20;
  int premiers[4] = {2, 3, 5, 7};
  long long cas = 0, desaccords = 0, desaccords_U = 0, non_triviaux = 0;
  for (int q = 0; q < 4; q++) {
    int p = premiers[q];
    for (int a = 0; a < 200; a++) { binmod[a][0] = 1 % p; for (int b = 1; b <= a; b++) binmod[a][b] = (binmod[a-1][b-1] + (b <= a-1 ? binmod[a-1][b] : 0)) % p; for (int b = a + 1; b < 200; b++) binmod[a][b] = 0; }
    for (int r = 1; r <= RMAX; r++) for (int s = 1; s <= RMAX; s++) {
      int d = r * s;
      int *ri = malloc(sizeof(int) * 3 * d), *ci = malloc(sizeof(int) * 3 * d), *vv = malloc(sizeof(int) * 3 * d);
      int nS = 0, nU = 0;
      /* base e_i ⊗ e_j -> indice i*s + j ; A e_i = e_{i-1} (A[i-1][i] = 1) */
      for (int i = 0; i < r; i++) for (int j = 0; j < s; j++) {
        int col = i * s + j;
        if (i > 0) { ri[nS] = (i - 1) * s + j; ci[nS] = col; vv[nS] = 1; nS++; }
        if (j > 0) { ri[nS] = i * s + (j - 1); ci[nS] = col; vv[nS] = 1; nS++; }
      }
      int iS = indice(p, d, nS, ri, ci, vv);
      nU = nS;
      for (int i = 1; i < r; i++) for (int j = 1; j < s; j++) { ri[nU] = (i - 1) * s + (j - 1); ci[nU] = i * s + j; vv[nU] = 1; nU++; }
      int iU = indice(p, d, nU, ri, ci, vv);
      int f = formule(p, r, s);
      cas++;
      if (iS != r + s - 1) non_triviaux++; /* cas où la retenue de Lucas abaisse l'indice sous r + s - 1 */
      if (iS != f) { desaccords++; printf("DESACCORD p=%d r=%d s=%d formule=%d somme=%d\n", p, r, s, f, iS); }
      if (iU != f) { desaccords_U++; printf("DESACCORD-U p=%d r=%d s=%d formule=%d unipotent=%d\n", p, r, s, f, iU); }
      free(ri); free(ci); free(vv);
    }
  }
  printf("{\"RMAX\": %d, \"cas\": %lld, \"cas_sous_r_plus_s_moins_1\": %lld, \"desaccords_somme\": %lld, \"desaccords_unipotent\": %lld}\n", RMAX, cas, non_triviaux, desaccords, desaccords_U);
  return (desaccords || desaccords_U) ? 1 : 0;
}
