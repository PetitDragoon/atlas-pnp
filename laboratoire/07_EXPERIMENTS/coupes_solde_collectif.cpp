// CYC-0050. Maximum sur les restrictions à cinq entrées. Une table occupe
// 32 bits, le bit x correspond à l'affectation d'indice x (x_0 de poids 1).
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>

using Table = std::uint32_t;
constexpr int entrees = 5;
constexpr int rayon_max = 7;

enum Operation { Et, Ou, Xor, Difference, DifferenceInverse };
constexpr std::array<const char*, 5> noms{"et", "ou", "xor", "diff", "diffinv"};
struct Porte {
    int a{}, b{};
    Operation operation{};
};
using Circuit = std::array<Porte, rayon_max>;
struct Record {
    int numerateur{};
    Table table{};
    Circuit circuit{};
};

class Enumeration {
public:
    explicit Enumeration(int rayon) : rayon_(rayon) {
        for (int x = 0; x < 32; ++x) {
            for (int i = 0; i < entrees; ++i) {
                if ((x >> i) & 1) fils_[i] |= Table{1} << x;
            }
        }
        // Un triple est spécifié par sa paire complémentaire. Les quatre
        // faces sont indexées par les bits affectés aux deux coordonnées.
        int triple = 0;
        for (int a = 0; a < entrees; ++a) {
            for (int b = a + 1; b < entrees; ++b, ++triple) {
                for (int x = 0; x < 32; ++x) {
                    int face = ((x >> a) & 1) + 2 * ((x >> b) & 1);
                    faces_[triple][face] |= Table{1} << x;
                }
            }
        }
    }

    void executer() {
        visiter(0, 0, 0, 0);
        Record meilleur;
        int taille_temoin = 0;
        for (int g = 1; g <= rayon_; ++g) {
            if (records_[g].numerateur > meilleur.numerateur) {
                meilleur = records_[g];
                taille_temoin = g;
            }
            std::cout << g << ' ' << meilleur.numerateur << ' ' << std::hex
                      << meilleur.table << std::dec << ' ' << vues_[g].size()
                      << ' ' << taille_temoin;
            for (int i = 0; i < taille_temoin; ++i) {
                const auto& p = meilleur.circuit[i];
                std::cout << ' ' << noms[p.operation] << ',' << p.a << ',' << p.b;
            }
            std::cout << '\n';
        }
    }

private:
    int rayon_;
    std::array<Table, entrees + rayon_max> fils_{};
    Circuit circuit_{};
    std::array<std::array<Table, 4>, 10> faces_{};
    std::array<Record, rayon_max + 1> records_{};
    std::array<std::unordered_set<Table>, rayon_max + 1> vues_{};

    void mesurer(Table f, int taille) {
        if (!vues_[taille].insert(f).second) return;
        int numerateur = 0;
        for (const auto& faces : faces_) {
            int impaires = 0;
            for (Table masque : faces) impaires += __builtin_parity(f & masque);
            // q=1-impaires/2. La moyenne sur dix triples a dénominateur 20.
            numerateur += std::max(0, impaires - 2);
        }
        if (numerateur > records_[taille].numerateur) {
            records_[taille] = {numerateur, f, circuit_};
        }
    }

    void visiter(int taille, unsigned libres, int primaires, int cle_precedente) {
        const int sortie = entrees + taille;
        const int restantes = rayon_ - taille - 1;
        // Les portes libres n'ont pas encore de consommateur. À la dernière
        // porte, elles doivent toutes servir d'opérandes.
        if (restantes == 0 && libres != 0) {
            int u = __builtin_ctz(libres);
            unsigned autres = libres & (libres - 1);
            if (autres != 0) {
                examiner(taille, libres, primaires, cle_precedente, u, __builtin_ctz(autres));
            } else {
                for (int v = 0; v < sortie; ++v) {
                    if (u != v) {
                        examiner(taille, libres, primaires, cle_precedente,
                                 std::min(u, v), std::max(u, v));
                    }
                }
            }
            return;
        }
        for (int b = 1; b < sortie; ++b) {
            for (int a = 0; a < b; ++a) {
                examiner(taille, libres, primaires, cle_precedente, a, b);
            }
        }
    }

    void examiner(int taille, unsigned libres, int primaires, int cle_precedente,
                  int a, int b) {
        // À chaque étape, choisir parmi les portes disponibles la paire la
        // plus petite pour l'ordre (b,a), en donnant aux entrées inédites les
        // prochains indices. Une attribution ultérieure de ces indices ne
        // peut abaisser une paire candidate. Une porte nouvellement disponible
        // utilise la sortie précédente, d'indice supérieur à tout opérande.
        int cle = b * (entrees + rayon_max) + a;
        if (cle < cle_precedente) return;
        int suivants = primaires;
        for (int fil : {a, b}) {
            if (fil < entrees && fil >= suivants) {
                if (fil > suivants) return;
                ++suivants;
            }
        }
        int sortie = entrees + taille;
        unsigned nouveaux_libres = (libres & ~(1u << a) & ~(1u << b)) | (1u << sortie);
        int nombre = __builtin_popcount(nouveaux_libres);
        if (nombre > rayon_ - taille) return;

        Table x = fils_[a], y = fils_[b];
        std::array<Table, 5> tables{x & y, x | y, x ^ y, x & ~y, ~x & y};
        for (Operation op : {Et, Ou, Xor, Difference, DifferenceInverse}) {
            // Par polarisation d'une entrée inédite et de la sortie, toute
            // porte essentielle devient ET, OU ou XOR. Avec deux entrées
            // inédites il reste seulement ET et XOR.
            if (suivants > primaires && (op == Difference || op == DifferenceInverse)) continue;
            if (suivants == primaires + 2 && op == Ou) continue;
            Table f = tables[op];
            if (f == 0 || std::find(fils_.begin(), fils_.begin() + sortie, f)
                                    != fils_.begin() + sortie) continue;
            fils_[sortie] = f;
            circuit_[taille] = {a, b, op};
            if (nombre == 1) mesurer(f, taille + 1);
            if (taille + 1 < rayon_) visiter(taille + 1, nouveaux_libres, suivants, cle);
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 2 || std::string(argv[1]).size() != 1 ||
        argv[1][0] < '1' || argv[1][0] > '0' + rayon_max) {
        std::cerr << "Usage : coupes_solde_collectif RAYON (entier de 1 à 7)\n";
        return 2;
    }
    Enumeration(argv[1][0] - '0').executer();
}
