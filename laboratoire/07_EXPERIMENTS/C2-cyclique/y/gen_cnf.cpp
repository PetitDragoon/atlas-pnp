// Programme Y, test cyclique du cas nº 16 : codage SAT direct et monolithique.
//
// Variables : une par paire d'orbites {O, ¬O} de {0,1}^n sous la rotation
// (n impair : O ≠ ¬O). Le représentant de la paire est le plus petit mot
// (lu comme entier, bit j = coordonnée j) des deux orbites ; f(x) vaut la
// variable si l'orbite de x contient ce représentant, sa négation sinon.
// Le pliage et la cyclicité sont donc imposés par construction.
// Idempotence : clause unitaire ¬v(0…0) (f(1…1) = 1 suit du pliage).
//
// Symétrie : pour chaque matrice c ∈ A^n, clause f(r1) ∨ … ∨ f(r5).
// Une rotation de c donne la même clause : on n'énumère que les c dont la
// première colonne est le plus petit symbole présent (toute orbite de
// rotation en contient un). Les clauses sont dédoublonnées, les tautologies
// et les littéraux faux (f(0…0)) retirés.
//
// Usage : gen_cnf n sortie.cnf sortie.map
//   sortie.map : pour chaque mot x (0 ≤ x < 2^n) le littéral de f(x).
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

static const int A[6] = {0b00111, 0b01011, 0b01100, 0b01101, 0b10001, 0b10010};
// bit de la ligne i (i = 0 … 4, lu de gauche à droite) de la colonne a
static inline int bit(int a, int i) { return (A[a] >> (4 - i)) & 1; }

static int n;
static uint32_t MASK;
static std::vector<int32_t> lit;  // littéral de f(x)

// table de hachage ouverte de clés 64 bits (0 = vide)
static std::vector<uint64_t> table;
static uint64_t occupes = 0, feuilles = 0, satisfaites = 0;

static void inserer(uint64_t k) {
    uint64_t h = k * 0x9E3779B97F4A7C15ULL;
    size_t m = table.size() - 1;
    size_t p = (h >> 17) & m;
    while (true) {
        if (table[p] == 0) {
            table[p] = k;
            ++occupes;
            if (occupes * 2 > table.size()) {
                std::vector<uint64_t> ancien;
                ancien.swap(table);
                table.assign(ancien.size() * 2, 0);
                occupes = 0;
                for (uint64_t x : ancien) if (x) inserer(x);
            }
            return;
        }
        if (table[p] == k) return;
        p = (p + 1) & m;
    }
}

static bool contient(uint64_t k) {
    uint64_t h = k * 0x9E3779B97F4A7C15ULL;
    size_t m = table.size() - 1;
    size_t p = (h >> 17) & m;
    while (table[p]) {
        if (table[p] == k) return true;
        p = (p + 1) & m;
    }
    return false;
}

static int BITS;
static uint32_t ligne[5];
static int premier;

static void feuille() {
    ++feuilles;
    int32_t c[5];
    int k = 0;
    for (int i = 0; i < 5; ++i) {
        int32_t l = lit[ligne[i]];
        // lit[0…0] = +1 (variable 1, fixée à faux) et lit[1…1] = -1
        if (l == -1) { ++satisfaites; return; }  // f(1…1) = 1 : clause vraie
        if (l == 1) continue;                    // f(0…0) = 0 : littéral faux
        c[k++] = l;
    }
    std::sort(c, c + k);
    int m = 0;
    for (int i = 0; i < k; ++i) {
        if (m && c[m - 1] == c[i]) continue;
        c[m++] = c[i];
    }
    for (int i = 0; i < m; ++i)
        for (int j = i + 1; j < m; ++j)
            if (c[i] == -c[j]) { ++satisfaites; return; }
    if (m == 0) {  // clause vide : formule insatisfiable d'emblée
        std::fprintf(stderr, "clause vide engendrée\n");
    }
    uint64_t key = 0;
    for (int i = 0; i < m; ++i) {
        uint64_t code = 2 * (uint64_t)std::abs(c[i]) + (c[i] < 0);
        key = (key << BITS) | code;
    }
    key |= (uint64_t)m << 61;  // longueur, pour éviter toute ambiguïté
    inserer(key);
}

