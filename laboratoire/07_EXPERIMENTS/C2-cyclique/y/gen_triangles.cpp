// Programme Y : sous-famille T des matrices dont trois lignes sont dans une
// même orbite de rotation (« triangles »), énumérée directement.
//
// Variables et codage identiques à gen_cnf.cpp. Pour chaque triplet de lignes
// (i < k < l), chaque mot w minimal dans son orbite, et chaque paire de
// décalages (s, t), on pose r_i = w, r_k = rot^s(w), r_l = rot^t(w), on garde
// les positions où le motif (w_j, r_k[j], r_l[j]) est la projection d'une
// colonne de A, et on énumère toutes les façons de compléter les deux autres
// lignes. Toute matrice de T est, à rotation près, obtenue ainsi (on peut
// tourner la matrice pour que r_i soit le minimum de son orbite), et la
// clause ne dépend que de l'orbite de la matrice. Les clauses ont au plus
// trois littéraux : f(w), f(r_p), f(r_q).
// Chaque clause est une clause de la formule complète : insatisfiabilité de
// la sous-formule ⇒ insatisfiabilité de la formule complète.
//
// Usage : gen_triangles n sortie.cnf sortie.mat [plafond]
//   plafond (facultatif) : nombre maximal de complétions énumérées par
//   (i, k, l, w, s, t) ; par défaut aucun. Avec un plafond la famille est
//   plus petite mais reste correcte (sous-ensemble de clauses valides).
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

static const int A[6] = {0b00111, 0b01011, 0b01100, 0b01101, 0b10001, 0b10010};
static int n, BITS;
static uint32_t MASK;
static std::vector<int32_t> lit;
static int cb[6][5];

static std::vector<uint64_t> tk, tv;
static uint64_t occ = 0;
static void inserer(uint64_t k, uint64_t v);
static void agrandir() {
    std::vector<uint64_t> ak, av;
    ak.swap(tk);
    av.swap(tv);
    tk.assign(ak.size() * 2, 0);
    tv.assign(ak.size() * 2, 0);
    occ = 0;
    for (size_t i = 0; i < ak.size(); ++i)
        if (ak[i]) inserer(ak[i], av[i]);
}
static void inserer(uint64_t k, uint64_t v) {
    size_t m = tk.size() - 1, p = ((k * 0x9E3779B97F4A7C15ULL) >> 17) & m;
    while (tk[p]) {
        if (tk[p] == k) return;
        p = (p + 1) & m;
    }
    tk[p] = k;
    tv[p] = v;
    if (++occ * 2 > tk.size()) agrandir();
}
static bool contient(uint64_t k) {
    size_t m = tk.size() - 1, p = ((k * 0x9E3779B97F4A7C15ULL) >> 17) & m;
    while (tk[p]) {
        if (tk[p] == k) return true;
        p = (p + 1) & m;
    }
    return false;
}

static uint64_t matrices = 0, plafonnes = 0;
static long long plafond = -1;

static uint32_t rot(uint32_t x, int s) {  // rotation de s crans
    if (s == 0) return x;
    return ((x << s) | (x >> (n - s))) & MASK;
}

// pour une ligne complète, ajout de la clause
static void clause_de(const uint32_t* row, const int* col) {
    ++matrices;
    int32_t c[5];
    int k = 0;
    for (int i = 0; i < 5; ++i) {
        int32_t l = lit[row[i]];
        if (l == -1) return;
        if (l == 1) continue;
        c[k++] = l;
    }
    std::sort(c, c + k);
    int m = 0;
    for (int i = 0; i < k; ++i)
        if (!m || c[m - 1] != c[i]) c[m++] = c[i];
    for (int i = 0; i < m; ++i)
        for (int j = i + 1; j < m; ++j)
            if (c[i] == -c[j]) return;
    if (m > 3) { std::fprintf(stderr, "clause trop longue : erreur\n"); std::exit(1); }
    uint64_t key = 0;
    for (int i = 0; i < m; ++i) key = (key << BITS) | (2 * (uint64_t)std::abs(c[i]) + (c[i] < 0));
    key |= (uint64_t)m << 61;
    uint64_t code = 0;
    for (int j = n - 1; j >= 0; --j) code = code * 6 + (uint64_t)col[j];
    inserer(key, code + 1);
}

