// CYC-0070. Fournir l’en-tête du noyau horizontal figé de CYC-0056.
#include "couches_cyc0056.hpp"
#include <queue>
#include <string>

using Mask = unsigned;
using Family = std::vector<Mask>;
using LocalFamilies = std::array<Family, 8>;

void insert_minimal(Family& family, Mask mask) {
    for (Mask prior : family)
        if ((prior & mask) == prior) return;
    family.erase(std::remove_if(family.begin(), family.end(), [mask](Mask prior) {
        return (mask & prior) == mask;
    }), family.end());
    family.push_back(mask);
}

Family local_pivots(const Partition& layer, Mask bottom, Mask columns) {
    Family by_class(layer.sizes.size());
    for (auto [word, group] : layer.states) {
        Mask internal = 0;
        for (int c = 1; c < cells; ++c)
            internal |= Mask((word >> (4 * c)) & 1) << c;
        by_class[group] |= (internal ^ bottom) & columns;
    }
    Family minima;
    for (Mask pivots : by_class) insert_minimal(minima, pivots);
    return minima;
}

struct Branch {
    Mask pair, choice, columns;
    int zero;

    bool contains(Mask base) const {
        return (base & pair) == choice && int(base & 1) == zero;
    }
};

LocalFamilies local_families(const Graph& graph, const Branch& branch, Mask base) {
    LocalFamilies families;
    for (int index = 0; index < 8; ++index) {
        Mask bottom = base ^ (index & 1 ? branch.pair : 0);
        Mask top = base ^ (index & 2 ? branch.pair : 0);
        const Layer& layer = graph.layer[index >> 2];
        families[index] = local_pivots(partition(layer, bottom, top), bottom, branch.columns);
    }
    return families;
}

Family joint_pivots(const LocalFamilies& local, int shape, Mask columns) {
    Family result{columns};
    for (int k = 0; k < layers; ++k) {
        int bottom = (shape >> k) & 1, top = (shape >> ((k + 1) % layers)) & 1;
        // Couche 2 : échange A/B et renversement de toutes les flèches d’une couche
        // horizontale, gardant la colonne d’une liaison interne. Les bords s’échangent.
        if (k == 2) std::swap(bottom, top);
        int index = (k == 0 ? 0 : 4) + bottom + 2 * top;
        Family next;
        for (Mask prior : result)
            for (Mask pivots : local[index]) insert_minimal(next, prior & pivots);
        result.swap(next);
    }
    return result;
}

using Good = std::vector<bool>;
using Rules = std::vector<Family>;

void propagate(const Branch& branch, const Rules& rules, Good& good) {
    std::queue<int> queue;
    std::vector<Mask> reached_neighbors(patterns);
    for (int m = 0; m < patterns; ++m) {
        if (!branch.contains(m)) continue;
        if (rules[m].empty()) good[m] = true; // Il n’existe aucun produit de classes.
        if (good[m]) queue.push(m);
    }
    while (!queue.empty()) {
        int reached = queue.front();
        queue.pop();
        for (int c = 1; c < cells; ++c) {
            Mask column = 1u << c;
            if (!(branch.columns & column)) continue;
            int source = reached ^ column;
            if (good[source]) continue;
            reached_neighbors[source] |= column;
            bool covered = std::all_of(rules[source].begin(), rules[source].end(), [&](Mask pivots) {
                return (pivots & reached_neighbors[source]) != 0;
            });
            if (covered) {
                good[source] = true;
                queue.push(source);
            }
        }
    }
}

bool two_junctions(int shape) {
    return std::bitset<4>(shape ^ ((shape >> 1) | ((shape & 1) << 3))).count() == 2;
}

struct NodeFiber {
    std::array<const Partition*, layers> partitions{};
    int offset;
    int extent;
    Tuple decode(int relative) const {
        Tuple tuple{};
        for (int k = layers - 1; k >= 0; --k) {
            int width = static_cast<int>(partitions[k]->sizes.size());
            tuple[k] = relative % width;
            relative /= width;
        }
        return tuple;
    }
    int id(const Tuple& tuple) const {
        int index = 0;
        for (int k = 0; k < layers; ++k)
            index = index * static_cast<int>(partitions[k]->sizes.size()) + tuple[k];
        return offset + index;
    }
};

void connect_products(const std::array<Relation, layers>& transitions, const NodeFiber& from,
                      const NodeFiber& to, Components& comp) {
    for (int u = 0; u < from.extent; ++u) {
        Tuple tuple = from.decode(u);
        for (int a : transitions[0][tuple[0]])
            for (int b : transitions[1][tuple[1]])
                for (int c : transitions[2][tuple[2]])
                    for (int d : transitions[3][tuple[3]])
                        comp.join(from.offset + u, to.id({a,b,c,d}));
    }
}

