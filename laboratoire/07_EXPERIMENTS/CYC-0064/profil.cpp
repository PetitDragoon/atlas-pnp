// Fournir comme en-tête le noyau horizontal figé de CYC-0056 (voir reproduire.py).
#include "couches_cyc0056.hpp"
#include <string>

constexpr unsigned ecart = 0x0401u;
int poids(unsigned masque) { return static_cast<int>(std::bitset<cells>(masque).count()); }

struct Fibre {
    std::array<Partition, layers> couches;
    int debut = 0;

    int numero(const Tuple& classes) const {
        int n = 0;
        for (int k = 0; k < layers; ++k)
            n = n * static_cast<int>(couches[k].sizes.size()) + classes[k];
        return debut + n;
    }
    template<typename F> void pour_chaque_classe(F f) const {
        for (int a = 0; a < static_cast<int>(couches[0].sizes.size()); ++a)
            for (int b = 0; b < static_cast<int>(couches[1].sizes.size()); ++b)
                for (int c = 0; c < static_cast<int>(couches[2].sizes.size()); ++c)
                    for (int d = 0; d < static_cast<int>(couches[3].sizes.size()); ++d)
                        f(Tuple{a, b, c, d});
    }
    Word effectif(const Tuple& classes) const {
        Word n = 1;
        for (int k = 0; k < layers; ++k) {
            unsigned facteur = couches[k].sizes[classes[k]];
            check(facteur && n <= std::numeric_limits<Word>::max() / facteur,
                  "dépassement dans un produit d’effectifs");
            n *= facteur;
        }
        return n;
    }
};

void construire_fibres(const Graph& graphe, std::vector<Fibre>& fibres, Components& composantes) {
    for (unsigned m = 0; m < patterns; ++m) {
        if (poids(m & ecart) != 1) continue;
        auto& fibre = fibres[m];
        std::array<unsigned, layers> bord{m, m, m ^ ecart, m ^ ecart};
        fibre.debut = static_cast<int>(composantes.parent.size());
        for (int k = 0; k < layers; ++k)
            fibre.couches[k] = partition(graphe.layer[k], bord[k], bord[(k + 1) % layers]);
        fibre.pour_chaque_classe([&](const Tuple& u) {
            const auto taille = composantes.parent.size();
            check(taille < std::numeric_limits<int>::max(), "trop de classes");
            check(static_cast<int>(taille) == fibre.numero(u), "ordre des classes");
            composantes.parent.push_back(static_cast<int>(taille));
        });
    }
}

void relier_colonnes(const Graph& graphe, const std::vector<Fibre>& fibres, Components& composantes) {
    for (int i = 1; i < cells; ++i) {
        if (ecart & bit(i)) continue;
        const Word horizontal = bit(4 * i);
        const unsigned vertical = 1u << i;
        // Une et une seule occurrence de ce même support à travers les quatre couches.
        const auto occurrences = std::count_if(graphe.moves.begin(), graphe.moves.end(),
            [&](const Move& c) {
                for (int k = 0; k < layers; ++k)
                    if (c.horizontal[k] != horizontal || c.vertical[k] != vertical) return false;
                return c.edges.size() == 8;
            });
        check(occurrences == 1, "octogone de colonne absent ou ambigu");
        for (unsigned m = 0; m < patterns; ++m) {
            if (poids(m & ecart) != 1 || (m & vertical)) continue;
            const Fibre& source = fibres[m];
            const Fibre& cible = fibres[m | vertical];
            std::array<Relation, layers> transitions;
            for (int k = 0; k < layers; ++k)
                transitions[k] = transfers(source.couches[k], cible.couches[k], horizontal);
            source.pour_chaque_classe([&](const Tuple& u) {
                for (int a : transitions[0][u[0]])
                    for (int b : transitions[1][u[1]])
                        for (int c : transitions[2][u[2]])
                            for (int d : transitions[3][u[3]])
                                composantes.join(source.numero(u), cible.numero({a, b, c, d}));
            });
        }
    }
}

int main(int argc, char** argv) {
    try {
        const bool detail = argc == 2 && std::string(argv[1]) == "--par-masque";
        check(argc == 1 || detail, "option inconnue");
        Graph graphe;
        std::vector<Fibre> fibres(patterns);
        Components composantes;
        construire_fibres(graphe, fibres, composantes);
        relier_colonnes(graphe, fibres, composantes);

        // Deux bits par composante : présence d’une classe de poids 1, de poids 15.
        std::vector<unsigned> ancres(composantes.parent.size());
        for (unsigned m = 0; m < patterns; ++m) {
            int p = poids(m);
            if (poids(m & ecart) != 1 || (p != 1 && p != 15)) continue;
            const auto& fibre = fibres[m];
            fibre.pour_chaque_classe([&](const Tuple& u) {
                ancres[composantes.find(fibre.numero(u))] |= p == 1 ? 1u : 2u;
            });
        }

        std::array<Word, 4> effectifs{}, classes{}, racines{};
        std::unordered_set<int> racines_initiales;
        int candidats = 0, realisables = 0;
        for (unsigned m = 0; m < patterns; ++m) {
            if (poids(m) != 8 || poids(m & ecart) != 1) continue;
            ++candidats;
            const auto& fibre = fibres[m];
            bool habitee = false;
            fibre.pour_chaque_classe([&](const Tuple& u) {
                habitee = true;
                const int racine = composantes.find(fibre.numero(u));
                const unsigned cible = ancres[racine];
                if (racines_initiales.insert(racine).second) ++racines[cible];
                ++classes[cible];
                const Word n = fibre.effectif(u);
                check(effectifs[cible] <= std::numeric_limits<Word>::max() - n, "somme hors capacité");
                effectifs[cible] += n;
            });
            if (habitee) ++realisables;
            if (detail) {
                std::cout << "masque " << m;
                for (const auto& couche : fibre.couches) std::cout << " " << couche.states.size();
                std::cout << '\n';
            }
        }
        std::cout << "Masques candidats au poids 8 : " << candidats
                  << "\nMasques réalisables : " << realisables
                  << "\nClasses produits sur tous les poids du profil : " << composantes.parent.size()
                  << "\nAncres (1 = poids 1, 2 = poids 15, 3 = les deux) ; composantes, classes initiales, orientations initiales\n";
        for (unsigned i = 0; i < 4; ++i)
            std::cout << i << " " << racines[i] << " " << classes[i] << " " << effectifs[i] << '\n';
        check(candidats == 6864 && realisables == candidats, "domaine initial inattendu");
        check(classes[0] == 0 && effectifs[0] == 0, "orientations initiales sans raccord");
        check(racines == std::array<Word, 4>{0, 0, 0, 2},
              "les deux composantes de départ doivent atteindre les deux poids extrêmes");
        check(classes[3] == 39028 && effectifs[3] == 1185581126728ULL,
              "couverture différente du certificat publié");
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
