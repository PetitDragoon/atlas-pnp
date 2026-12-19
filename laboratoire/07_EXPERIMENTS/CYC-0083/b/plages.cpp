// CYC-0083, explorateur B : famille « à plages » pour une arité n donnée.
// Une matrice de la famille est une suite cyclique de K plages (K <= Kmax) :
// la colonne c_i de A répétée l_i >= 1 fois, l_1 + ... + l_K = n.
// Pour chaque matrice : clause f(r1) v ... v f(r5) sur les variables
// « paire d'orbites {O, non O} » (pliage et rotation imposés par construction),
// f(0...0) = faux (idempotence), clause omise si une ligne vaut 1...1.
// Option : longueurs autorisées restreintes à [1,B] u [m-D, m+D] u [n-B2, n]
// (m = (n-1)/2), pour la recherche de gabarits uniformes.
// Usage : plages n Kmax sortie.cnf sortie.mat [B D B2]
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

static const char* A[6] = {"00111", "01011", "01100", "01101", "10001", "10010"};
static int n, Kmax, B = -1, D = -1, B2 = -1, m;
static std::unordered_map<uint64_t, int> num;
static std::vector<uint64_t> reps;
static std::unordered_set<std::string> vues;
static FILE *fc, *fm;
static long long nclauses = 0, ngab = 0;
static std::string corps;

static int Q = 0;
static bool longueur_ok(int l) {
    if (Q > 0) {
        for (int q = 1; q <= Q; ++q)
            for (int p = 0; p <= q; ++p) {
                // |l - p n / q| <= D  <=>  |q l - p n| <= q D
                long e = (long)q * l - (long)p * n;
                if (e < 0) e = -e;
                if (e <= (long)q * D) return true;
            }
        return false;
    }
    if (B < 0) return true;
    return (l <= B) || (l >= m - D && l <= m + D) || (l >= n - B2);
}

// clé canonique : plus petite rotation des longueurs commençant par une plage de bit `debut`
static uint64_t cle(const std::vector<int>& bits, const std::vector<int>& lens, int debut) {
    int R = bits.size();
    uint64_t best = UINT64_MAX;
    for (int s = 0; s < R; ++s) {
        if (bits[s] != debut) continue;
        uint64_t k = 0;
        for (int j = 0; j < R; ++j) k = (k << 8) | (uint64_t)lens[(s + j) % R];
        // R <= 8 : 64 bits ; on ajoute R en tête implicitement (les longueurs >= 1)
        if (k < best) best = k;
    }
    return best;
}

// rend 0 si faux, INT32_MAX si vrai, sinon littéral
static int litteral(const int* c, const int* l, int K, int r) {
    std::vector<int> bits, lens;
    for (int i = 0; i < K; ++i) {
        int b = A[c[i]][r] - '0';
        if (!bits.empty() && bits.back() == b) lens.back() += l[i];
        else { bits.push_back(b); lens.push_back(l[i]); }
    }
    if (bits.size() > 1 && bits.front() == bits.back()) {
        lens.front() += lens.back();
        bits.pop_back(); lens.pop_back();
    }
    if (bits.size() == 1) return bits[0] ? INT32_MAX : 0;
    uint64_t k1 = cle(bits, lens, 1), k0 = cle(bits, lens, 0);
    uint64_t rep = std::min(k1, k0);
    auto it = num.find(rep);
    int v;
    if (it == num.end()) { reps.push_back(rep); v = reps.size(); num[rep] = v; }
    else v = it->second;
    return (k1 == rep) ? v : -v;
}

static void traiter(const int* c, const int* l, int K) {
    ++ngab;
    std::array<int, 5> lits; int nl = 0;
    for (int r = 0; r < 5; ++r) {
        int x = litteral(c, l, K, r);
        if (x == INT32_MAX) return;
        if (x == 0) continue;
        for (int j = 0; j < nl; ++j) if (lits[j] == -x) return;
        bool deja = false;
        for (int j = 0; j < nl; ++j) if (lits[j] == x) deja = true;
        if (!deja) lits[nl++] = x;
    }
    std::sort(lits.begin(), lits.begin() + nl);
    std::string s;
    for (int j = 0; j < nl; ++j) s += std::to_string(lits[j]) + " ";
    if (!vues.insert(s).second) return;
    corps += s + "0\n";
    ++nclauses;
    std::string mat;
    for (int i = 0; i < K; ++i) mat += std::string(l[i], char('1' + c[i]));
    fprintf(fm, "%s\n", mat.c_str());
}

static int cc[16], ll[16];

static bool minimal_rot(int K) {
    for (int s = 1; s < K; ++s) {
        for (int j = 0; j < K; ++j) {
            int a = cc[(s + j) % K] * 256 + ll[(s + j) % K], b = cc[j] * 256 + ll[j];
            if (a < b) return false;
            if (a > b) break;
        }
    }
    return true;
}

static void longueurs(int K, int i, int reste) {
    if (i == K - 1) {
        if (reste < 1 || !longueur_ok(reste)) return;
        ll[i] = reste;
        if (minimal_rot(K)) traiter(cc, ll, K);
        return;
    }
    for (int x = 1; x <= reste - (K - 1 - i); ++x) {
        if (!longueur_ok(x)) continue;
        ll[i] = x;
        longueurs(K, i + 1, reste - x);
    }
}

static void colonnes(int K, int i) {
    if (i == K) {
        if (K > 1 && cc[K - 1] == cc[0]) return;
        longueurs(K, 0, n);
        return;
    }
    for (int x = 0; x < 6; ++x) {
        if (i > 0 && cc[i - 1] == x) continue;
        cc[i] = x;
        colonnes(K, i + 1);
    }
}

int main(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "usage : plages n Kmax sortie.cnf sortie.mat [B D B2]\n"); return 1; }
    n = atoi(argv[1]); Kmax = atoi(argv[2]); m = (n - 1) / 2;
    if (argc >= 8) { B = atoi(argv[5]); D = atoi(argv[6]); B2 = atoi(argv[7]); }
    if (argc == 7) { Q = atoi(argv[5]); D = atoi(argv[6]); }
    if (n > 255 || Kmax > 9 || n % 2 == 0) { fprintf(stderr, "n impair <= 255, Kmax <= 9\n"); return 1; }
    fm = fopen(argv[4], "w");
    fprintf(fm, "idempotence\n");
    corps = "-1 0\n";  // variable 1 réservée : f(0...0) = 0 n'apparaît pas, on la fixe pour l'en-tête
    reps.push_back(0); num[0] = 1;  // clé 0 jamais produite par une vraie ligne (longueurs >= 1)
    for (int K = 1; K <= Kmax; ++K) colonnes(K, 0);
    fc = fopen(argv[3], "w");
    fprintf(fc, "p cnf %zu %lld\n%s", reps.size(), nclauses + 1, corps.c_str());
    fclose(fc); fclose(fm);
    {
        std::string nv = std::string(argv[3]) + ".var";
        FILE* fv = fopen(nv.c_str(), "w");
        for (size_t i = 1; i < reps.size(); ++i) {
            std::vector<int> d; uint64_t k = reps[i];
            while (k) { d.push_back(k & 255); k >>= 8; }
            std::reverse(d.begin(), d.end());
            fprintf(fv, "%zu", i + 1);
            for (int x : d) fprintf(fv, " %d", x);
            fprintf(fv, "\n");
        }
        fclose(fv);
    }
    fprintf(stderr, "n=%d Kmax=%d gabarits=%lld variables=%zu clauses=%lld\n", n, Kmax, ngab, reps.size(), nclauses + 1);
    return 0;
}
