// Certificat pour six paires de jonctions à colonnes échangées fixées.
#include "couches.hpp"
#include <set>
#include <string>

using Bord = std::array<const Partition*, 4>;
using Types = std::array<int, 4>;

struct Produit {
    Bord couches{};
    int debut = 0;
    int id(const Tuple& u) const {
        int rang = 0;
        for (int k = 0; k < 4; ++k) rang = rang * int(couches[k]->sizes.size()) + u[k];
        return debut + rang;
    }
    template<class F> void chaque(F f) const {
        for (int a = 0; a < int(couches[0]->sizes.size()); ++a)
            for (int b = 0; b < int(couches[1]->sizes.size()); ++b)
                for (int c = 0; c < int(couches[2]->sizes.size()); ++c)
                    for (int d = 0; d < int(couches[3]->sizes.size()); ++d) f(Tuple{a,b,c,d});
    }
    Word effectif(const Tuple& u) const {
        Word n = 1;
        for (int k = 0; k < 4; ++k) {
            unsigned facteur = couches[k]->sizes[u[k]];
            check(n <= std::numeric_limits<Word>::max() / facteur, "produit trop grand");
            n *= facteur;
        }
        return n;
    }
};

int poids(unsigned m) { return int(std::bitset<cells>(m).count()); }
int genre(int couche) { return couche == 3 ? 1 : couche; }

struct Jonctions {
    unsigned masque;
    Types types;
    std::vector<Produit> produits;
    Components groupes;
};

std::vector<Jonctions> jonctions(int n) {
    std::vector<Jonctions> profils;
    for (unsigned j = 0; j < 16; ++j) {
        if (poids(j) != 2) continue;
        Jonctions p{j, {}, std::vector<Produit>(n), {}};
        int cote = 0;
        for (int k = 0; k < 4; ++k) {
            int change = (j >> k) & 1;
            p.types[k] = 4 * genre(k) + 2 * cote + change;
            cote ^= change;
        }
        profils.push_back(std::move(p));
    }
    return profils;
}

void secteur(const Graph& graphe, int a, int b, unsigned fixe, const std::vector<int>& libres) {
    const unsigned paire = unsigned(bit(a) | bit(b));
    const int n = 1 << libres.size();
    auto profils = jonctions(n);
    std::array<bool, 12> utiles{};
    for (const auto& p : profils)
        for (int t : p.types) utiles[t] = true;
    std::vector<unsigned> masques(n, fixe);
    std::vector<std::array<Partition,12>> couches(n);
    for (int s = 0; s < n; ++s) {
        if (s) {
            int j = __builtin_ctz(unsigned(s));
            masques[s] = masques[s & (s-1)] | unsigned(bit(libres[j]));
        }
        for (int t = 0; t < 12; ++t) {
            if (!utiles[t]) continue;
            unsigned bas = masques[s] ^ ((t & 2) ? paire : 0u);
            unsigned haut = bas ^ ((t & 1) ? paire : 0u);
            couches[s][t] = partition(graphe.layer[t/4], bas, haut);
        }
        for (auto& p : profils) {
            Produit& f = p.produits[s];
            for (int k = 0; k < 4; ++k) f.couches[k] = &couches[s][p.types[k]];
            f.debut = int(p.groupes.parent.size());
            f.chaque([&](const Tuple& u) {
                int id = int(p.groupes.parent.size());
                check(id == f.id(u), "numérotation du produit");
                p.groupes.parent.push_back(id);
            });
        }
    }
    for (size_t j = 0; j < libres.size(); ++j) {
        const int drapeau = 1 << j;
        for (int s = 0; s < n; ++s) {
            if (s & drapeau) continue;
            int d = s | drapeau;
            std::array<Relation,12> r;
            for (int t = 0; t < 12; ++t)
                if (utiles[t]) r[t] = transfers(couches[s][t], couches[d][t], bit(4*libres[j]));
            for (auto& p : profils) {
                const auto& from = p.produits[s];
                const auto& to = p.produits[d];
                const auto& x = p.types;
                from.chaque([&](const Tuple& u) {
                    for (int v0 : r[x[0]][u[0]]) for (int v1 : r[x[1]][u[1]])
                        for (int v2 : r[x[2]][u[2]]) for (int v3 : r[x[3]][u[3]])
                            p.groupes.join(from.id(u), to.id({v0,v1,v2,v3}));
                });
            }
        }
    }
    for (auto& p : profils) {
        std::set<int> ancres, racines, restes;
        for (int s : {0, n-1}) {
            if (poids(masques[s]) != 1 && poids(masques[s]) != 15) continue;
            const auto& f = p.produits[s];
            f.chaque([&](const Tuple& u){ ancres.insert(p.groupes.find(f.id(u))); });
        }
        Word mots = 0, manque = 0;
        int classes = 0, sans_ancre = 0, realisables = 0;
        for (int s = 0; s < n; ++s) {
            if (poids(masques[s]) != 8) continue;
            bool nonvide = false;
            const auto& f = p.produits[s];
            f.chaque([&](const Tuple& u) {
                nonvide = true;
                int racine = p.groupes.find(f.id(u));
                racines.insert(racine);
                ++classes;
                Word w = f.effectif(u);
                check(mots <= std::numeric_limits<Word>::max() - w, "somme trop grande");
                mots += w;
                if (!ancres.count(racine)) {
                    ++sans_ancre;
                    manque += w;
                    restes.insert(racine);
                    {
                        std::cout << "reste " << a << " " << b << " " << p.masque << " " << fixe
                                  << " " << masques[s] << " " << racine;
                        for (int k = 0; k < 4; ++k) {
                            auto it = std::find_if(f.couches[k]->states.begin(), f.couches[k]->states.end(),
                                [&](const auto& v){return v.second == u[k];});
                            check(it != f.couches[k]->states.end(), "mot absent");
                            std::cout << " " << it->first;
                        }
                        std::cout << '\n';
                    }
                }
            });
            realisables += nonvide;
        }
        std::cout << "secteur " << a << ' ' << b << ' ' << p.masque << ' ' << fixe << ' '
                  << realisables << ' ' << racines.size() << ' ' << classes << ' ' << mots << ' '
                  << restes.size() << ' ' << sans_ancre << ' ' << manque << '\n';
    }
}

int main(int argc, char** argv) {
    try {
        check(argc == 3, "deux indices de colonnes attendus");
        int a = std::stoi(argv[1]), b = std::stoi(argv[2]);
        check(0 <= a && a < b && b < cells, "paire incorrecte");
        Graph graphe;
        std::vector<int> libres;
        for (int i = 1; i < cells; ++i) {
            if (i == a || i == b) continue;
            libres.push_back(i);
            int tours = 0;
            for (const Move& c : graphe.moves) {
                bool ok = c.edges.size() == 8;
                for (int k = 0; k < 4; ++k)
                    ok = ok && c.horizontal[k] == bit(4*i) && c.vertical[k] == bit(i);
                tours += ok;
            }
            check(tours == 1, "tour de colonne perdu");
        }
        for (int e : {a,b}) {
            secteur(graphe, a,b, unsigned(bit(e)), libres);
            if (a != 0) secteur(graphe, a,b, unsigned(bit(e)|1u), libres);
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n'; return 1;
    }
}
