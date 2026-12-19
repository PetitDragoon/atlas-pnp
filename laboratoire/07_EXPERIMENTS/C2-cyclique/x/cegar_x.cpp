// Programme X, test cyclique du cas nº 16 (question figée du 3 décembre 2026).
// Synthèse par CEGAR d'une symétrie pliée, idempotente et cyclique d'arité n impaire.
//
// Conventions. Un point x de {0,1}^n est un entier ; le bit i est la coordonnée i.
// A = {00111, 01011, 01100, 01101, 10001, 10010} : la lettre j d'un mot est la valeur de la ligne j.
//
// Codage (spécification reprise indépendamment par verifier_cnf.py) :
//   rep(x)   = plus petite rotation de x (rotation : bit i -> bit i+1 mod n) ;
//   pour n impair, rep(x) != rep(~x) (les poids diffèrent) ;
//   on parcourt x = 1 .. 2^n - 2 dans l'ordre croissant ; si rep(x) = x et x < rep(~x),
//   l'orbite de x reçoit la variable suivante v (numérotée à partir de 1) ;
//   lit(y) = +v(rep(y)) si rep(y) < rep(~y), sinon -v(rep(~y)) ;
//   f(0) = 0 (littéral faux, omis des clauses) et f(1...1) = 1 (clause tautologique, jamais émise).
// Ainsi la cyclicité, le pliage et l'idempotence sont dans le codage même.
//
// Boucle : un solveur CaDiCaL incrémental propose f ; on cherche une matrice 5 x n à colonnes dans A
// dont les cinq lignes sont des zéros de f (recherche locale, puis SAT exact sur le choix des colonnes) ;
// chaque matrice trouvée donne la clause « au moins une des cinq lignes vaut 1 ».
//
//   cegar_x N LIMITE_SECONDES DOSSIER_SORTIE [GRAINE [OPTIONS [CONTRE_EXEMPLES_PAR_TOUR (64) [ESSAIS_DE_FOUILLE (0) [LONGUEUR_CIBLE (2)]]]]]
// Options (5e argument, combinables) : « affine » restreint la recherche aux f invariantes aussi par i -> a*i
// (sonde d'existence : une absence n'y vaut que pour ces f) ; « court » raccourcit chaque contre-exemple (clause à moins de littéraux) ;
// avec « sym », chaque matrice trouvée est accompagnée de ses images par i -> a*i mod n (a premier avec n).
// Sorties : nN.cnf et nN.matrices (absence), ou nN_temoin.txt (existence), et nN.journal.

#include <cadical.hpp>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <set>
#include <string>
#include <vector>

using namespace std;
static const char* A_MOTS[6] = {"00111", "01011", "01100", "01101", "10001", "10010"};
static int Abit[6][5];

static int n;
static uint32_t N, plein;
static vector<int32_t> litv;   // 0 : faux (x = 0) ; INT32_MAX : vrai (x = plein) ; sinon ±v
static int nv = 0;

static double maintenant() {
    using namespace chrono;
    return duration<double>(steady_clock::now().time_since_epoch()).count();
}

static uint32_t rot(uint32_t x) { return ((x << 1) | (x >> (n - 1))) & plein; }

static bool affine = false;
static void coder() {
    vector<uint32_t> rep(N);
    for (uint32_t x = 0; x < N; ++x) {
        uint32_t m = x, y = x;
        for (int k = 1; k < n; ++k) { y = rot(y); if (y < m) m = y; }
        rep[x] = m;
    }
    if (affine) {
        // Sonde restreinte (mesure seulement) : orbites sous le groupe engendré par la rotation et les
        // permutations i -> a*i mod n (a premier avec n). Union-find sur les représentants cycliques.
        vector<int> gens; vector<char> dans(n, 0); dans[1] = 1;
        for (int a = 2; a < n; ++a) {
            int g = a, h = n; while (h) { int t = g % h; g = h; h = t; }
            if (g != 1 || dans[a]) continue;
            gens.push_back(a);
            bool change = true;
            while (change) {
                change = false;
                for (int u = 1; u < n; ++u) if (dans[u]) for (int v : gens) if (!dans[(u * v) % n]) { dans[(u * v) % n] = 1; change = true; }
            }
        }
        vector<uint32_t> pere(N);
        for (uint32_t x = 0; x < N; ++x) pere[x] = x;
        auto trouve = [&](uint32_t x) { while (pere[x] != x) { pere[x] = pere[pere[x]]; x = pere[x]; } return x; };
        for (uint32_t x = 0; x < N; ++x) {
            if (rep[x] != x) continue;
            for (int a : gens) {
                uint32_t y = 0;
                for (int i = 0; i < n; ++i) if ((x >> i) & 1) y |= 1u << ((a * i) % n);
                uint32_t rx = trouve(x), ry = trouve(rep[y]);
                if (rx != ry) { if (rx < ry) pere[ry] = rx; else pere[rx] = ry; }
            }
        }
        for (uint32_t x = 0; x < N; ++x) rep[x] = trouve(rep[x]);
    }
    vector<int32_t> var(N, 0);
    for (uint32_t x = 1; x + 1 < N; ++x)
        if (rep[x] == x && x < rep[plein ^ x]) var[x] = ++nv;
    litv.assign(N, 0);
    for (uint32_t y = 1; y + 1 < N; ++y) {
        uint32_t r = rep[y], rc = rep[plein ^ y];
        if (r == rc) { fprintf(stderr, "orbite autocomplémentaire\n"); exit(2); }
        litv[y] = (r < rc) ? var[r] : -var[rc];
    }
    litv[0] = 0; litv[plein] = INT32_MAX;
}

