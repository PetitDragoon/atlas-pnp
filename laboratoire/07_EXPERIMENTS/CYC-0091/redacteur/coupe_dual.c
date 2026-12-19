/* CYC-0091, rédacteur : contrôle exhaustif du lemme de coupe sur le dual G*_{k,r}.
 * Sommets (i, j), 0 <= i <= r, j dans Z/n, n = 2k+1 ; arêtes : (0,j)(0,j+1) ; (i,j)(i+1,j+-1) ; (r,j)(r,j+2).
 * Pour tout S (on fixe le dernier sommet hors de S : la coupe est symétrique), b = |E(S)|,
 * s = min(|S|, N - |S|). On imprime, pour chaque b, le plus grand s, et l'on vérifie :
 *   (L1) b <= r+1  =>  s <= floor(b/2) (r+1)     (cas A de la preuve) ;
 *   (L2) b <= min(k, r)  =>  4 s <= N  (énoncé (b) avec beta = 1) ;
 * puis b* = plus petite coupe dont les deux côtés ont plus de N/4 sommets.
 * Usage : ./coupe_dual k r      (N = n(r+1) <= 30) */
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int k = atoi(argv[1]), r = atoi(argv[2]), n = 2 * k + 1, N = n * (r + 1);
    if (N > 30) { printf("N trop grand\n"); return 1; }
    int ea[200], eb[200], m = 0;
#define ID(i, j) ((i) * n + (((j) % n + n) % n))
    for (int j = 0; j < n; j++) { ea[m] = ID(0, j); eb[m++] = ID(0, j + 1); }
    for (int i = 0; i < r; i++) for (int j = 0; j < n; j++) {
        ea[m] = ID(i, j); eb[m++] = ID(i + 1, j + 1);
        ea[m] = ID(i, j); eb[m++] = ID(i + 1, j - 1);
    }
    for (int j = 0; j < n; j++) { ea[m] = ID(r, j); eb[m++] = ID(r, j + 2); }
    int maxs[200]; for (int b = 0; b < 200; b++) maxs[b] = -1;
    unsigned long tot = 1UL << (N - 1);
    for (unsigned long S = 0; S < tot; S++) {
        int b = 0;
        for (int e = 0; e < m; e++) b += ((S >> ea[e]) ^ (S >> eb[e])) & 1;
        int c = __builtin_popcountl(S); int s = c < N - c ? c : N - c;
        if (s > maxs[b]) maxs[b] = s;
    }
    int mn = k < r ? k : r, ok1 = 1, ok2 = 1, bstar = -1;
    printf("G*_{%d,%d} : N=%d, |E|=%d ; b : plus grand min(|S|,N-|S|)\n", k, r, N, m);
    for (int b = 0; b <= m; b++) if (maxs[b] >= 0) {
        printf("  b=%d : %d%s\n", b, maxs[b], 4 * maxs[b] > N ? "  (> N/4)" : "");
        if (b <= r + 1 && maxs[b] > (b / 2) * (r + 1)) ok1 = 0;
        if (b <= mn && 4 * maxs[b] > N) ok2 = 0;
        if (bstar < 0 && 4 * maxs[b] > N) bstar = b;
    }
    printf("  (L1) b <= r+1 => s <= floor(b/2)(r+1) : %s ; (L2) b <= min(k,r)=%d => s <= N/4 : %s ; b* = %d\n",
           ok1 ? "vrai" : "FAUX", mn, ok2 ? "vrai" : "FAUX", bstar);
    return !(ok1 && ok2);
}