int main(int argc, char** argv) {
    if (argc != 4 && argc != 5) { std::fprintf(stderr, "usage: gen_triangles n sortie.cnf sortie.mat [plafond]\n"); return 2; }
    auto t0 = std::chrono::steady_clock::now();
    n = std::atoi(argv[1]);
    if (argc == 5) plafond = std::atoll(argv[4]);
    MASK = (1u << n) - 1;
    uint32_t N = 1u << n;
    int V = 0;
    std::vector<uint32_t> reps_orbite;  // mots minimaux dans leur orbite
    {
        std::vector<uint32_t> neck(N);
        for (uint32_t x = 0; x < N; ++x) {
            uint32_t best = x, y = x;
            for (int r = 1; r < n; ++r) {
                y = ((y >> 1) | ((y & 1) << (n - 1))) & MASK;
                best = std::min(best, y);
            }
            neck[x] = best;
            if (best == x) reps_orbite.push_back(x);
        }
        std::vector<int32_t> var(N, 0);
        for (uint32_t x = 0; x < N; ++x)
            if (std::min(neck[x], neck[(~x) & MASK]) == x) var[x] = ++V;
        lit.assign(N, 0);
        for (uint32_t x = 0; x < N; ++x) {
            if (neck[x] == neck[(~x) & MASK]) { std::fprintf(stderr, "orbite autocomplémentaire\n"); return 1; }
            uint32_t rep = std::min(neck[x], neck[(~x) & MASK]);
            lit[x] = (neck[x] == rep) ? var[rep] : -var[rep];
        }
    }
    BITS = 1;
    while ((1ull << BITS) <= (uint64_t)(2 * V + 1)) ++BITS;
    if (BITS * 3 > 61) { std::fprintf(stderr, "clés trop longues\n"); return 1; }
    for (int a = 0; a < 6; ++a)
        for (int i = 0; i < 5; ++i) cb[a][i] = (A[a] >> (4 - i)) & 1;
    tk.assign(1 << 16, 0);
    tv.assign(1 << 16, 0);

    std::vector<uint32_t> rw(n);
    for (int i = 0; i < 5; ++i)
        for (int k = i + 1; k < 5; ++k)
            for (int l = k + 1; l < 5; ++l) {
                int autres[2], na = 0;
                for (int p = 0; p < 5; ++p)
                    if (p != i && p != k && p != l) autres[na++] = p;
                // colonnes de A par motif (b_i, b_k, b_l)
                std::vector<int> parmotif[8];
                for (int a = 0; a < 6; ++a) parmotif[cb[a][i] * 4 + cb[a][k] * 2 + cb[a][l]].push_back(a);
                std::vector<int> interdits;
                for (int m = 0; m < 8; ++m)
                    if (parmotif[m].empty()) interdits.push_back(m);
                for (uint32_t w : reps_orbite) {
                    if (w == MASK) continue;  // ligne constante 1 : clause vraie
                    for (int s = 0; s < n; ++s) rw[s] = rot(w, s);
                    for (int s = 0; s < n; ++s)
                        for (int t = 0; t < n; ++t) {
                            uint32_t x = w, y = rw[s], z = rw[t];
                            bool ok = true;
                            for (int m : interdits) {
                                uint32_t e = ((m & 4) ? x : ~x) & ((m & 2) ? y : ~y) & ((m & 1) ? z : ~z) & MASK;
                                if (e) { ok = false; break; }
                            }
                            if (!ok) continue;
                            // complétions : produit des choix par position
                            std::vector<const std::vector<int>*> choix(n);
                            for (int j = 0; j < n; ++j) {
                                int m = ((x >> j) & 1) * 4 + ((y >> j) & 1) * 2 + ((z >> j) & 1);
                                choix[j] = &parmotif[m];
                            }
                            int col[32];
                            int idx[32] = {0};
                            long long nb = 0;
                            while (true) {
                                uint32_t row[5] = {0, 0, 0, 0, 0};
                                for (int j = 0; j < n; ++j) {
                                    col[j] = (*choix[j])[idx[j]];
                                    for (int r = 0; r < 5; ++r) row[r] |= (uint32_t)cb[col[j]][r] << j;
                                }
                                clause_de(row, col);
                                ++nb;
                                if (plafond >= 0 && nb >= plafond) { ++plafonnes; break; }
                                int j = 0;
                                while (j < n && ++idx[j] == (int)choix[j]->size()) { idx[j] = 0; ++j; }
                                if (j == n) break;
                            }
                        }
                }
            }
    // subsomption
    uint64_t codemask = (1ull << BITS) - 1;
    std::vector<std::pair<uint64_t, uint64_t>> garde;
    for (size_t p = 0; p < tk.size(); ++p) {
        uint64_t k = tk[p];
        if (!k) continue;
        int m = (int)(k >> 61);
        uint64_t body = k & ((1ull << 61) - 1), code[5];
        for (int i = m - 1; i >= 0; --i) { code[i] = body & codemask; body >>= BITS; }
        bool sub = false;
        for (int s = 1; s < (1 << m) - 1 && !sub; ++s) {
            uint64_t kk = 0;
            int t = 0;
            for (int i = 0; i < m; ++i)
                if (s >> i & 1) { kk = (kk << BITS) | code[i]; ++t; }
            kk |= (uint64_t)t << 61;
            if (contient(kk)) sub = true;
        }
        if (!sub) garde.push_back({k, tv[p] - 1});
    }
    std::sort(garde.begin(), garde.end());
    FILE* f = std::fopen(argv[2], "w");
    FILE* g = std::fopen(argv[3], "w");
    std::fprintf(f, "p cnf %d %zu\n-1 0\n", V, garde.size() + 1);
    std::fprintf(g, "idempotence\n");
    for (auto& [k, code] : garde) {
        int m = (int)(k >> 61);
        uint64_t body = k & ((1ull << 61) - 1);
        int32_t c[5];
        for (int i = m - 1; i >= 0; --i) {
            uint64_t cc = body & codemask;
            body >>= BITS;
            c[i] = (int32_t)(cc >> 1) * ((cc & 1) ? -1 : 1);
        }
        for (int i = 0; i < m; ++i) std::fprintf(f, "%d ", c[i]);
        std::fprintf(f, "0\n");
        uint64_t x = code;
        for (int j = 0; j < n; ++j) { std::fputc('1' + (int)(x % 6), g); x /= 6; }
        std::fputc('\n', g);
    }
    std::fclose(f);
    std::fclose(g);
    double t = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::printf("n=%d variables=%d clauses=%zu (avant subsomption %llu) matrices=%llu plafonnees=%llu temps=%.1fs\n",
                n, V, garde.size() + 1, (unsigned long long)occ, (unsigned long long)matrices,
                (unsigned long long)plafonnes, t);
    return 0;
}