static void lignes(const vector<int>& cols, uint32_t r[5]) {
    for (int j = 0; j < 5; ++j) r[j] = 0;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < 5; ++j) if (Abit[cols[i]][j]) r[j] |= 1u << i;
}

// clause triée d'une matrice ; vide = tautologie (ne doit pas arriver pour un contre-exemple)
static vector<int> clause_de(const vector<int>& cols, bool& taut) {
    uint32_t r[5]; lignes(cols, r);
    set<int> c; taut = false;
    for (int j = 0; j < 5; ++j) {
        int32_t l = litv[r[j]];
        if (l == INT32_MAX) { taut = true; return {}; }
        if (l == 0) continue;
        if (c.count(-l)) { taut = true; return {}; }
        c.insert(l);
    }
    return vector<int>(c.begin(), c.end());
}

static vector<uint8_t> f;
static mt19937_64 rng;

// Recherche locale : minimiser le nombre de lignes envoyées sur 1.
static bool recherche_locale(vector<int>& cols, long pas_max) {
    uint32_t r[5];
    cols.assign(n, 0);
    for (int i = 0; i < n; ++i) cols[i] = rng() % 6;
    lignes(cols, r);
    auto score = [&](const uint32_t* rr) { return f[rr[0]] + f[rr[1]] + f[rr[2]] + f[rr[3]] + f[rr[4]]; };
    int s = score(r);
    for (long t = 0; t < pas_max; ++t) {
        if (s == 0) return true;
        if (rng() % 100 < 15) {           // pas aléatoire
            int i = rng() % n, k = rng() % 6;
            uint32_t b = 1u << i;
            for (int j = 0; j < 5; ++j) { if (Abit[cols[i]][j]) r[j] ^= b; if (Abit[k][j]) r[j] ^= b; }
            cols[i] = k; s = score(r); continue;
        }
        int meilleur = 99, nb = 0, bi = 0, bk = 0;
        for (int i = 0; i < n; ++i) {
            uint32_t b = 1u << i;
            for (int k = 0; k < 6; ++k) {
                if (k == cols[i]) continue;
                uint32_t q[5];
                for (int j = 0; j < 5; ++j) q[j] = r[j] ^ ((Abit[cols[i]][j] ^ Abit[k][j]) ? b : 0);
                int sc = score(q);
                if (sc < meilleur) { meilleur = sc; nb = 1; bi = i; bk = k; }
                else if (sc == meilleur && (rng() % ++nb) == 0) { bi = i; bk = k; }
            }
        }
        uint32_t b = 1u << bi;
        for (int j = 0; j < 5; ++j) r[j] ^= ((Abit[cols[bi]][j] ^ Abit[bk][j]) ? b : 0);
        cols[bi] = bk; s = meilleur;
    }
    return s == 0;
}

