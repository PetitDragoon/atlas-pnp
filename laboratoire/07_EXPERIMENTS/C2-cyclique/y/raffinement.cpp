// Programme Y : raffinement par contre-exemples pour les grandes arités.
//
// La formule complète de gen_cnf.cpp a de l'ordre de 6^n / n clauses, ce qui
// devient hors de portée vers n = 13. On résout donc une SOUS-FORMULE : un
// ensemble de clauses de la formule complète, chacune accompagnée d'une
// matrice c ∈ A^n qui l'engendre. Même variables, même codage (pliage et
// cyclicité par construction, clause unitaire pour f(0…0) = 0).
//
// Boucle : le solveur propose f ; une recherche locale cherche des matrices
// dont les cinq lignes sont des zéros de f ; leurs clauses sont ajoutées.
// - Si la sous-formule devient insatisfiable, la formule complète l'est aussi
//   (elle contient toutes ces clauses) : aucune symétrie n'existe. Le
//   certificat est la sous-formule, ses matrices et une preuve LRAT.
// - Si la recherche locale échoue, f est un CANDIDAT, écrit sur disque, qu'il
//   faut vérifier exactement par ailleurs.
//
// Usage : raffinement n prefixe [graine] [secondes]
// Écrit prefixe.cnf, prefixe.mat (une matrice par clause, la ligne k pour la
// clause k ; ligne 1 = idempotence) et, le cas échéant, prefixe.candidat.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <string>
#include <unordered_set>
#include <vector>

#include "cadical.hpp"

static const int A[6] = {0b00111, 0b01011, 0b01100, 0b01101, 0b10001, 0b10010};
static int n;
static uint32_t MASK;
static std::vector<int32_t> lit;
static std::vector<uint8_t> fv;  // valeur de f sous le modèle courant
static uint32_t colbits[6][5];   // colbits[a][i] = bit de la ligne i de la colonne a
static int BITS;

struct Mat {
    std::vector<uint8_t> c;
    uint32_t r[5];
    void calc() {
        for (int i = 0; i < 5; ++i) r[i] = 0;
        for (int j = 0; j < n; ++j)
            for (int i = 0; i < 5; ++i) r[i] |= colbits[c[j]][i] << j;
    }
};

// clause canonique d'une matrice ; renvoie false si elle est vraie d'office
static bool clause_de(const uint32_t* r, std::vector<int>& cl, uint64_t& key) {
    int32_t c[5];
    int k = 0;
    for (int i = 0; i < 5; ++i) {
        int32_t l = lit[r[i]];
        if (l == -1) return false;
        if (l == 1) continue;
        c[k++] = l;
    }
    std::sort(c, c + k);
    int m = 0;
    for (int i = 0; i < k; ++i)
        if (!m || c[m - 1] != c[i]) c[m++] = c[i];
    for (int i = 0; i < m; ++i)
        for (int j = i + 1; j < m; ++j)
            if (c[i] == -c[j]) return false;
    cl.assign(c, c + m);
    key = 0;
    for (int i = 0; i < m; ++i) key = (key << BITS) | (2 * (uint64_t)std::abs(c[i]) + (c[i] < 0));
    key |= (uint64_t)m << 61;
    return true;
}

