/* CYC-0091, contradicteur : contrôle exhaustif du lemme 6.3 sur le dual G*_{k,r}.
 * Code neuf. Le dual est lu dans duaux/dual_k_r.txt, écrit par surface.py à partir des faces
 * (et non à partir de la formule du § 5.3) : ligne 1 « k r N |E| », puis une arête par ligne.
 * Parcours de toutes les parties S (dernier sommet fixé hors de S) par code de Gray,
 * coupe b et taille c mises à jour à chaque bascule.
 * Pour chaque b : s_max(b) = plus grand min(|S|, N-|S|). Contrôles :
 *   (L1)  b <= r+1         =>  s <= (b/2)(r+1)
 *   (L2)  b <= min(k, r)   =>  4 s < N   (forme stricte, celle qu'exige la transitivité de BGIP)
 *   b*    = plus petite coupe avec 4 s > N   (définition du rédacteur)
 *   b*s   = plus petite coupe avec 4 s >= N  (seuil exact pour la forme stricte)
 *   et l'on teste l'hypothèse plus forte « b <= 2 min(k, r) => 4 s < N ».
 * Usage : ./coupes duaux/dual_k_r.txt */
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    FILE *fh = fopen(argv[1], "r");
    int k, r, N, M;
    if (fscanf(fh, "%d %d %d %d", &k, &r, &N, &M) != 4) return 2;
    int adj[64][8], deg[64] = {0};
    for (int e = 0; e < M; e++) {
        int a, b;
        if (fscanf(fh, "%d %d", &a, &b) != 2) return 2;
        adj[a][deg[a]++] = b; adj[b][deg[b]++] = a;
    }
    fclose(fh);
    if (N > 31) return 3;
    int in[64] = {0}, b = 0, c = 0, maxs[300];
    for (int i = 0; i < 300; i++) maxs[i] = -1;
    maxs[0] = 0;
    unsigned long tot = 1UL << (N - 1);
    for (unsigned long g = 1; g < tot; g++) {
        int v = __builtin_ctzl(g);
        for (int t = 0; t < deg[v]; t++) b += (in[adj[v][t]] == in[v]) ? 1 : -1;
        in[v] ^= 1; c += in[v] ? 1 : -1;
        int s = c < N - c ? c : N - c;
        if (s > maxs[b]) maxs[b] = s;
    }
    int mn = k < r ? k : r, ok1 = 1, ok2 = 1, ok2x = 1, bstar = -1, bstars = -1;
    printf("G*_{%d,%d} N=%d |E|=%d min(k,r)=%d :", k, r, N, M, mn);
    for (int bb = 0; bb <= M; bb++) if (maxs[bb] >= 0) {
        printf(" b%d:%d", bb, maxs[bb]);
        if (bb <= r + 1 && maxs[bb] > (bb / 2) * (r + 1)) ok1 = 0;
        if (bb <= mn && 4 * maxs[bb] >= N) ok2 = 0;
        if (bb <= 2 * mn && 4 * maxs[bb] >= N) ok2x = 0;
        if (bstar < 0 && 4 * maxs[bb] > N) bstar = bb;
        if (bstars < 0 && 4 * maxs[bb] >= N) bstars = bb;
    }
    printf("\n   L1=%s L2(stricte)=%s b*=%d b*s=%d  [b<=2min(k,r) => 4s<N : %s]\n",
           ok1 ? "vrai" : "FAUX", ok2 ? "vrai" : "FAUX", bstar, bstars, ok2x ? "vrai" : "faux");
    return !(ok1 && ok2);
}