// Raccourcissement : parmi les matrices voisines dont les cinq lignes restent des zéros de f, descendre vers
// une matrice dont la clause a le moins de littéraux distincts (clause plus forte).
static int longueur(const uint32_t* r) {
    int32_t v[5]; int k = 0;
    for (int j = 0; j < 5; ++j) {
        int32_t l = litv[r[j]];
        if (l == 0) continue;
        bool vu = false;
        for (int t = 0; t < k; ++t) if (v[t] == l) vu = true;
        if (!vu) v[k++] = l;
    }
    return k;
}
static void raccourcir(vector<int>& cols, int plateaux) {
    uint32_t r[5]; lignes(cols, r);
    int L = longueur(r);
    for (int t = 0; t < 50 * n && L > 1; ++t) {
        int meilleur = 99, nb = 0, bi = -1, bk = 0;
        for (int i = 0; i < n; ++i) {
            uint32_t b = 1u << i;
            for (int k = 0; k < 6; ++k) {
                if (k == cols[i]) continue;
                uint32_t q[5];
                for (int j = 0; j < 5; ++j) q[j] = r[j] ^ ((Abit[cols[i]][j] ^ Abit[k][j]) ? b : 0);
                if (f[q[0]] | f[q[1]] | f[q[2]] | f[q[3]] | f[q[4]]) continue;
                int sc = longueur(q);
                if (sc < meilleur) { meilleur = sc; nb = 1; bi = i; bk = k; }
                else if (sc == meilleur && (rng() % ++nb) == 0) { bi = i; bk = k; }
            }
        }
        if (bi < 0 || meilleur > L) break;
        if (meilleur == L && plateaux-- <= 0) break;
        uint32_t b = 1u << bi;
        for (int j = 0; j < 5; ++j) r[j] ^= ((Abit[cols[bi]][j] ^ Abit[bk][j]) ? b : 0);
        cols[bi] = bk; L = meilleur;
    }
}

// Fouille de clauses courtes, indépendante de f : recherche locale sur les matrices minimisant le nombre de
// littéraux distincts de la clause ; les clauses tautologiques (ligne 1...1, ou deux lignes d'orbites
// complémentaires) sont pénalisées. Toute matrice à colonnes dans A donne une clause valide.
static int cout_fouille(const uint32_t* r) {
    int32_t v[5]; int k = 0;
    for (int j = 0; j < 5; ++j) {
        int32_t l = litv[r[j]];
        if (l == INT32_MAX) return 100;
        if (l == 0) continue;
        bool vu = false;
        for (int t = 0; t < k; ++t) { if (v[t] == l) vu = true; if (v[t] == -l) return 100; }
        if (!vu) v[k++] = l;
    }
    return k == 0 ? 100 : k;
}
static int fouiller(vector<int>& cols, long pas_max, int cible) {
    uint32_t r[5];
    cols.assign(n, 0);
    for (int i = 0; i < n; ++i) cols[i] = rng() % 6;
    lignes(cols, r);
    int s = cout_fouille(r);
    for (long t = 0; t < pas_max && s > cible; ++t) {
        if (rng() % 100 < 10) {
            int i = rng() % n, k = rng() % 6;
            uint32_t b = 1u << i;
            for (int j = 0; j < 5; ++j) r[j] ^= ((Abit[cols[i]][j] ^ Abit[k][j]) ? b : 0);
            cols[i] = k; s = cout_fouille(r); continue;
        }
        int meilleur = 1000, nb = 0, bi = 0, bk = 0;
        for (int i = 0; i < n; ++i) {
            uint32_t b = 1u << i;
            for (int k = 0; k < 6; ++k) {
                if (k == cols[i]) continue;
                uint32_t q[5];
                for (int j = 0; j < 5; ++j) q[j] = r[j] ^ ((Abit[cols[i]][j] ^ Abit[k][j]) ? b : 0);
                int sc = cout_fouille(q);
                if (sc < meilleur) { meilleur = sc; nb = 1; bi = i; bk = k; }
                else if (sc == meilleur && (rng() % ++nb) == 0) { bi = i; bk = k; }
            }
        }
        uint32_t b = 1u << bi;
        for (int j = 0; j < 5; ++j) r[j] ^= ((Abit[cols[bi]][j] ^ Abit[bk][j]) ? b : 0);
        cols[bi] = bk; s = meilleur;
    }
    return s;
}

