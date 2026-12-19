// Programme Y : pour chaque clause d'un noyau, retrouve une matrice c ∈ A^n
// qui l'engendre (même codage que gen_cnf). Sert à rendre lisible la preuve.
// Usage : matrices_noyau n noyau.txt
// Sortie : clause | colonnes (indices 1…6 dans A) | lignes
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>

static const int A[6] = {0b00111, 0b01011, 0b01100, 0b01101, 0b10001, 0b10010};
static inline int bit(int a, int i) { return (A[a] >> (4 - i)) & 1; }
static int n, premier, col[32];
static uint32_t ligne[5], MASK;
static std::vector<int32_t> lit;
static std::map<std::vector<int>, bool> noyau;
static int restants;

static void feuille() {
    std::vector<int> c;
    for (int i = 0; i < 5; ++i) {
        int l = lit[ligne[i]];
        if (l == -1) return;
        if (l == 1) continue;
        c.push_back(l);
    }
    std::sort(c.begin(), c.end());
    c.erase(std::unique(c.begin(), c.end()), c.end());
    for (size_t i = 0; i < c.size(); ++i)
        for (size_t j = i + 1; j < c.size(); ++j)
            if (c[i] == -c[j]) return;
    auto it = noyau.find(c);
    if (it == noyau.end() || it->second) return;
    it->second = true;
    --restants;
    for (int l : c) std::printf("%d ", l);
    std::printf("0 | ");
    for (int j = 0; j < n; ++j) std::printf("%d", col[j] + 1);
    std::printf(" |");
    for (int i = 0; i < 5; ++i) {
        std::printf(" ");
        for (int j = 0; j < n; ++j) std::printf("%d", (ligne[i] >> j) & 1);
    }
    std::printf("\n");
}

static void dfs(int j) {
    if (!restants) return;
    if (j == n) { feuille(); return; }
    for (int a = (j == 0 ? 0 : premier); a < 6; ++a) {
        if (j == 0) premier = a;
        col[j] = a;
        uint32_t s[5];
        for (int i = 0; i < 5; ++i) { s[i] = ligne[i]; ligne[i] |= (uint32_t)bit(a, i) << j; }
        dfs(j + 1);
        for (int i = 0; i < 5; ++i) ligne[i] = s[i];
    }
}

int main(int argc, char** argv) {
    n = std::atoi(argv[1]);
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
        uint32_t rep = std::min(neck[x], neck[(~x) & MASK]);
        lit[x] = (neck[x] == rep) ? var[rep] : -var[rep];
    }
    FILE* f = std::fopen(argv[2], "r");
    std::vector<int> c;
    int v;
    while (std::fscanf(f, "%d", &v) == 1) {
        if (v == 0) { std::sort(c.begin(), c.end()); noyau[c] = false; c.clear(); }
        else c.push_back(v);
    }
    restants = (int)noyau.size();
    dfs(0);
    for (auto& [k, trouve] : noyau)
        if (!trouve) {
            std::printf("non engendrée :");
            for (int l : k) std::printf(" %d", l);
            std::printf("\n");
        }
    return 0;
}
