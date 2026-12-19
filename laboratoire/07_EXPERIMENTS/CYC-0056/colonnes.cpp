// Vérificateur de la sous-fibre à colonnes verticales uniformes de reseau(4).
// Entrée standard : les 256 couples (A, B), dans l'ordre des étiquettes.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <unordered_set>
#include <utility>
#include <vector>

using Word = std::uint64_t;
using Tuple = std::array<int, 4>;
using Arc = std::pair<int, int>;

constexpr int cells = 16;
constexpr int layers = 4;
constexpr int patterns = 1 << cells;

void check(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

Word bit(int index) { return Word{1} << index; }

struct Move {
    std::array<Word, layers> horizontal{};
    std::array<unsigned, layers> vertical{};
    std::vector<int> edges;

    explicit Move(const std::vector<int>& path) : edges(path) {
        for (int e : path) {
            int k = e / 64;
            if (e % 4 == 3) vertical[k] |= 1u << ((e % 64) / 4);
            else horizontal[k] |= bit(e % 64);
        }
    }
};

struct Layer {
    std::array<std::array<int, 3>, cells> targets{};
    std::vector<Word> moves;
    bool observed = false;

    void enumerate(int cell, unsigned bottom, std::array<int, cells>& need,
                   std::array<int, cells>& remaining, Word state,
                   std::vector<Word>& out) const {
        if (cell == cells) {
            out.push_back(state);
            return;
        }
        const auto& bs = targets[cell];
        for (int b : bs) --remaining[b];
        for (int t = 0; t < 3; ++t) {
            int horizontal = (bottom & bit(cell)) ? (1 << t) : (7 ^ (1 << t));
            if (observed && cell == 0 && !(horizontal & 1)) continue;
            bool possible = true;
            for (int j = 0; j < 3; ++j) {
                int b = bs[j];
                need[b] -= (horizontal >> j) & 1;
                if (need[b] < 0 || need[b] > remaining[b]) possible = false;
            }
            if (possible) enumerate(cell + 1, bottom, need, remaining,
                                    state | (Word(horizontal) << (4 * cell)), out);
            for (int j = 0; j < 3; ++j) need[bs[j]] += (horizontal >> j) & 1;
        }
        for (int b : bs) ++remaining[b];
    }
};

struct Graph {
    std::array<Layer, layers> layer;
    std::array<std::vector<Arc>, 128> neighbors;
    std::vector<Move> moves;
    std::map<std::pair<int, unsigned>, std::vector<Move>> interface_moves;

    void search(int start, int current, int first, std::array<bool, 128>& seen,
                std::vector<int>& path) {
        for (auto [v, e] : neighbors[current]) {
            path.push_back(e);
            if (v == start && path.size() >= 4 && first < current)
                moves.emplace_back(path);
            if (path.size() < 8 && v > start && !seen[v]) {
                seen[v] = true;
                search(start, v, first < 0 ? v : first, seen, path);
                seen[v] = false;
            }
            path.pop_back();
        }
    }

    Graph() {
        for (int e = 0; e < 256; ++e) {
            int a, b;
            check(bool(std::cin >> a >> b), "couple manquant");
            int k = e / 64, cell = (e % 64) / 4, t = e % 4;
            check(a == 2 * (e / 4) && b >= 0 && b < 128 && b % 2 == 1,
                  "ordre des sites ou des liaisons incorrect");
            if (t == 3)
                check(b == 2 * (16 * ((k + 3) % 4) + cell) + 1, "colonne incorrecte");
            else {
                check(b / 32 == k, "liaison horizontale hors couche");
                layer[k].targets[cell][t] = (b / 2) % 16;
                if (t == 0) check((b / 2) % 16 == cell, "liaison interne incorrecte");
            }
            if (e != 0) {
                neighbors[a].emplace_back(b, e);
                neighbors[b].emplace_back(a, e);
            }
        }
        std::cin >> std::ws;
        check(std::cin.eof(), "données après le dernier couple");
        for (int v = 0; v < 128; ++v)
            check(neighbors[v].size() == (v < 2 ? 3 : 4), "degré inattendu");
        layer[0].observed = true;
        for (int s = 0; s < 128; ++s) {
            std::array<bool, 128> seen{};
            std::vector<int> path;
            seen[s] = true;
            search(s, s, -1, seen, path);
        }
        int hex = 0, oct = 0;
        for (const Move& move : moves) {
            if (move.edges.size() == 6) ++hex;
            if (move.edges.size() == 8) ++oct;
            int interfaces = 0, index = 0;
            for (int k = 0; k < layers; ++k) {
                if (move.vertical[k]) { ++interfaces; index = k; }
            }
            if (interfaces == 0) {
                int k = move.edges.front() / 64;
                layer[k].moves.push_back(move.horizontal[k]);
            } else if (interfaces == 1 && std::bitset<cells>(move.vertical[index]).count() == 2) {
                interface_moves[{index, move.vertical[index]}].push_back(move);
            }
        }
        check(hex == 250 && oct == 653 && moves.size() == 903, "catalogue inattendu");
        for (Layer& l : layer) std::sort(l.moves.begin(), l.moves.end());
        check(layer[1].targets == layer[3].targets && layer[1].moves == layer[3].moves,
              "couches 1 et 3 distinctes");
        std::cout << "Cycles cachés de longueurs 6 et 8 : " << hex << " et " << oct << '\n';
    }
};

// Les classes sont ordonnées par leur plus petit mot horizontal.
struct Partition {
    std::vector<std::pair<Word, int>> states;
    std::vector<int> sizes;

    int id(Word word) const {
        auto it = std::lower_bound(states.begin(), states.end(), std::pair{word, 0});
        return (it != states.end() && it->first == word) ? it->second : -1;
    }
};

Partition partition(const Layer& layer, unsigned bottom, unsigned top) {
    std::array<int, cells> need, remaining;
    for (int b = 0; b < cells; ++b) need[b] = 2 - ((top >> b) & 1);
    remaining.fill(3);
    std::vector<Word> sorted;
    layer.enumerate(0, bottom, need, remaining, 0, sorted);
    std::sort(sorted.begin(), sorted.end());
    std::unordered_set<Word> unvisited(sorted.begin(), sorted.end());
    Partition result;
    result.states.reserve(sorted.size());
    for (Word start : sorted) {
        if (!unvisited.erase(start)) continue;
        int group = static_cast<int>(result.sizes.size());
        std::vector<Word> queue{start};
        for (std::size_t j = 0; j < queue.size(); ++j) {
            Word w = queue[j];
            result.states.emplace_back(w, group);
            for (Word flip : layer.moves)
                if (unvisited.erase(w ^ flip)) queue.push_back(w ^ flip);
        }
        result.sizes.push_back(static_cast<int>(queue.size()));
    }
    std::sort(result.states.begin(), result.states.end());
    return result;
}

using Relation = std::vector<std::vector<int>>;

// Une arête de la relation conserve les deux quotas après le XOR.
Relation transfers(const Partition& from, const Partition& to, Word flip) {
    Relation result(from.sizes.size());
    for (auto [state, group] : from.states) {
        int dest = to.id(state ^ flip);
        if (dest < 0) continue;
        auto& options = result[group];
        if (std::find(options.begin(), options.end(), dest) == options.end())
            options.push_back(dest);
    }
    return result;
}

struct Components {
    std::vector<int> parent;
    int find(int a) {
        while (parent[a] != a) {
            parent[a] = parent[parent[a]];
            a = parent[a];
        }
        return a;
    }
    void join(int a, int b) {
        a = find(a);
        b = find(b);
        if (a != b) parent[b] = a;
    }
};

struct Stack {
    std::array<Partition, 3> partitions;
    int offset;
    const Partition& layer(int k) const { return partitions[k == 3 ? 1 : k]; }

    int id(const Tuple& groups) const {
        int n = 0;
        for (int k = 0; k < layers; ++k)
            n = n * static_cast<int>(layer(k).sizes.size()) + groups[k];
        return offset + n;
    }

    template<typename F> void each(F f) const {
        for (int i = 0; i < int(layer(0).sizes.size()); ++i)
            for (int j = 0; j < int(layer(1).sizes.size()); ++j)
                for (int k = 0; k < int(layer(2).sizes.size()); ++k)
                    for (int l = 0; l < int(layer(3).sizes.size()); ++l)
                        f(Tuple{i, j, k, l});
    }
};

struct Location {
    unsigned pattern;
    Tuple groups;
};

int named_state(const Stack& stack, int horizontal_bits) {
    Word word = 0;
    for (int a = 0; a < cells; ++a) word |= Word(horizontal_bits) << (4 * a);
    Tuple ids;
    for (int k = 0; k < layers; ++k) {
        ids[k] = stack.layer(k).id(word);
        check(ids[k] >= 0, "référence absente");
    }
    return stack.id(ids);
}

void straight_columns(const std::vector<Stack>& all, Components& groups) {
    for (unsigned i = 0; i < patterns; ++i)
        for (int a = 1; a < cells; ++a) {
            if (i & bit(a)) continue;
            const Stack& s = all[i];
            const Stack& t = all[i | bit(a)];
            Word flip = bit(4 * a);
            std::array<Relation, 3> rel;
            for (int k = 0; k < 3; ++k)
                rel[k] = transfers(s.layer(k), t.layer(k), flip);
            s.each([&](const Tuple& u) {
                for (int v0 : rel[0][u[0]])
                    for (int v1 : rel[1][u[1]])
                        for (int v2 : rel[2][u[2]])
                            for (int v3 : rel[1][u[3]])
                                groups.join(s.id(u), t.id({v0, v1, v2, v3}));
            });
        }
}

// Deux mouvements sur la même paire de verticales, séparés par des mouvements
// horizontaux avec masques de bord différents dans les deux couches voisines.
bool bridge(const Graph& graph, const Stack& s, const Location& loc,
            Components& components, int giant) {
    for (const auto& [key, moves] : graph.interface_moves) {
        auto [k, pair] = key;
        unsigned changed = loc.pattern ^ pair;
        if (std::bitset<cells>(loc.pattern & pair).count() != 1) continue;
        int prev = (k + 3) % layers;
        Partition here = partition(graph.layer[k], changed, loc.pattern);
        Partition below = partition(graph.layer[prev], loc.pattern, changed);
        std::vector<std::pair<Relation, Relation>> entries, exits;
        for (const Move& m : moves) {
            entries.emplace_back(transfers(s.layer(k), here, m.horizontal[k]),
                                 transfers(s.layer(prev), below, m.horizontal[prev]));
            exits.emplace_back(transfers(here, s.layer(k), m.horizontal[k]),
                               transfers(below, s.layer(prev), m.horizontal[prev]));
        }
        for (const auto& entry : entries)
            for (int a : entry.first[loc.groups[k]])
                for (int b : entry.second[loc.groups[prev]])
                    for (const auto& exit : exits)
                        for (int c : exit.first[a])
                            for (int d : exit.second[b]) {
                                Tuple dest = loc.groups;
                                dest[k] = c;
                                dest[prev] = d;
                                if (components.find(s.id(dest)) == components.find(giant)) {
                                    components.join(giant, s.id(loc.groups));
                                    return true;
                                }
                            }
    }
    return false;
}

using IceState = std::array<Word, layers>;

bool reverse_cycle(IceState& state, const Move& move) {
    int first = move.edges.front();
    bool expected = (state[first / 64] & bit(first % 64)) != 0;
    for (int e : move.edges) {
        if (((state[e / 64] & bit(e % 64)) != 0) != expected) return false;
        expected = !expected;
    }
    for (int e : move.edges) state[e / 64] ^= bit(e % 64);
    return true;
}

// Cherche S, H1, H2, S. Les H sont horizontaux ; la colonne retrouve ainsi
// exactement son masque initial à la dernière étape.
bool winding_detour(const Graph& graph, const Stack& s, const Location& loc,
                    Components& components, int giant) {
    IceState initial{};
    Word vertical = 0;
    for (int a = 0; a < cells; ++a)
        if (loc.pattern & bit(a)) vertical |= bit(4 * a + 3);
    for (int k = 0; k < layers; ++k) {
        check(s.layer(k).sizes[loc.groups[k]] == 1, "départ du détour non singleton");
        for (auto [word, group] : s.layer(k).states)
            if (group == loc.groups[k]) initial[k] = word | vertical;
    }
    std::vector<const Move*> local;
    const std::array<unsigned, layers> no_vertical{};
    for (const Move& m : graph.moves)
        if (m.vertical == no_vertical) local.push_back(&m);
    for (const Move& outward : graph.moves) {
        if (outward.vertical == no_vertical) continue;
        IceState away = initial;
        if (!reverse_cycle(away, outward)) continue;
        for (const Move* h1 : local) {
            IceState one = away;
            if (!reverse_cycle(one, *h1)) continue;
            for (const Move* h2 : local) {
                IceState result = one;
                if (!reverse_cycle(result, *h2) || !reverse_cycle(result, outward)) continue;
                Tuple target;
                for (int k = 0; k < layers; ++k) {
                    target[k] = s.layer(k).id(result[k] ^ vertical);
                    check(target[k] >= 0, "destination uniforme absente");
                }
                if (components.find(s.id(target)) != components.find(giant)) continue;
                components.join(giant, s.id(loc.groups));
                std::cout << "Détour depuis le masque " << loc.pattern
                          << " vers la classe " << s.id(target) << " :";
                for (const Move* step : {&outward, h1, h2, &outward}) {
                    std::cout << " [";
                    for (std::size_t j = 0; j < step->edges.size(); ++j)
                        std::cout << (j ? "," : "") << step->edges[j];
                    std::cout << "]";
                }
                std::cout << '\n';
                return true;
            }
        }
    }
    return false;
}

int main() {
    try {
        Graph graph;
        std::vector<Stack> all(patterns);
        Components components;
        for (unsigned i = 0; i < patterns; ++i) {
            Stack& s = all[i];
            s.offset = static_cast<int>(components.parent.size());
            for (int k = 0; k < 3; ++k) s.partitions[k] = partition(graph.layer[k], i, i);
            s.each([&](const Tuple& u) {
                check(components.parent.size() == static_cast<unsigned>(s.id(u)),
                      "numérotation des classes produits incohérente");
                components.parent.push_back(s.id(u));
            });
        }
        straight_columns(all, components);
        std::vector<Word> weight(components.parent.size());
        std::vector<int> number(weight.size());
        std::vector<Location> locations(weight.size());
        Word total = 0;
        for (unsigned i = 0; i < patterns; ++i) {
            const Stack& s = all[i];
            s.each([&](const Tuple& u) {
                Word w = 1;
                for (int k = 0; k < layers; ++k) {
                    Word factor = s.layer(k).sizes[u[k]];
                    check(w <= std::numeric_limits<Word>::max() / factor, "produit trop grand");
                    w *= factor;
                }
                check(w <= std::numeric_limits<Word>::max() - total, "somme trop grande");
                int root = components.find(s.id(u));
                weight[root] += w;
                ++number[root];
                locations[root] = {i, u};
                total += w;
            });
        }
        int p = named_state(all.front(), 3), other = named_state(all.back(), 1);
        int rp = components.find(p), rq = components.find(other);
        int count = static_cast<int>(std::count_if(number.begin(), number.end(),
                                                   [](int n) { return n > 0; }));
        std::cout << "Classes produits : " << weight.size() << "\nÉtats uniformes : " << total
                  << "\nComposantes restreintes : " << count
                  << "\nP : classe " << p << ", " << number[rp] << " classes, " << weight[rp] << " états"
                  << "\nTypes 0,3 : classe " << other << ", " << number[rq] << " classes, "
                  << weight[rq] << " états\n";
        check(rp != rq, "références déjà reliées dans le sous-graphe");
        // Recherche dans le catalogue effectif des cycles disjoints du pont P -> {0,3}.
        std::array<int, 256> cover{};
        for (const Move& move : graph.moves)
            if (std::all_of(move.edges.begin(), move.edges.end(),
                            [](int e) { return e % 4 == 1 || e % 4 == 3; }))
                for (std::size_t j = 0; j < move.edges.size(); ++j) {
                    int e = move.edges[j];
                    int next = move.edges[(j + 1) % move.edges.size()];
                    check(e % 4 != next % 4, "pont des références non dirigé");
                    ++cover[e];
                }
        for (int e = 0; e < 256; ++e)
            check(cover[e] == (e % 4 == 1 || e % 4 == 3), "pont de références incomplet");
        components.join(p, other);
        Word connected = weight[rp] + weight[rq];
        std::cout << "États uniformes après le pont des références : " << connected << std::endl;
        int attached = 0;
        bool made_progress;
        do {
            made_progress = false;
            for (int root = 0; root < int(number.size()); ++root) {
                if (number[root] == 0 || components.find(root) == components.find(p)) continue;
                check(number[root] == 1, "petite composante à plusieurs classes");
                const Location& loc = locations[root];
                if (bridge(graph, all[loc.pattern], loc, components, p)) {
                    ++attached;
                    connected += weight[root];
                    made_progress = true;
                }
            }
        } while (made_progress);
        std::cout << "Petites composantes rattachées sur une interface : " << attached << '\n';
        for (int root = 0; root < int(number.size()); ++root) {
            if (!number[root] || components.find(root) == components.find(p)) continue;
            const Location& loc = locations[root];
            check(winding_detour(graph, all[loc.pattern], loc, components, p),
                  "aucun détour certifié pour une composante restante");
            connected += weight[root];
        }
        std::cout << "États uniformes certifiés dans la composante de P : " << connected
                  << "\nÉtats uniformes restant hors certificat : " << total - connected << '\n';
        check(connected == total, "couverture incomplète de la sous-fibre uniforme");
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
