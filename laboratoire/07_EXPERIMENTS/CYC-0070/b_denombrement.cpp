// CYC-0070. Comptage étiqueté par matrices de lignes, sans catalogue de mouvements.
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using Count = std::uint64_t;
using Matrix = std::array<std::array<std::uint16_t, 16>, 16>;

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

unsigned weight(unsigned mask) {
    return __builtin_popcount(mask);
}

// Une ligne a quatre cellules A, chacune avec trois choix horizontaux.
// Pour chaque choix, les quotas aux B imposent le masque entrant.
Matrix row(unsigned a, unsigned b, int direction, bool observed) {
    Matrix result{};
    for (int code = 0; code < 81; ++code) {
        int digits = code;
        std::array<int, 4> words{};
        for (int x = 0; x < 4; ++x) {
            int singleton = 1 << (digits % 3);
            digits /= 3;
            words[x] = (a & (1u << x)) ? singleton : (7 ^ singleton);
        }
        if (observed && !(words[0] & 1)) continue;
        int incoming = 0, outgoing = 0;
        bool valid = true;
        for (int x = 0; x < 4; ++x) {
            int left = (x - direction + 4) % 4;
            int missing = 2 - int((b >> x) & 1) - (words[x] & 1) - ((words[left] >> 1) & 1);
            if (missing < 0 || missing > 1) {
                valid = false;
                break;
            }
            incoming |= missing << x;
            outgoing |= ((words[x] >> 2) & 1) << x;
        }
        if (valid) ++result[incoming][outgoing];
    }
    return result;
}

Matrix multiply(const Matrix& left, const Matrix& right) {
    Matrix product{};
    for (int i = 0; i < 16; ++i)
        for (int j = 0; j < 16; ++j) {
            if (!left[i][j]) continue;
            for (int k = 0; k < 16; ++k)
                product[i][k] += left[i][j] * right[j][k];
        }
    // Deux lignes entières ne portent que 3^8 = 6 561 choix au plus.
    return product;
}

struct Transfer {
    int direction;
    std::vector<Matrix> two;
    std::vector<Matrix> seen_two;

    Transfer(int d, bool with_observation) : direction(d), two(65536) {
        std::array<Matrix, 256> rows{}, seen_rows{};
        if (with_observation) seen_two.resize(65536);
        for (int i = 0; i < 256; ++i) {
            rows[i] = row(i >> 4, i & 15, d, false);
            if (with_observation) seen_rows[i] = row(i >> 4, i & 15, d, true);
        }
        for (int i = 0; i < 256; ++i)
            for (int j = 0; j < 256; ++j) {
                two[256*i+j] = multiply(rows[i], rows[j]);
                if (with_observation) seen_two[256*i+j] = multiply(seen_rows[i], rows[j]);
            }
    }

    unsigned count(unsigned a, unsigned b, bool observed = false) const {
        std::array<unsigned, 4> keys{};
        for (int i = 0; i < 4; ++i) {
            int shift = 4 * ((direction * i + 4) % 4);
            keys[i] = 16 * ((a >> shift) & 15) + ((b >> shift) & 15);
        }
        const auto& left_table = observed ? seen_two : two;
        const auto& left = left_table[256*keys[0]+keys[1]];
        const auto& right = two[256*keys[2]+keys[3]];
        // La somme de la trace est bornée par 3^16.
        unsigned trace = 0;
        for (int i = 0; i < 16; ++i)
            for (int j = 0; j < 16; ++j)
                trace += unsigned(left[i][j]) * right[j][i];
        return trace;
    }
};

// Les trois nombres sont ordonnés par couche représentée : 0, 1/3 et 2.
using LayerCounts = std::array<unsigned, 3>;
LayerCounts factors(const Transfer& minus, const Transfer& plus, unsigned a, unsigned b) {
    return {minus.count(a, b, true), plus.count(a, b), minus.count(a, b)};
}

struct Profile {
    unsigned candidates = 0, realizable = 0;
    std::array<std::array<Count, 2>, 2> split{};
    std::array<std::array<Count, 2>, 2> free_split{};

