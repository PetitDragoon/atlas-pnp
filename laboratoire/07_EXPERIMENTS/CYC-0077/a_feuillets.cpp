// Classement des couplages d'un feuillet, puis calcul des passages par un ou deux tours.
#include "couplages.hpp"

struct Edge {
    int type, layer, x;
};

int main() {
    int n, ncycles;
    cin >> n;
    assert(n == 36);
    rows.resize(n);
    for (auto &row : rows) for (auto &edge : row) cin >> edge.first >> edge.second;
    cin >> ncycles;
    cycles.resize(ncycles);
    for (auto &cycle : cycles) {
        int length;
        cin >> length;
        for (int i = 0; i < length; ++i) {
            int e;
            cin >> e;
            cycle.mask |= bit(e);
            if (i % 2 == 0) cycle.even |= bit(e);
        }
    }
    vector<Edge> edges(3*n);
    Word reference = 0, vertical = 0;
    vector<int> singles, layer1, layer2;
    for (int i = 0; i < int(edges.size()); ++i) {
        auto &[type, layer, x] = edges[i];
        cin >> type >> layer >> x;
        if (type == 1) reference |= bit(i);
        if (type == 3) vertical |= bit(i);
        if (type <= 2 && (layer == 1 || layer == 2)) {
            singles.push_back(i);
            (layer == 1 ? layer1 : layer2).push_back(i);
        }
    }
    assert(cin);
    enumerate((1ULL << n) - 1, 0, 0);
    classify();
    int root = component[index_of.at(reference)];
    assert(root == component[index_of.at(vertical)]);
    assert(matchings.size() == 281268 && sizes.size() == 21 && sizes[root] == 219372);
    int regular_count = 0;
    for (size_t i = 0; i < sizes.size(); ++i) {
        if (sizes[i] > 1) {
            assert(intersection[i] == 0);
            regular_count += sizes[i];
        }
    }
    assert(regular_count == 281256);
    cout << "Couplages " << matchings.size() << ", classes " << sizes.size()
         << ", couplages des classes non singletons " << regular_count << endl;

    vector<Relations> single_relations;
    Relations one(sizes.size());
    for (int e : singles) {
        auto rel = through(bit(e));
        append(one, rel);
        single_relations.push_back(std::move(rel));
    }
    auto reachable = connected(root, one);
    for (size_t c = 0; c < sizes.size(); ++c) if (sizes[c] > 1) assert(reachable.count(c));
    cout << "Classes atteintes avec un tour disponible par étape " << reachable.size() << endl;

    // Dans un autre feuillet translaté en y par shift, une ligne de type 1
    // rencontre l'abscisse x+shift et une ligne de type 2 rencontre l'abscisse x.
    int checks = 0;
    for (size_t helper = 0; helper < sizes.size(); ++helper) {
        if (sizes[helper] != 1) continue;
        for (int shift = 1; shift <= 5; ++shift) {
            Relations available(sizes.size());
            for (size_t i = 0; i < singles.size(); ++i) {
                Edge active = edges[singles[i]];
                int x = (active.x + (active.type == 1 ? shift : 0)) % 6;
                auto partner = find_if(edges.begin(), edges.end(), [&](Edge e) {
                    return e.x == x && e.type == active.type && e.layer == active.layer;
                });
                assert(partner != edges.end());
                if (!(intersection[helper] & bit(partner - edges.begin()))) append(available, single_relations[i]);
            }
            auto accessible = connected(root, available);
            for (size_t c = 0; c < sizes.size(); ++c) if (sizes[c] > 1) assert(accessible.count(c));
            ++checks;
        }
    }
    cout << "Contrôles avec un feuillet auxiliaire singleton " << checks << endl;

    Relations two(sizes.size());
    int pairs = 0;
    for (int e : layer1) {
        for (int f : layer2) {
            append(two, through(bit(e) | bit(f)));
            ++pairs;
            if (connected(root, two).size() == sizes.size()) {
                cout << "Les " << sizes.size() << " classes sont reliées après " << pairs
                     << " paires de tours examinées." << endl;
                return 0;
            }
        }
    }
    return 1;
}
