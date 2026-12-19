// Programme Y : toutes les clauses courtes (au plus L littéraux) de la formule
// complète, sans parcourir les 6^n matrices.
//
// Variables et codage identiques à gen_cnf.cpp. Une matrice c ∈ A^n donne une
// clause d'au plus L littéraux seulement si au moins 5 − L de ses lignes sont
// « réduites » : nulles (f(0…0) = 0, littéral faux) ou dans l'orbite d'une
// autre ligne (même littéral). Cette condition est nécessaire ; le parcours
// des colonnes coupe donc toute branche où moins de 5 − L lignes distinctes
// peuvent encore être réduites. Les réductions suivies :
//   Z_k     : la ligne k est nulle ;
//   R_ik^s  : la ligne k est la rotation de s crans de la ligne i (i < k),
//             r_k[j] = r_i[j − s mod n], s = 0 … n−1.
// Aux feuilles, la clause est calculée exactement et gardée si elle a au plus
// L littéraux (le filtre final ne dépend pas de l'élagage). Les rotations de
// la matrice donnent la même clause : on impose que la première colonne soit
// le plus petit symbole présent, comme dans gen_cnf.
//
// Usage : gen_courtes n L sortie.cnf sortie.mat
//   sortie.mat : ligne k = une matrice (colonnes numérotées 1…6) qui engendre
//   la clause k de sortie.cnf ; ligne 1 = idempotence.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>

static const int A[6] = {0b00111, 0b01011, 0b01100, 0b01101, 0b10001, 0b10010};
static int n, L, besoin, premier;
static bool triangles = false;  // sous-famille : trois lignes d'une même orbite, ou c ∈ {a1,a2,a3}^n
static bool tri_ok[5][5][5], partition3 = false;  // triplets retenus ; famille {a1,a2,a3}^n
static uint32_t MASK;
static std::vector<int32_t> lit;
static uint32_t cb[6][5];
static int BITS;
static uint64_t feuilles = 0, noeuds = 0;

// table ouverte : clé -> matrice codée en base 6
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

static int col[32];
static uint32_t row[5], rev[5];
// vivant[i][k] : masque des décalages s encore possibles pour R_ik^s
static uint32_t vivant[33][5][5];
static bool zero_ok[33][5];

static void feuille() {
    ++feuilles;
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
    if (m > L) return;
    for (int i = 0; i < m; ++i)
        for (int j = i + 1; j < m; ++j)
            if (c[i] == -c[j]) return;
    uint64_t key = 0;
    for (int i = 0; i < m; ++i) key = (key << BITS) | (2 * (uint64_t)std::abs(c[i]) + (c[i] < 0));
    key |= (uint64_t)m << 61;
    uint64_t code = 0;
    for (int j = n - 1; j >= 0; --j) code = code * 6 + (uint64_t)col[j];
    inserer(key, code + 1);
}

