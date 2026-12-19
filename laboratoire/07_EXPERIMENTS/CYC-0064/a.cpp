// Raccord du profil de CYC-0059 par octogones de colonnes puis sorties locales.
// Réutilise le catalogue des supports et les partitions de couches de CYC-0056.
// Le main renommé n'est jamais appelé. Seul un véritable main C++ a
// implicitement le droit de finir sans une instruction return.
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#define main verifier_des_colonnes_uniformes
#include "../CYC-0056/colonnes.cpp"
#undef main
#pragma clang diagnostic pop
#include <set>


constexpr unsigned difference = 0x0401;
using Masks = std::array<unsigned, 4>;

struct Product {
    std::array<Partition, 4> parts;
    int first;
    int count = 1;
    int index(const Tuple& u) const {
        int n = 0;
        for (int k = 0; k < 4; ++k)
            n = n * int(parts[k].sizes.size()) + u[k];
        return first + n;
    }
    Tuple decode(int local) const {
        Tuple u;
        for (int k = 3; k >= 0; --k) {
            int n = int(parts[k].sizes.size());
            u[k] = local % n;
            local /= n;
        }
        return u;
    }
};

using Precursors = std::vector<std::pair<unsigned, Tuple>>;

int main() {
    Graph graph;
    std::map<unsigned, Product> products;
    Components groups;
    Precursors initial;
    unsigned initial_masks = 0;
    Word initial_total = 0;
    for (unsigned i = 0; i < patterns; ++i) {
        if (__builtin_popcount(i & difference) != 1) continue;
        const unsigned j = i ^ difference;
        const Masks masks{i, i, j, j};
        Product& p = products[i];
        p.first = int(groups.parent.size());
        for (int k = 0; k < 4; ++k) {
            p.parts[k] = partition(graph.layer[k], masks[k], masks[(k + 1) % 4]);
            p.count *= int(p.parts[k].sizes.size());
        }
        if (__builtin_popcount(i) == 8 && p.count > 0) ++initial_masks;
        for (int n = 0; n < p.count; ++n) {
            Tuple u = p.decode(n);
            check(p.index(u) == p.first + n, "numérotation produit");
            groups.parent.push_back(p.first + n);
            if (__builtin_popcount(i) == 8) {
                initial.emplace_back(i, u);
                Word w = 1;
                for (int k = 0; k < 4; ++k) {
                    Word factor = p.parts[k].sizes[u[k]];
                    check(w <= std::numeric_limits<Word>::max() / factor, "produit trop grand");
                    w *= factor;
                }
                check(w <= std::numeric_limits<Word>::max() - initial_total, "somme trop grande");
                initial_total += w;
            }
        }
    }
    std::cout << "Masques, classes et orientations du départ : " << initial_masks << ' '
              << initial.size() << ' ' << initial_total << "\nClasses tous poids : "
              << groups.parent.size() << std::endl;
    // Les supports employés par l'union doivent exister au catalogue.
    for (int c = 0; c < cells; ++c) {
        if (difference & bit(c)) continue;
        Masks vertical{};
        std::array<Word, 4> horizontal{};
        vertical.fill(1u << c);
        horizontal.fill(bit(4 * c));
        check(std::any_of(graph.moves.begin(), graph.moves.end(), [&](const Move& m) {
            return m.vertical == vertical && m.horizontal == horizontal;
        }), "octogone de colonne absent");
    }
    for (const auto& [i, p] : products) {
        for (int c = 0; c < cells; ++c) {
            if ((i | difference) & bit(c)) continue;
            // Un tel octogone utilise uniquement l'horizontale interne et la
            // verticale de chacune des couches de la colonne c, qui est cachée.
            const Product& q = products.at(i ^ bit(c));
            std::array<Relation, 4> rel;
            for (int k = 0; k < 4; ++k)
                rel[k] = transfers(p.parts[k], q.parts[k], bit(4 * c));
            for (int n = 0; n < p.count; ++n) {
                Tuple u = p.decode(n);
                for (int a : rel[0][u[0]])
                    for (int b : rel[1][u[1]])
                        for (int d : rel[2][u[2]])
                            for (int e : rel[3][u[3]])
                                groups.join(p.first + n, q.index({a,b,d,e}));
            }
        }
    }
    std::map<int, Precursors> basins;
    for (const auto& [i, p] : products) {
        for (int n = 0; n < p.count; ++n)
            basins[groups.find(p.first + n)].emplace_back(i, p.decode(n));
    }
    std::set<int> wanted;
    for (const auto& [i, u] : initial)
        wanted.insert(groups.find(products.at(i).index(u)));
    std::map<int, int> distribution;
    for (int root : wanted) ++distribution[int(basins.at(root).size())];
    std::cout << "Composantes touchant le départ : " << wanted.size()
              << " / " << basins.size() << "\nTailles :";
    for (const auto& [size, freq] : distribution) std::cout << ' ' << size << 'x' << freq;
    std::cout << std::endl;

    const IceState witness{0x5a3c63c365a3cc99ULL, 0x5c5c55c563c5ccc9ULL,
                           0x5a3c3ac535c3cca3ULL, 0x5c5a5ca555c5ccc5ULL};
    const std::vector<std::vector<int>> steps{
        {89,159,156,174,173,168,171,90}, {223,220,217,218,232,235,173,174},
        {64,131,129,158,159,92,93,66}, {128,195,194,221,223,156,158,129}
    };
    // La translation de (2,2) échange les deux colonnes 0 et 10.
    auto translate = [](int e, int shift) {
        int c = (e % 64) / 4;
        int b = ((c % 4 + shift) % 4) + 4 * ((c / 4 + shift) % 4);
        return 64 * (e / 64) + 4 * b + e % 4;
    };
    for (int shift : {0, 2}) {
        IceState state{};
        for (int e = 0; e < 256; ++e)
            if (witness[e / 64] & bit(e % 64)) {
                int f = translate(e, shift);
                state[f / 64] |= bit(f % 64);
            }
        auto interfaces = [&] {
            Masks result{};
            for (int k = 0; k < 4; ++k)
                for (int c = 0; c < cells; ++c)
                    if (state[k] & bit(4 * c + 3)) result[k] |= 1u << c;
            return result;
        };
        Masks start = interfaces();
        unsigned i = start[0], j = i ^ difference;
        check(start == Masks{i,i,j,j} && __builtin_popcount(i) == 8, "profil du témoin");
        const Product& p = products.at(i);
        Tuple u{};
        for (int k = 0; k < 4; ++k) {
            u[k] = p.parts[k].id(state[k] & 0x7777777777777777ULL);
            check(u[k] >= 0, "couche du témoin irréalisable");
        }
        for (const auto& step : steps) {
            std::vector<int> sorted;
            for (int e : step) sorted.push_back(translate(e, shift));
            std::sort(sorted.begin(), sorted.end());
            auto it = std::find_if(graph.moves.begin(), graph.moves.end(), [&](const Move& m) {
                auto other = m.edges;
                std::sort(other.begin(), other.end());
                return other == sorted;
            });
            check(it != graph.moves.end() && reverse_cycle(state, *it), "témoin non dirigé ou non caché");
        }
        Masks end = interfaces();
        check(end == Masks{end[0],end[0],end[0],end[0]}, "arrivée non uniforme");
        int root = groups.find(p.index(u));
        check(wanted.erase(root) == 1, "composante du témoin");
        std::cout << "Témoin de translation " << shift << " : masque " << i
                  << ", classe " << p.index(u) << ", composante de "
                  << basins.at(root).size() << " classes, arrivée uniforme " << end[0] << '\n';
    }
    check(wanted.empty(), "reste des composantes sans témoin");
    std::cout << "Classes initiales restant à rattacher : 0\n";
}