int main(int argc, char** argv) {
    if (argc < 3) { std::fprintf(stderr, "usage: raffinement n prefixe [graine] [secondes]\n"); return 2; }
    n = std::atoi(argv[1]);
    std::string pre = argv[2];
    unsigned graine = argc > 3 ? (unsigned)std::atoi(argv[3]) : 1;
    double limite = argc > 4 ? std::atof(argv[4]) : 1200;
    auto t0 = std::chrono::steady_clock::now();
    auto ecoule = [&] {
        return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    };
    MASK = (1u << n) - 1;
    uint32_t N = 1u << n;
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
        int V = 0;
        for (uint32_t x = 0; x < N; ++x)
            if (std::min(neck[x], neck[(~x) & MASK]) == x) var[x] = ++V;
        lit.assign(N, 0);
        for (uint32_t x = 0; x < N; ++x) {
            uint32_t rep = std::min(neck[x], neck[(~x) & MASK]);
            lit[x] = (neck[x] == rep) ? var[rep] : -var[rep];
        }
        BITS = 1;
        while ((1ull << BITS) <= (uint64_t)(2 * V + 1)) ++BITS;
        std::printf("n=%d variables=%d\n", n, V);
    }
    int V = 0;
    for (uint32_t x = 0; x < N; ++x) V = std::max(V, std::abs(lit[x]));
    for (int a = 0; a < 6; ++a)
        for (int i = 0; i < 5; ++i) colbits[a][i] = (A[a] >> (4 - i)) & 1;
    fv.assign(N, 0);

    CaDiCaL::Solver s;
    s.clause(-1);
    std::vector<std::vector<int>> clauses = {{-1}};
    std::vector<std::string> matrices = {"idempotence"};
    std::unordered_set<uint64_t> vues;
    std::mt19937_64 rng(graine);
    long tours = 0;
    int res = 0;
    long long pas_total = 0;
    while (true) {
        res = s.solve();
        ++tours;
        if (res == 20) break;
        // f sous le modèle
        std::vector<int8_t> m(V + 1);
        for (int v = 1; v <= V; ++v) m[v] = s.val(v) > 0 ? 1 : 0;
        for (uint32_t x = 0; x < N; ++x) {
            int l = lit[x];
            fv[x] = l > 0 ? m[l] : 1 - m[-l];
        }
        // recherche locale : minimiser le nombre de lignes où f vaut 1
        int ajoutees = 0;
        const int VOULUES = 40;
        long long budget = 400000LL * n;  // pas de recherche par tour
        long long pas = 0;
        Mat M;
        M.c.resize(n);
        while (ajoutees < VOULUES && pas < budget) {
            for (int j = 0; j < n; ++j) M.c[j] = rng() % 6;
            M.calc();
            int cout = 0;
            for (int i = 0; i < 5; ++i) cout += fv[M.r[i]];
            for (int k = 0; k < 50 * n && pas < budget; ++k, ++pas) {
                if (cout == 0) {
                    std::vector<int> cl;
                    uint64_t key;
                    if (clause_de(M.r, cl, key) && vues.insert(key).second) {
                        s.clause(cl);
                        clauses.push_back(cl);
                        std::string t;
                        for (int j = 0; j < n; ++j) t.push_back((char)('1' + M.c[j]));
                        matrices.push_back(t);
                        ++ajoutees;
                    }
                    break;
                }
                // mouvement : meilleur changement d'une colonne, avec bruit
                int bj = -1, ba = -1, bc = 99, nb = 0;
                bool bruit = (rng() % 100) < 15;
                if (bruit) {
                    bj = rng() % n;
                    ba = rng() % 6;
                } else {
                    for (int j = 0; j < n; ++j)
                        for (int a = 0; a < 6; ++a) {
                            if (a == M.c[j]) continue;
                            int cc = 0;
                            for (int i = 0; i < 5; ++i) {
                                uint32_t r = (M.r[i] & ~(1u << j)) | (colbits[a][i] << j);
                                cc += fv[r];
                            }
                            if (cc < bc) { bc = cc; bj = j; ba = a; nb = 1; }
                            else if (cc == bc && (rng() % (++nb)) == 0) { bj = j; ba = a; }
                        }
                }
                M.c[bj] = (uint8_t)ba;
                for (int i = 0; i < 5; ++i) M.r[i] = (M.r[i] & ~(1u << bj)) | (colbits[ba][i] << bj);
                cout = 0;
                for (int i = 0; i < 5; ++i) cout += fv[M.r[i]];
            }
        }
        pas_total += pas;
        if (tours % 50 == 0)
            std::printf("tour %ld : %zu clauses, %.1f s\n", tours, clauses.size(), ecoule());
        std::fflush(stdout);
        if (ajoutees == 0) { res = 10; break; }
        if (ecoule() > limite) { res = 0; break; }
    }
    // écriture
    FILE* f = std::fopen((pre + ".cnf").c_str(), "w");
    std::fprintf(f, "p cnf %d %zu\n", V, clauses.size());
    for (auto& cl : clauses) {
        for (int l : cl) std::fprintf(f, "%d ", l);
        std::fprintf(f, "0\n");
    }
    std::fclose(f);
    FILE* g = std::fopen((pre + ".mat").c_str(), "w");
    for (auto& t : matrices) std::fprintf(g, "%s\n", t.c_str());
    std::fclose(g);
    if (res == 10) {
        FILE* h = std::fopen((pre + ".candidat").c_str(), "w");
        for (uint32_t x = 0; x < N; ++x) std::fputc('0' + fv[x], h);  // indice x : bit j = coordonnée j+1
        std::fputc('\n', h);
        std::fclose(h);
    }
    std::printf("fin : %s apres %ld tours, %zu clauses, %lld pas de recherche, %.1f s\n",
                res == 20 ? "INSATISFIABLE" : res == 10 ? "CANDIDAT" : "INTERROMPU", tours, clauses.size(),
                pas_total, ecoule());
    return res;
}