// Une première inversion change une interface. L’aller et le retour choisissent chacun
// un support concret. Les couches intermédiaires peuvent être préparées séparément.
void detours(const Graph& graph, const Branch& branch, int base, int shape,
             const NodeFiber& fiber, Components& comp, int root) {
    for (const auto& [key, moves] : graph.interface_moves) {
        bool pending = false;
        for (int i = 0; i < fiber.extent; ++i)
            if (comp.find(fiber.offset + i) != comp.find(root)) { pending = true; break; }
        if (!pending) return;
        auto [k, pair] = key;
        int previous = (k + layers - 1) % layers;
        auto mask = [&](int at) { return base ^ ((shape >> at) & 1 ? branch.pair : 0); };
        if (std::bitset<cells>(mask(k) & pair).count() != 1) continue;
        unsigned changed = mask(k) ^ pair;
        Partition above = partition(graph.layer[k], changed, mask((k+1) % layers));
        Partition below = partition(graph.layer[previous], mask(previous), changed);
        using TwoLayers = std::pair<Relation, Relation>;
        std::vector<TwoLayers> entries, exits;
        for (const Move& move : moves) {
            entries.emplace_back(transfers(*fiber.partitions[k], above, move.horizontal[k]),
                                 transfers(*fiber.partitions[previous], below, move.horizontal[previous]));
            exits.emplace_back(transfers(above, *fiber.partitions[k], move.horizontal[k]),
                               transfers(below, *fiber.partitions[previous], move.horizontal[previous]));
        }
        for (int u = 0; u < fiber.extent; ++u) {
            if (comp.find(fiber.offset + u) == comp.find(root)) continue;
            const Tuple source = fiber.decode(u);
            Tuple target = source;
            for (const auto& enter : entries)
                for (int a : enter.first[source[k]])
                    for (int b : enter.second[source[previous]])
                        for (const auto& exit : exits)
                            for (int c : exit.first[a])
                                for (int d : exit.second[b]) {
                                    target[k] = c;
                                    target[previous] = d;
                                    comp.join(fiber.offset + u, fiber.id(target));
                                }
        }
    }
}

// Aux seuls masques restant après la propagation, autoriser tout support du catalogue
// qui laisse chaque interface dans {U,V}. Rejoindre une fibre déjà certifiée suffit.
void repair(const Graph& graph, const Branch& branch, int base, std::array<Good,16>& good) {
    std::array<std::array<Partition,4>,layers> cache;
    std::array<NodeFiber,16> fibers;
    Components comp;
    for (int k = 0; k < layers; ++k)
        for (int code = 0; code < 4; ++code)
            cache[k][code] = partition(graph.layer[k], base ^ (code & 1 ? branch.pair : 0),
                                      base ^ (code & 2 ? branch.pair : 0));
    for (int shape = 0; shape < 16; ++shape) {
        NodeFiber& fiber = fibers[shape];
        fiber.offset = static_cast<int>(comp.parent.size());
        fiber.extent = 1;
        for (int k = 0; k < layers; ++k) {
            int code = ((shape >> k) & 1) + 2 * ((shape >> ((k + 1) % layers)) & 1);
            fiber.partitions[k] = &cache[k][code];
            fiber.extent *= static_cast<int>(cache[k][code].sizes.size());
        }
        for (int i = 0; i < fiber.extent; ++i)
            comp.parent.push_back(fiber.offset + i);
    }
    int root = static_cast<int>(comp.parent.size());
    comp.parent.push_back(root);
    for (int shape = 0; shape < 16; ++shape) {
        const auto& fiber = fibers[shape];
        if (shape == 0 || shape == 15 || (two_junctions(shape) && good[shape][base])) {
            for (int i = 0; i < fiber.extent; ++i) comp.join(fiber.offset + i, root);
            continue;
        }
        if (!two_junctions(shape)) continue;
        // Un produit à ce masque peut être bon même si d’autres produits ne le sont pas.
        std::array<std::vector<Mask>, layers> pivots;
        for (int k = 0; k < layers; ++k) {
            pivots[k].resize(fiber.partitions[k]->sizes.size());
            for (auto [word, group] : fiber.partitions[k]->states)
                for (int c = 1; c < cells; ++c)
                    if ((branch.columns & (1u << c)) && (((word >> (4*c)) ^ (base >> c)) & 1u))
                        pivots[k][group] |= 1u << c;
        }
        Mask exits = 0;
        for (int c = 1; c < cells; ++c)
            if ((branch.columns & (1u << c)) && good[shape][base ^ (1u << c)])
                exits |= 1u << c;
        for (int i = 0; i < fiber.extent; ++i) {
            Mask available = exits;
            Tuple tuple = fiber.decode(i);
            for (int k = 0; k < layers; ++k) available &= pivots[k][tuple[k]];
            if (available) comp.join(fiber.offset + i,root);
        }
    }
    for (const auto& move : graph.moves) {
        int changed = 0;
        bool eligible = true;
        for (int k = 0; k < layers; ++k) {
            if (!move.vertical[k]) continue;
            if (move.vertical[k] != branch.pair) { eligible = false; break; }
            changed |= 1 << k;
        }
        if (!eligible || !changed) continue;
        for (int shape = 0; shape < 16; ++shape) {
            int next = shape ^ changed;
            if (next <= shape) continue;
            const NodeFiber& from = fibers[shape];
            const NodeFiber& to = fibers[next];
            std::array<Relation, layers> transitions;
            for (int k = 0; k < layers; ++k)
                transitions[k] = transfers(*from.partitions[k], *to.partitions[k],
                                           move.horizontal[k]);
            connect_products(transitions, from, to, comp);
        }
    }
    for (int shape = 1; shape < 15; ++shape)
        if (two_junctions(shape) && !good[shape][base])
            detours(graph, branch, base, shape, fibers[shape], comp, root);
    for (int shape = 1; shape < 15; ++shape) {
        if (!two_junctions(shape) || good[shape][base]) continue;
        const auto& fiber = fibers[shape];
        int missed = 0;
        for (int u = 0; u < fiber.extent; ++u)
            if (comp.find(fiber.offset + u) != comp.find(root)) ++missed;
        good[shape][base] = missed == 0;
        std::cout << "réparation masque " << base << " forme " << shape
                  << " classes restantes " << missed << "/" << fiber.extent << '\n';
    }
}

