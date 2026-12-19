// Normalisation d'un feuillet avec deux voisins de classes prescrites.
#include "couplages.hpp"

struct Edge { int type, layer, x; };
struct Gate { int layer, x, helper_edge; vector<Cycle> paths; };
struct PairPassage { int left_edge, right_edge; Relations classes; };
using Ring = array<int, 6>;

Cycle read_path() {
    Cycle path;
    int length;
    cin >> length;
    for (int i = 0; i < length; ++i) {
        int e;
        cin >> e;
        path.mask |= bit(e);
        if (i % 2 == 0) path.even |= bit(e);
    }
    return path;
}

// Le complément des positions paires sur le chemin permet l'ouverture.
// En retour, les positions paires doivent être occupées.
bool opens(Word w, Cycle path) {
    return (w & path.mask) == (path.mask ^ path.even);
}
bool closes(Word w, Cycle path) {
    return (w & path.mask) == path.even;
}

Relations passage(const Gate &first, const Gate &second) {
    Relations classes(sizes.size());
    unordered_set<Word, Hash> visited;
    for (Word matching : matchings) {
        for (Cycle p1 : first.paths) {
            if (!opens(matching, p1)) continue;
            Word middle = matching ^ p1.mask;
            for (Cycle p2 : second.paths) {
                if (!opens(middle, p2)) continue;
                Word start = middle ^ p2.mask;
                if (!visited.insert(start).second) continue;
                vector<Word> queue{start};
                set<int> endpoints;
                for (size_t p = 0; p < queue.size(); ++p) {
                    Word w = queue[p];
                    for (Cycle q2 : second.paths) {
                        if (!closes(w, q2)) continue;
                        Word after = w ^ q2.mask;
                        for (Cycle q1 : first.paths) {
                            if (closes(after, q1)) {
                                int i = index_of.at(after ^ q1.mask);
                                endpoints.insert(component[i]);
                            }
                        }
                    }
                    neighbors(w, [&](Word other) {
                        if (visited.insert(other).second) queue.push_back(other);
                    });
                }
                for (int c : endpoints) classes[c].insert(endpoints.begin(), endpoints.end());
            }
        }
    }
    return classes;
}

// Dans les deux autres sens du circuit, les A de même ligne ont soit
// la même abscisse (type 2), soit un décalage de feuillet (type 1).
bool first_straight_move_to_root(const Ring &ring, int root, const vector<Edge> &edges,
                                 const vector<int> &singles, const vector<Relations> &straight) {
    for (int target = 0; target < 6; ++target) {
        Relations usable(sizes.size());
        for (size_t i = 0; i < singles.size(); ++i) {
            auto active = edges[singles[i]];
            bool available = true;
            for (int shift = 1; shift < 6; ++shift) {
                int x = (active.x + (active.type == 1 ? shift : 0)) % 6;
                auto edge = find_if(edges.begin(), edges.end(), [&](Edge e) {
                    return e.x == x && e.type == active.type && e.layer == active.layer;
                });
                assert(edge != edges.end());
                if (intersection[ring[(target + shift) % 6]] & bit(edge - edges.begin())) {
                    available = false;
                    break;
                }
            }
            if (available) append(usable, straight[i]);
        }
        if (connected(root, usable).count(ring[target])) return true;
    }
    return false;
}

int main() {
    int n, ncycles;
    cin >> n;
    assert(n == 36);
    rows.resize(n);
    for (auto &row : rows) for (auto &edge : row) cin >> edge.first >> edge.second;
    cin >> ncycles;
    for (int i = 0; i < ncycles; ++i) cycles.push_back(read_path());
    vector<Edge> edges(3*n);
    vector<int> singles;
    Word reference = 0;
    for (int i = 0; i < int(edges.size()); ++i) {
        auto &[type, layer, x] = edges[i];
        cin >> type >> layer >> x;
        if (type == 1) reference |= bit(i);
        if (type <= 2 && (layer == 1 || layer == 2)) singles.push_back(i);
    }
    vector<Gate> odd, even;
    int k, x, helper, npaths;
    while (cin >> k >> x >> helper >> npaths) {
        Gate gate{k, x, helper, {}};
        for (int i = 0; i < npaths; ++i) gate.paths.push_back(read_path());
        (k % 2 ? odd : even).push_back(std::move(gate));
    }
    assert(odd.size() == 17 && even.size() == 17);
    enumerate((1ULL << n) - 1, 0, 0);
    classify();
    int root = component[index_of.at(reference)];
    const int nclass = sizes.size();
    assert(matchings.size() == 281268 && nclass == 21);

    vector<PairPassage> passages;
    for (const auto &first : odd) {
        for (const auto &second : even) {
            passages.push_back({first.helper_edge, second.helper_edge, passage(first, second)});
        }
    }
    bool bad[21][21][21] = {};
    int good = 0, minimum = nclass;
    for (int left = 0; left < nclass; ++left) {
        for (int right = 0; right < nclass; ++right) {
            Relations available(nclass);
            for (const auto &p : passages) {
                if (!(intersection[left] & bit(p.left_edge)) && !(intersection[right] & bit(p.right_edge))) {
                    append(available, p.classes);
                }
            }
            auto reachable = connected(root, available);
            good += int(reachable.size()) == nclass;
            minimum = min(minimum, int(reachable.size()));
            for (int t = 0; t < nclass; ++t) bad[left][t][right] = !reachable.count(t);
            if (left == root) assert(int(reachable.size()) == nclass);
        }
    }
    cout << "Paires de passages " << passages.size() << ", paires de voisins couvrant 21 classes "
         << good << "/441, minimum couvert " << minimum << endl;

    // Recherche exhaustive des mots cycliques dont chacun des six centres échoue.
    vector<Ring> traps;
    for (int a = 0; a < nclass; ++a)
    for (int b = 0; b < nclass; ++b)
    for (int c = 0; c < nclass; ++c) if (bad[a][b][c])
    for (int d = 0; d < nclass; ++d) if (bad[b][c][d])
    for (int e = 0; e < nclass; ++e) if (bad[c][d][e])
    for (int f = 0; f < nclass; ++f) {
        if (bad[d][e][f] && bad[e][f][a] && bad[f][a][b]) traps.push_back({a,b,c,d,e,f});
    }
    assert(traps.size() == 6);
    vector<Relations> straight;
    for (int e : singles) straight.push_back(through(bit(e)));
    for (const Ring &ring : traps) {
        for (int id : ring) { assert(sizes[id] == 1); cout << id << ' '; }
        assert(first_straight_move_to_root(ring, root, edges, singles, straight));
        cout << "raccordé par tours bichromes" << endl;
    }
    cout << "Tout sextuplet obtient la classe de P, puis la propage aux cinq voisins successifs." << endl;
}
