// Énumération exacte des coupes de taille <= 12 du réseau de période quatre.
// L'entrée est la liste des 256 couples d'extrémités du générateur historique.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
constexpr int sites = 128, liaisons = 256, circuits = 32, seuil = 12;
using Bord = std::bitset<liaisons>;
using Masque = std::bitset<circuits>;
using Aretes = std::array<std::pair<int, int>, liaisons>;

struct Partition {
    std::array<int, sites> parent;

    Partition() { std::iota(parent.begin(), parent.end(), 0); }

    int racine(int v) {
        while (parent[v] != v) {
            parent[v] = parent[parent[v]];
            v = parent[v];
        }
        return v;
    }

    void unir(int u, int v) { parent[racine(u)] = racine(v); }
};

struct Inventaire {
    Aretes aretes;
    std::array<Bord, circuits> bords_circuits{};
    std::array<int, liaisons> circuit_arete{};
    std::array<std::array<std::uint64_t, sites / 2 + 1>, seuil + 1> histogramme{};
    std::uint64_t familles = 0;

    explicit Inventaire(const Aretes& graphe) : aretes(graphe) {
        for (int f = 0; f < 2; ++f) {
            Partition p;
            std::array<int, sites> degres{};
            for (int e = 0; e < liaisons; ++e) {
                if ((e % 4) / 2 != f) continue;
                auto [u, v] = aretes[e];
                ++degres[u];
                ++degres[v];
                p.unir(u, v);
            }
            if (!std::all_of(degres.begin(), degres.end(), [](int d) { return d == 2; }))
                throw std::runtime_error("La famille doit avoir degré deux partout.");
            std::array<int, sites> noms;
            noms.fill(-1);
            int nombre = 0;
            for (int e = 0; e < liaisons; ++e) {
                if ((e % 4) / 2 != f) continue;
                int& nom = noms[p.racine(aretes[e].first)];
                if (nom < 0) nom = 16 * f + nombre++;
                if (nombre > 16) throw std::runtime_error("Trop de circuits.");
                circuit_arete[e] = nom;
                bords_circuits[nom].set(e);
            }
            if (nombre != 16) throw std::runtime_error("Nombre de circuits incorrect.");
        }
        for (const auto& circuit : bords_circuits)
            if (circuit.count() != 8) throw std::runtime_error("Longueur de circuit incorrecte.");
    }

    void compter(const Masque& mixtes) {
        ++familles;
        Partition p;
        for (int e = 0; e < liaisons; ++e)
            if (!mixtes[circuit_arete[e]]) p.unir(aretes[e].first, aretes[e].second);

        std::array<int, sites> noms, groupe;
        noms.fill(-1);
        std::vector<int> tailles;
        for (int v = 0; v < sites; ++v) {
            int& id = noms[p.racine(v)];
            if (id < 0) {
                id = static_cast<int>(tailles.size());
                tailles.push_back(0);
            }
            groupe[v] = id;
            ++tailles[id];
        }
        std::vector<Bord> frontieres(tailles.size());
        Bord possibles;
        for (int e = 0; e < liaisons; ++e) {
            auto [u, v] = aretes[e];
            if (groupe[u] != groupe[v]) {
                frontieres[groupe[u]].set(e);
                frontieres[groupe[v]].set(e);
                possibles.set(e);
            }
        }
        std::vector<int> actifs;
        for (int c = 0; c < circuits; ++c) {
            if (!mixtes[c]) continue;
            if ((possibles & bords_circuits[c]).none()) return;
            actifs.push_back(c);
        }
        // Le groupe 0 contient le site 0 et reste dehors. Le bord d'une union
        // de groupes disjoints est la différence symétrique de leurs bords.
        auto colorier = [&](auto& soi, std::size_t g, int taille, const Bord& bord) -> void {
            if (g < tailles.size()) {
                soi(soi, g + 1, taille, bord);
                soi(soi, g + 1, taille + tailles[g], bord ^ frontieres[g]);
                return;
            }
            const auto b = bord.count();
            if (b > seuil) return;
            for (int c : actifs)
                if ((bord & bords_circuits[c]).none()) return;
            ++histogramme[b][std::min(taille, sites - taille)];
        };
        colorier(colorier, 1, 0, Bord{});
    }

    void enumerer(int debut, int restant, Masque mixtes) {
        compter(mixtes);
        if (restant == 0) return;
        for (int c = debut; c < circuits; ++c) {
            auto choix = mixtes;
            choix.set(c);
            enumerer(c + 1, restant - 1, choix);
        }
    }
};
}  // namespace

int main() {
    Aretes aretes;
    for (auto& [u, v] : aretes) {
        if (!(std::cin >> u >> v) || std::min(u, v) < 0 || std::max(u, v) >= sites)
            throw std::runtime_error("Liaison invalide en entrée.");
    }
    Inventaire inventaire(aretes);
    inventaire.enumerer(0, seuil / 2, Masque{});
    std::cout << inventaire.familles << '\n';
    for (int b = 0; b <= seuil; ++b)
        for (int s = 0; s <= sites / 2; ++s)
            if (auto n = inventaire.histogramme[b][s])
                std::cout << b << ' ' << s << ' ' << n << '\n';
}