    Count total() const {
        return split[0][0] + split[0][1] + split[1][0] + split[1][1];
    }
};

void add(Count& target, Count term) {
    require(target <= std::numeric_limits<Count>::max() - term, "somme trop grande");
    target += term;
}

int main() {
    Transfer minus(-1, true), plus(1, false);
    require(factors(minus, plus, 0, 0) == LayerCounts{278,417,417}, "masques nuls");
    require(factors(minus, plus, 65535, 65535) == LayerCounts{139,417,417}, "masques pleins");
    require(minus.count(0x3333, 0xcccc, true) == 0, "paire incompatible");
    std::vector<LayerCounts> diag(65536);
    for (unsigned s = 0; s < 65536; ++s)
        if (weight(s) == 8) diag[s] = factors(minus, plus, s, s);

    std::cout << "j1\tj2\tp\tq\tquadruplets\trealisables\tM0p_v0=0\tM0p_v0=1\t"
                 "M0q_v0=0\tM0q_v0=1\torientations\n";
    for (int p = 0; p < 16; ++p) for (int q = p+1; q < 16; ++q) {
        std::array<std::array<Profile, 4>, 4> profiles{};
        unsigned exchanged = (1u << p) | (1u << q);
        for (unsigned common = 0; common < 65536; ++common) {
            if ((common & exchanged) || weight(common) != 7) continue;
            unsigned u = common | (1u << p), v = common | (1u << q);
            std::array<std::array<LayerCounts, 2>, 2> options{{
                {diag[u], factors(minus, plus, u, v)}, {factors(minus, plus, v, u), diag[v]}
            }};
            for (int j1 = 0; j1 < 4; ++j1) for (int j2 = j1+1; j2 < 4; ++j2) {
                Profile& profile = profiles[j1][j2];
                for (int first = 0; first < 2; ++first) {
                    int current = first;
                    Count suffix = 1;
                    LayerCounts at_zero{};
                    for (int k = 0; k < 4; ++k) {
                        int next = current ^ (k == j1 || k == j2);
                        const LayerCounts& counts = options[current][next];
                        if (k == 0) {
                            at_zero = counts;
                        } else {
                            unsigned factor = counts[k == 3 ? 1 : k];
                            require(!factor || suffix <= std::numeric_limits<Count>::max() / factor,
                                    "produit trop grand");
                            suffix *= factor;
                        }
                        current = next;
                    }
                    require(current == first, "interfaces non fermees");
                    require(at_zero[0] <= at_zero[2], "observation plus grande que la fibre libre");
                    require(!at_zero[2] || suffix <= std::numeric_limits<Count>::max() / at_zero[2],
                            "produit de quatre couches trop grand");
                    Count n = suffix * at_zero[0];
                    ++profile.candidates;
                    if (n) ++profile.realizable;
                    unsigned bit_zero = (first ? v : u) & 1;
                    add(profile.split[first][bit_zero], n);
                    add(profile.free_split[first][bit_zero], suffix * at_zero[2]);
                }
            }
        }
        for (int j1 = 0; j1 < 4; ++j1) for (int j2 = j1+1; j2 < 4; ++j2) {
            const auto& profile = profiles[j1][j2];
            require(profile.candidates == 6864, "nombre de quadruplets");
            // La complémentation inverse les deux lectures, la phase et le bit vertical 0.
            // On contrôle le décompte relatif à chaque lecture à partir du calcul libre.
            for (int phase = 0; phase < 2; ++phase) for (int bit = 0; bit < 2; ++bit)
                require(profile.free_split[phase][bit] ==
                        profile.split[phase][bit] + profile.split[1-phase][1-bit],
                        "controle des deux lectures par complement");
            if (p == 0 && q == 10 && j1 == 1 && j2 == 3)
                require(profile.total() == 1185581126728ULL, "controle CYC-0064");
            std::cout << j1 << '\t' << j2 << '\t' << p << '\t' << q << '\t'
                      << profile.candidates << '\t' << profile.realizable;
            for (const auto& phase : profile.split)
                for (Count n : phase) std::cout << '\t' << n;
            std::cout << '\t' << profile.total() << '\n';
        }
    }
}