// SAT exact : variables c(i,k) = « la colonne i est le mot k » ; pour chaque ligne j et chaque y avec
// f(y) = 1, la ligne j diffère de y. Renvoie 1 et remplit cols si une matrice existe, 0 sinon.
static int exact(vector<int>& cols, const vector<vector<int>>& interdits) {
    CaDiCaL::Solver S;
    auto var = [](int i, int k) { return 6 * i + k + 1; };
    for (int i = 0; i < n; ++i) {
        for (int k = 0; k < 6; ++k) S.add(var(i, k));
        S.add(0);
        for (int k = 0; k < 6; ++k) for (int l = k + 1; l < 6; ++l) { S.add(-var(i, k)); S.add(-var(i, l)); S.add(0); }
    }
    for (uint32_t y = 0; y < N; ++y) {
        if (!f[y]) continue;
        for (int j = 0; j < 5; ++j) {
            for (int i = 0; i < n; ++i) {
                int yi = (y >> i) & 1;
                for (int k = 0; k < 6; ++k) if (Abit[k][j] != yi) S.add(var(i, k));
            }
            S.add(0);
        }
    }
    for (auto& c : interdits) { for (int i = 0; i < n; ++i) S.add(-var(i, c[i])); S.add(0); }
    int res = S.solve();
    if (res == 20) return 0;
    if (res != 10) { fprintf(stderr, "solveur exact : %d\n", res); exit(3); }
    cols.assign(n, -1);
    for (int i = 0; i < n; ++i) for (int k = 0; k < 6; ++k) if (S.val(var(i, k)) > 0) cols[i] = k;
    return 1;
}

struct Chrono : CaDiCaL::Terminator {
    double fin;
    bool terminate() override { return maintenant() > fin; }
};

