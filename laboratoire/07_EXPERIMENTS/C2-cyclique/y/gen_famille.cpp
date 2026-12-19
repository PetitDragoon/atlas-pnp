// Programme Y : CNF restreinte à une famille de matrices (relaxation exacte).
//
// Même variables et même codage que gen_cnf.cpp (une variable par paire
// d'orbites {O, ¬O}, pliage et cyclicité par construction). On n'engendre la
// clause f(r1) ∨ … ∨ f(r5) que pour les matrices c ∈ S^n, S parcourant une
// liste de sous-alphabets de A, et on ne garde que les clauses d'au plus L
// littéraux. Chaque clause gardée est une clause de la formule complète : si
// la formule restreinte est insatisfiable, la formule complète l'est aussi,
// donc aucune symétrie pliée, idempotente et cyclique n'existe.
// (Si elle est satisfiable, on ne conclut rien sans vérifier le modèle.)
//
// Usage : gen_famille n L alphabets sortie.cnf [matrices.txt]
//   alphabets : liste séparée par des virgules, colonnes numérotées 1…6,
//               par exemple « 123,1256 » ; « tous3 » = tous les triplets,
//               « tous4 » = tous les quadruplets, « tout » = {1,…,6}.
//   matrices.txt (facultatif) : une matrice génératrice par clause gardée.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <unordered_map>
#include <vector>

static const int A[6] = {0b00111, 0b01011, 0b01100, 0b01101, 0b10001, 0b10010};
static inline int bit(int a, int i) { return (A[a] >> (4 - i)) & 1; }

static int n, L, premier, col[32];
static uint32_t MASK, ligne[5];
static std::vector<int32_t> lit;
static std::vector<int> S;
static int BITS;
static uint64_t feuilles = 0;
static bool garder_matrices = false;
// clé -> matrice génératrice (chaîne) ; la valeur est vide si non demandée
static std::unordered_map<uint64_t, std::string> clauses;

static void feuille() {
    ++feuilles;
    int32_t c[5];
    int k = 0;
    for (int i = 0; i < 5; ++i) {
        int32_t l = lit[ligne[i]];
        if (l == -1) return;  // f(1…1) = 1 : clause vraie
        if (l == 1) continue; // f(0…0) = 0 : littéral faux
        c[k++] = l;
    }
    std::sort(c, c + k);
    int m = 0;
    for (int i = 0; i < k; ++i)
        if (!m || c[m - 1] != c[i]) c[m++] = c[i];
    if (m > L) return;
    for (int i = 0; i < m; ++i)
        for (int j = i + 1; j < m; ++j)
            if (c[i] == -c[j]) return;
    uint64_t key = 0;
    for (int i = 0; i < m; ++i) key = (key << BITS) | (2 * (uint64_t)std::abs(c[i]) + (c[i] < 0));
    key |= (uint64_t)m << 61;
    auto it = clauses.find(key);
    if (it != clauses.end()) return;
    std::string mat;
    if (garder_matrices)
        for (int j = 0; j < n; ++j) mat.push_back((char)('1' + col[j]));
    clauses.emplace(key, mat);
}

static void dfs(int j) {
    if (j == n) { feuille(); return; }
    for (size_t t = (j == 0 ? 0 : premier); t < S.size(); ++t) {
        if (j == 0) premier = (int)t;
        int a = S[t];
        col[j] = a;
        uint32_t s[5];
        for (int i = 0; i < 5; ++i) { s[i] = ligne[i]; ligne[i] |= (uint32_t)bit(a, i) << j; }
        dfs(j + 1);
        for (int i = 0; i < 5; ++i) ligne[i] = s[i];
    }
}

