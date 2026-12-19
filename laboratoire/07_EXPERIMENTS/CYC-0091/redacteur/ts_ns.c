/* CYC-0091, rédacteur (réponse à la critique) : degré NS exact de Tseitin_2(G*_{k,r}), charge de total impair,
 * en caractéristique != 2, par une caractérisation écrite ici (et non reprise du programme du contradicteur).
 *
 * Forme +-1, multilinéaire : y_e^2 = 1, axiomes y_{dQ} - eps_Q (deg 4). Une réfutation NS de degré d existe
 * ssi 1 est dans l'espace engendré par les m*(y_{dQ} - eps_Q), deg m <= d - 4, réduits multilinéairement.
 * Chaque générateur a deux termes, e_A - s e_{A delta dQ} : l'espace contient e_vide ssi la composante de vide
 * dans le graphe signé (arête A -- A delta dQ dès que min(|A|, |A delta dQ|) <= d - 4) n'est pas équilibrée.
 * Les monômes atteints depuis vide sont les coupes E(S) ; E(S) = E(S') ssi S' = S ou V \ S (G* connexe), et le
 * signe de E(S) le long d'un chemin est (-1)^{c(S)}. Déséquilibre ssi un chemin de parties va de vide à V, par
 * bascules S -> S delta {Q} avec min(|E(S)|, |E(S delta Q)|) <= d - 4. Donc d_NS = 4 + W, W = plus petit seuil t
 * tel que vide et V soient reliés. On parcourt t croissant, en largeur, sur les 2^N parties (N <= 25).
 * Usage : ./ts_ns k r */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    int k = atoi(argv[1]), r = atoi(argv[2]), n = 2 * k + 1, N = n * (r + 1);
    if (N > 25) { printf("N trop grand\n"); return 1; }
    int ea[100], eb[100], m = 0;
#define ID(i, j) ((i) * n + (((j) % n + n) % n))
    for (int j = 0; j < n; j++) { ea[m] = ID(0, j); eb[m++] = ID(0, j + 1); }
    for (int i = 0; i < r; i++) for (int j = 0; j < n; j++) {
        ea[m] = ID(i, j); eb[m++] = ID(i + 1, j + 1);
        ea[m] = ID(i, j); eb[m++] = ID(i + 1, j - 1);
    }
    for (int j = 0; j < n; j++) { ea[m] = ID(r, j); eb[m++] = ID(r, j + 2); }
    unsigned long tot = 1UL << N, full = tot - 1;
    unsigned char *b = malloc(tot), *vu = malloc(tot);
    unsigned int *file = malloc(sizeof(unsigned int) * tot);
    for (unsigned long S = 0; S < tot; S++) {
        int c = 0;
        for (int e = 0; e < m; e++) c += ((S >> ea[e]) ^ (S >> eb[e])) & 1;
        b[S] = (unsigned char)c;
    }
    for (int t = 0; t <= m; t++) {
        memset(vu, 0, tot);
        unsigned long tete = 0, queue = 0; file[queue++] = 0; vu[0] = 1;
        int atteint = 0;
        while (tete < queue) {
            unsigned long S = file[tete++];
            if (S == full) { atteint = 1; break; }
            for (int q = 0; q < N; q++) {
                unsigned long T = S ^ (1UL << q);
                if (vu[T]) continue;
                int mn = b[S] < b[T] ? b[S] : b[T];
                if (mn <= t) { vu[T] = 1; file[queue++] = T; }
            }
        }
        if (atteint) {
            printf("Ts2(G*_{%d,%d}) : N=%d, |E|=%d, W=%d, d_NS = %d\n", k, r, N, m, t, t + 4);
            return 0;
        }
    }
    printf("Ts2(G*_{%d,%d}) : pas de chemin (anormal)\n", k, r);
    return 1;
}
