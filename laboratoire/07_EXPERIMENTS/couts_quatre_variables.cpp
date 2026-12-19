// CYC-0039. Les cinq portes ci-dessous sont les tables binaires essentielles
// normalisées pour envoyer (0,0) sur 0. Toute négation d'un fil se transporte
// dans les tables de ses consommateurs, y compris en présence de partage.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>

using Table = std::uint16_t;
constexpr int entrees = 4;
constexpr int plafond = 6;
constexpr int inconnu = 255;
std::array<Table, entrees + plafond> fils{};
std::array<unsigned char, 65536> couts{};

void enumerer(int taille, unsigned int sommets_libres) {
    if (taille == plafond) {
        return;
    }
    const int sortie = entrees + taille;
    const int restantes = plafond - taille - 1;
    for (int i = 0; i < sortie; ++i) {
        for (int j = i + 1; j < sortie; ++j) {
            // Une permutation des entrées permet de fixer la première paire.
            if (taille == 0 && (i != 0 || j != 1)) {
                continue;
            }
            // Un sommet libre est une porte qui n'alimente encore aucune autre
            // porte. Une porte future réunit au mieux deux sommets libres en un.
            const auto libres = (sommets_libres & ~(1u << i) & ~(1u << j)) | (1u << sortie);
            const int nombre_libres = __builtin_popcount(libres);
            if (nombre_libres > restantes + 1) {
                continue;
            }
            const Table a = fils[i], b = fils[j];
            const std::array<Table, 5> portes = {
                Table(a & b), Table(a & ~b), Table(~a & b), Table(a | b), Table(a ^ b)
            };
            for (Table valeur : portes) {
                // Par polarisation des entrées et de la sortie de la première
                // porte, une table essentielle se ramène à ET ou XOR.
                if (taille == 0 && valeur != (a & b) && valeur != (a ^ b)) {
                    continue;
                }
                // Les sorties valent 0 à l'origine. Un fil constant ou déjà
                // présent rend la nouvelle porte inutile dans un DAG minimal.
                if (valeur == 0 || std::find(fils.begin(), fils.begin() + sortie, valeur)
                                   != fils.begin() + sortie) {
                    continue;
                }
                fils[sortie] = valeur;
                if (nombre_libres == 1) {
                    const auto cout = static_cast<unsigned char>(taille + 1);
                    couts[valeur] = std::min(couts[valeur], cout);
                    // Complémenter la table de la porte de sortie est gratuit.
                    const Table complement = Table(~valeur);
                    couts[complement] = std::min(couts[complement], cout);
                }
                enumerer(taille + 1, libres);
            }
        }
    }
}

int main() {
    couts.fill(inconnu);
    couts[0] = couts[65535] = 0;
    for (int i = 0; i < entrees; ++i) {
        for (int adresse = 0; adresse < 16; ++adresse) {
            if (adresse & (1 << i)) {
                fils[i] |= 1 << adresse;
            }
        }
        couts[fils[i]] = 0;
        couts[Table(~fils[i])] = 1;
    }
    enumerer(0, 0);
    std::cout.write(reinterpret_cast<const char*>(couts.data()), couts.size());
    return std::cout ? 0 : 1;
}