int main(int argc, char** argv) {
    if (argc < 5) { std::fprintf(stderr, "usage: gen_famille n L alphabets sortie.cnf [matrices]\n"); return 2; }
    n = std::atoi(argv[1]);
    L = std::atoi(argv[2]);
    garder_matrices = argc >= 6;
    MASK = (1u << n) - 1;
    uint32_t N = 1u << n;
    std::vector<uint32_t> neck(N);
    for (uint32_t x = 0; x < N; ++x) {
        uint32_t best = x, y = x;
        for (int r = 1; r < n; ++r) {
            y = ((y >> 1) | ((y & 1) << (n - 1))) & MASK;
            best = std::min(best, y);
        }
        neck[x] = best;
    }
    std::vector<int32_t> var(N, 0);
    int V = 0;
    for (uint32_t x = 0; x < N; ++x)
        if (std::min(neck[x], neck[(~x) & MASK]) == x) var[x] = ++V;
    lit.assign(N, 0);
    for (uint32_t x = 0; x < N; ++x) {
        if (neck[x] == neck[(~x) & MASK]) { std::fprintf(stderr, "orbite autocomplémentaire\n"); return 1; }
        uint32_t rep = std::min(neck[x], neck[(~x) & MASK]);
        lit[x] = (neck[x] == rep) ? var[rep] : -var[rep];
    }
    neck.clear(); neck.shrink_to_fit();
    var.clear(); var.shrink_to_fit();
    BITS = 1;
    while ((1ull << BITS) <= (uint64_t)(2 * V + 1)) ++BITS;
    if (BITS * 5 > 61) { std::fprintf(stderr, "clés trop longues\n"); return 1; }
    // liste des alphabets
    std::vector<std::vector<int>> alphabets;
    std::string spec = argv[3];
    auto sous = [&](int taille) {
        for (int m = 0; m < 64; ++m)
            if (__builtin_popcount(m) == taille) {
                std::vector<int> s;
                for (int a = 0; a < 6; ++a) if (m >> a & 1) s.push_back(a);
                alphabets.push_back(s);
            }
    };
    if (spec == "tous3") sous(3);
    else if (spec == "tous4") sous(4);
    else if (spec == "tout") sous(6);
    else {
        size_t p = 0;
        while (p <= spec.size()) {
            size_t q = spec.find(',', p);
            if (q == std::string::npos) q = spec.size();
            std::vector<int> s;
            for (size_t i = p; i < q; ++i) s.push_back(spec[i] - '1');
            std::sort(s.begin(), s.end());
            alphabets.push_back(s);
            p = q + 1;
        }
    }
    for (auto& s : alphabets) { S = s; dfs(0); }
    // subsomption
    uint64_t codemask = (1ull << BITS) - 1;
    std::vector<uint64_t> cles;
    for (auto& [k, v] : clauses) {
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
            if (clauses.count(kk)) sub = true;
        }
        if (!sub) cles.push_back(k);
    }
    std::sort(cles.begin(), cles.end());
    FILE* f = std::fopen(argv[4], "w");
    std::fprintf(f, "p cnf %d %zu\n-1 0\n", V, cles.size() + 1);
    FILE* g = garder_matrices ? std::fopen(argv[5], "w") : nullptr;
    if (g) std::fprintf(g, "c clause 1 : f(0…0) = 0 (idempotence)\n");
    for (uint64_t k : cles) {
        int m = (int)(k >> 61);
        uint64_t body = k & ((1ull << 61) - 1);
        int32_t c[5];
        for (int i = m - 1; i >= 0; --i) {
            uint64_t code = body & codemask;
            body >>= BITS;
            c[i] = (int32_t)(code >> 1) * ((code & 1) ? -1 : 1);
        }
        for (int i = 0; i < m; ++i) std::fprintf(f, "%d ", c[i]);
        std::fprintf(f, "0\n");
        if (g) std::fprintf(g, "%s\n", clauses[k].c_str());
    }
    std::fclose(f);
    if (g) std::fclose(g);
    std::printf("n=%d L=%d alphabets=%zu variables=%d clauses=%zu (avant subsomption %zu) matrices=%llu\n", n,
                L, alphabets.size(), V, cles.size() + 1, clauses.size(), (unsigned long long)feuilles);
    return 0;
}