static void dfs(int j) {
    if (j == n) { feuille(); return; }
    for (int a = (j == 0 ? 0 : premier); a < 6; ++a) {
        if (j == 0) premier = a;
        uint32_t s[5];
        for (int i = 0; i < 5; ++i) { s[i] = ligne[i]; ligne[i] |= (uint32_t)bit(a, i) << j; }
        dfs(j + 1);
        for (int i = 0; i < 5; ++i) ligne[i] = s[i];
    }
}

int main(int argc, char** argv) {
    if (argc != 4) { std::fprintf(stderr, "usage: gen_cnf n sortie.cnf sortie.map\n"); return 2; }
    n = std::atoi(argv[1]);
    if (n < 1 || n > 25 || n % 2 == 0) { std::fprintf(stderr, "n impair entre 1 et 25\n"); return 2; }
    MASK = (n == 32) ? 0xFFFFFFFFu : ((1u << n) - 1);
    uint32_t N = 1u << n;
    std::vector<uint32_t> neck(N);
    for (uint32_t x = 0; x < N; ++x) {
        uint32_t best = x, y = x;
        for (int r = 1; r < n; ++r) {
            y = ((y >> 1) | ((y & 1) << (n - 1))) & MASK;
            if (y < best) best = y;
        }
        neck[x] = best;
    }
    // numérotation des paires
    std::vector<int32_t> var(N, 0);
    int V = 0;
    lit.assign(N, 0);
    for (uint32_t x = 0; x < N; ++x) {
        uint32_t nx = neck[x], nc = neck[(~x) & MASK];
        uint32_t rep = std::min(nx, nc);
        if (rep == x) var[x] = ++V;  // x est le représentant (plus petit mot des deux orbites)
    }
    for (uint32_t x = 0; x < N; ++x) {
        uint32_t nx = neck[x], nc = neck[(~x) & MASK];
        if (nx == nc) { std::fprintf(stderr, "orbite autocomplémentaire\n"); return 1; }
        uint32_t rep = std::min(nx, nc);
        lit[x] = (nx == rep) ? var[rep] : -var[rep];
    }
    if (lit[0] != 1 || lit[MASK] != -1) { std::fprintf(stderr, "numérotation inattendue\n"); return 1; }
    BITS = 1;
    while ((1ull << BITS) <= (uint64_t)(2 * V + 1)) ++BITS;
    if (BITS * 5 > 61) { std::fprintf(stderr, "clés trop longues\n"); return 1; }
    table.assign(1 << 20, 0);
    dfs(0);
    // écriture
    std::vector<uint64_t> cles;
    cles.reserve(occupes);
    for (uint64_t x : table) if (x) cles.push_back(x);
    // Subsomption : on retire toute clause qui contient strictement une autre
    // clause engendrée (même ensemble de modèles, formule équivalente).
    uint64_t codemask = (1ull << BITS) - 1;
    size_t avant = cles.size();
    {
        std::vector<uint64_t> gardees;
        gardees.reserve(cles.size());
        for (uint64_t k : cles) {
            int m = (int)(k >> 61);
            uint64_t body = k & ((1ull << 61) - 1);
            uint64_t code[5];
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
            if (!sub) gardees.push_back(k);
        }
        cles.swap(gardees);
    }
    std::fprintf(stderr, "clauses distinctes=%zu, après subsomption=%zu\n", avant, cles.size());
    std::sort(cles.begin(), cles.end());
    FILE* f = std::fopen(argv[2], "w");
    std::fprintf(f, "p cnf %d %zu\n", V, cles.size() + 1);
    std::fprintf(f, "-1 0\n");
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
    }
    std::fclose(f);
    FILE* g = std::fopen(argv[3], "w");
    for (uint32_t x = 0; x < N; ++x) std::fprintf(g, "%d\n", lit[x]);
    std::fclose(g);
    std::printf("n=%d variables=%d clauses=%zu matrices_enumerees=%llu clauses_vraies=%llu\n", n, V,
                cles.size() + 1, (unsigned long long)feuilles, (unsigned long long)satisfaites);
    return 0;
}