// images d'une matrice par les permutations i -> a*i mod n, a premier avec n (elles normalisent la rotation) ;
// chacune est une matrice explicite à colonnes dans A, donc sa clause est valide.
static vector<vector<int>> images(const vector<int>& cols, bool sym) {
    vector<vector<int>> res{cols};
    if (!sym) return res;
    for (int a = 2; a < n; ++a) {
        int g = a, h = n; while (h) { int t = g % h; g = h; h = t; }
        if (g != 1) continue;
        vector<int> c(n);
        for (int i = 0; i < n; ++i) c[(a * i) % n] = cols[i];
        res.push_back(c);
    }
    return res;
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage : cegar_x N LIMITE DOSSIER [GRAINE]\n"); return 1; }
    n = atoi(argv[1]); double limite = atof(argv[2]); string dos = argv[3];
    uint64_t graine = argc > 4 ? strtoull(argv[4], 0, 10) : 1;
    string opt = argc > 5 ? argv[5] : "";
    bool sym = opt.find("sym") != string::npos, court = opt.find("court") != string::npos;
    int par_tour = argc > 6 ? atoi(argv[6]) : 64;
    long fouille = argc > 7 ? atol(argv[7]) : 0;
    int cible = argc > 8 ? atoi(argv[8]) : 2;
    rng.seed(graine);
    affine = argc > 5 && string(argv[5]).find("affine") != string::npos;
    for (int k = 0; k < 6; ++k) for (int j = 0; j < 5; ++j) Abit[k][j] = A_MOTS[k][j] - '0';
    N = 1u << n; plein = N - 1;
    double t0 = maintenant();
    coder();
    string base = dos + "/n" + to_string(n);
    FILE* jr = fopen((base + ".journal").c_str(), "w");
    fprintf(jr, "arité %d, %d variables d'orbites, graine %llu, images multiplicatives %s, raccourcissement %s, sonde affine %s, CaDiCaL %s\n", n, nv,
            (unsigned long long)graine, sym ? "oui" : "non", court ? "oui" : "non", affine ? "OUI (mesure seulement)" : "non", CaDiCaL::Solver::version());
    CaDiCaL::Solver M;
    M.declare_more_variables(nv);
    Chrono chrono; chrono.fin = t0 + limite;
    M.connect_terminator(&chrono);
    vector<vector<int>> clauses, matrices;
    set<vector<int>> vues;
    // ajoute la clause de la matrice (et de ses images) ; renvoie vrai si la clause de la matrice elle-même est neuve
    auto ajouter = [&](const vector<int>& cols0) -> int {
        int neuf = -1;
        for (auto& cols : images(cols0, sym)) {
            bool taut; auto c = clause_de(cols, taut);
            if (taut || c.empty()) { fprintf(stderr, "clause anormale\n"); exit(4); }
            bool nouvelle = vues.insert(c).second;
            if (neuf < 0) neuf = nouvelle;
            if (!nouvelle) continue;
            for (int l : c) M.add(l);
            M.add(0);
            clauses.push_back(c); matrices.push_back(cols);
        }
        return neuf;
    };
    double t_principal = 0;
    if (fouille > 0) {
        // fouille préalable de clauses à au plus « cible » littéraux
        long trouvees = 0;
        for (long e = 0; e < fouille; ++e) {
            vector<int> cols;
            if (fouiller(cols, 20L * n, cible) <= cible && ajouter(cols) > 0) ++trouvees;
        }
        fprintf(jr, "fouille : %ld essais, %ld clauses courtes neuves (%zu avec les images), %.1f s\n", fouille, trouvees,
                clauses.size(), maintenant() - t0);
        fflush(jr);
    }
    f.assign(N, 0);
    long tours = 0, n_locaux = 0, n_exacts = 0;
    double t_exact = 0;
    string verdict;
    while (true) {
        ++tours;
        double ts = maintenant();
        int res = M.solve();
        ts = maintenant() - ts; t_principal += ts;
        if (ts > 5) { fprintf(jr, "tour %ld : résolution principale %.1f s (%zu clauses)\n", tours, ts, clauses.size()); fflush(jr); }
        if (res == 20) { verdict = "aucune"; break; }
        if (res == 0) { verdict = "limite"; break; }
        if (res != 10) { verdict = "erreur"; break; }
        for (uint32_t x = 0; x < N; ++x) {
            int32_t l = litv[x];
            f[x] = (l == 0) ? 0 : (l == INT32_MAX) ? 1 : (M.val(abs(l)) > 0) == (l > 0);
        }
        // plusieurs contre-exemples par tour
        int ajoutes = 0;
        long budget = 40L * n;
        for (int essai = 0; essai < 6 * par_tour + 16 && ajoutes < par_tour; ++essai) {
            vector<int> cols;
            if (!recherche_locale(cols, budget)) continue;
            if (court) raccourcir(cols, 2 * n);
            if (ajouter(cols)) { ++ajoutes; ++n_locaux; }
        }
        if (ajoutes == 0 && n > 19) {
            // pas de SAT exact au-delà de 19 (instance de 5 * 2^(n-1) clauses) : recherche locale prolongée
            for (int essai = 0; essai < 4000 && ajoutes == 0; ++essai) {
                vector<int> cols;
                if (!recherche_locale(cols, 400L * n)) continue;
                if (ajouter(cols)) { ++ajoutes; ++n_locaux; }
            }
            if (ajoutes == 0) { verdict = "candidat non réfuté (pas de contrôle exact)"; break; }
        }
        if (ajoutes == 0) {
            double te = maintenant();
            vector<int> cols;
            int r = exact(cols, {});
            t_exact += maintenant() - te; ++n_exacts;
            if (r == 0) { verdict = "témoin"; break; }
            if (!ajouter(cols)) { fprintf(stderr, "clause exacte déjà connue\n"); return 5; }
        }
        if (tours % 200 == 0 || n >= 13) {
            fprintf(jr, "tour %ld : %zu clauses, %d neuves par recherche locale, %.1f s (principal %.1f s, exact %.1f s)\n",
                    tours, clauses.size(), ajoutes, maintenant() - t0, t_principal, t_exact);
            fflush(jr);
        }
        if (maintenant() - t0 > limite) { verdict = "limite"; break; }
    }
    double dt = maintenant() - t0;
    fprintf(jr, "verdict %s ; %ld tours ; %zu clauses ; %ld par recherche locale ; %ld appels exacts (%.1f s) ; "
            "résolutions principales %.1f s ; %.1f s\n",
            verdict.c_str(), tours, clauses.size(), n_locaux, n_exacts, t_exact, t_principal, dt);
    fclose(jr);
    printf("arité %d : %s ; %d variables ; %zu clauses ; %ld tours ; %.1f s\n", n, verdict.c_str(), nv, clauses.size(), tours, dt);
    if (verdict == "aucune" || verdict == "limite") {
        string suf = verdict == "aucune" ? "" : "_partiel";
        FILE* c = fopen((base + suf + ".cnf").c_str(), "w");
        fprintf(c, "p cnf %d %zu\n", nv, clauses.size());
        for (auto& cl : clauses) { for (int l : cl) fprintf(c, "%d ", l); fprintf(c, "0\n"); }
        fclose(c);
        FILE* m = fopen((base + suf + ".matrices").c_str(), "w");
        for (auto& cols : matrices) { for (int k : cols) fputc('0' + k, m); fputc('\n', m); }
        fclose(m);
    }
    if (verdict == "témoin") {
        FILE* t = fopen((base + "_temoin.txt").c_str(), "w");
        for (uint32_t x = 0; x < N; ++x) fputc('0' + f[x], t);
        fputc('\n', t);
        fclose(t);
    }
    return 0;
}