static void dfs(int j) {
    ++noeuds;
    if (j == n) { feuille(); return; }
    uint32_t pref = (j == 0) ? 0 : ((1u << j) - 1);  // positions 0 … j−1
    uint32_t bas = (j + 1 >= 32) ? 0xFFFFFFFFu : ((1u << (j + 1)) - 1);  // s = 0 … j
    uint32_t haut = (j == 0) ? 0 : (MASK & ~((1u << (n - j)) - 1));    // s = n−j … n−1
    for (int a = (j == 0 ? 0 : premier); a < 6; ++a) {
        if (j == 0) premier = a;
        col[j] = a;
        uint32_t sr[5], sv[5];
        for (int i = 0; i < 5; ++i) {
            sr[i] = row[i];
            sv[i] = rev[i];
            row[i] |= cb[a][i] << j;
            rev[i] = ((rev[i] << 1) | cb[a][i]) & MASK;  // bit s = r_i[j − s]
        }
        int reductibles = 0;
        for (int k = 0; k < 5; ++k) {
            bool z = zero_ok[j][k] && !cb[a][k];
            zero_ok[j + 1][k] = z;
            bool ok = z;
            for (int i = 0; i < k; ++i) {
                uint32_t bk = cb[a][k] ? 0xFFFFFFFFu : 0, bi = cb[a][i] ? 0xFFFFFFFFu : 0;
                // s ≤ j : r_k[j] doit égaler r_i[j − s]
                uint32_t casse = (rev[i] ^ bk) & bas;
                // s ≥ n − j (s ≠ 0) : r_k[j + s − n] doit égaler r_i[j]
                casse |= (((row[k] & pref) << (n - j)) ^ bi) & haut;
                uint32_t v = vivant[j][i][k] & ~casse;
                vivant[j + 1][i][k] = v;
                if (v) ok = true;
            }
            reductibles += ok;
        }
        if (triangles) {
            bool t = partition3 && zero_ok[j + 1][0] && (vivant[j + 1][3][4] & 1u);  // c ∈ {a1,a2,a3}^n
            for (int i = 0; i < 5 && !t; ++i)
                for (int k = i + 1; k < 5 && !t; ++k)
                    for (int l = k + 1; l < 5 && !t; ++l)
                        t = tri_ok[i][k][l] && vivant[j + 1][i][k] && vivant[j + 1][i][l] && vivant[j + 1][k][l];
            if (t) dfs(j + 1);
        } else if (reductibles >= besoin) dfs(j + 1);
        for (int i = 0; i < 5; ++i) { row[i] = sr[i]; rev[i] = sv[i]; }
    }
}

int main(int argc, char** argv) {
    if (argc != 5 && argc != 6) {
        std::fprintf(stderr, "usage: gen_courtes n L sortie.cnf sortie.mat [triangles]\n");
        return 2;
    }
    triangles = argc == 6;
    if (triangles) {
        // argv[5] : « triangles » (tous les triplets et {a1,a2,a3}^n), ou une liste
        // comme « 235,345,P » (triplets de lignes numérotées 1…5 ; P = {a1,a2,a3}^n)
        std::string spec = argv[5];
        if (spec == "triangles") spec = "123,124,125,134,135,145,234,235,245,345,P";
        for (size_t p = 0; p < spec.size(); ++p) {
            if (spec[p] == 'P') partition3 = true;
            else if (spec[p] >= '1' && spec[p] <= '5' && p + 2 < spec.size() + 0) {
                tri_ok[spec[p] - '1'][spec[p + 1] - '1'][spec[p + 2] - '1'] = true;
                p += 2;
            }
        }
    }
    auto t0 = std::chrono::steady_clock::now();
    n = std::atoi(argv[1]);
    L = std::atoi(argv[2]);
    besoin = 5 - L;
    if (n < 3 || n > 23 || n % 2 == 0) { std::fprintf(stderr, "n impair entre 3 et 23\n"); return 2; }
    MASK = (1u << n) - 1;
    uint32_t N = 1u << n;
    int V = 0;
    {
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
    if (BITS * L > 61) { std::fprintf(stderr, "clés trop longues\n"); return 1; }  // au plus L littéraux par clé
    for (int a = 0; a < 6; ++a)
        for (int i = 0; i < 5; ++i) cb[a][i] = (A[a] >> (4 - i)) & 1;
    for (int i = 0; i < 5; ++i)
        for (int k = 0; k < 5; ++k) vivant[0][i][k] = MASK;
    for (int k = 0; k < 5; ++k) zero_ok[0][k] = true;
    tk.assign(1 << 16, 0);
    tv.assign(1 << 16, 0);
    dfs(0);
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
    FILE* f = std::fopen(argv[3], "w");
    FILE* g = std::fopen(argv[4], "w");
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
    std::printf("n=%d L=%d variables=%d clauses=%zu (avant subsomption %llu) feuilles=%llu noeuds=%llu temps=%.1fs\n",
                n, L, V, garde.size() + 1, (unsigned long long)occ, (unsigned long long)feuilles,
                (unsigned long long)noeuds, t);
    return 0;
}