void examine(const Graph& graph, const Branch& branch) {
    Rules rules(patterns);
    Good coarse(patterns);
    for (int m = 0; m < patterns; ++m) {
        if (!branch.contains(m)) continue;
        Mask shared = branch.columns;
        for (const Family& family : local_families(graph, branch, m))
            for (Mask pivots : family) shared &= pivots;
        rules[m] = {shared};
        int weight = std::bitset<cells>(m).count();
        coarse[m] = weight == 1 || weight == 15;
    }
    propagate(branch, rules, coarse);
    std::map<int, LocalFamilies> leftovers;
    int blocked_at_eight = 0;
    for (int m = 0; m < patterns; ++m) {
        if (!branch.contains(m) || coarse[m]) continue;
        leftovers.emplace(m, local_families(graph, branch, m));
        if (std::bitset<cells>(m).count() == 8) ++blocked_at_eight;
    }
    std::cout << "Colonne zéro " << branch.zero << ", masques en attente (tous poids, poids huit) "
              << leftovers.size() << " " << blocked_at_eight << '\n';
    std::array<Good,16> by_shape;
    for (int shape = 1; shape < 15; ++shape) {
        if (!two_junctions(shape)) continue;
        for (const auto& [m, local] : leftovers) rules[m] = joint_pivots(local, shape, branch.columns);
        Good precise = coarse;
        propagate(branch, rules, precise);
        int remaining = 0, remaining_at_eight = 0;
        for (const auto& [m, local] : leftovers) {
            if (precise[m]) continue;
            ++remaining;
            if (std::bitset<cells>(m).count() == 8) ++remaining_at_eight;
        }
        std::cout << "forme " << shape << " reste " << remaining << " " << remaining_at_eight << '\n';
        by_shape[shape] = std::move(precise);
    }
    for (const auto& [m, local] : leftovers) repair(graph, branch, m, by_shape);
}

int main(int argc, char** argv) {
    try {
        check(argc == 3, "fournir deux colonnes distinctes entre 1 et 15");
        int a = std::stoi(argv[1]), b = std::stoi(argv[2]);
        check(0 < a && a < b && b < cells, "ordre des colonnes invalide");
        Mask pair = (1u << a) | (1u << b);
        Graph graph;
        for (int c = 1; c < cells; ++c) {
            auto straight = [c](const Move& move) {
                if (move.edges.size() != 8) return false;
                for (int k = 0; k < layers; ++k)
                    if (move.vertical[k] != (1u << c) || move.horizontal[k] != bit(4*c))
                        return false;
                return true;
            };
            check(std::count_if(graph.moves.begin(), graph.moves.end(), straight) == 1,
                  "octogone droit absent ou ambigu");
        }
        for (int zero : {0, 1})
            examine(graph, {pair, 1u << a, 65534u & ~pair, zero});
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
