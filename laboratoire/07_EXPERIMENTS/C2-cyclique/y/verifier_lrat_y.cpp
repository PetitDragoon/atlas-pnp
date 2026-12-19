// Programme Y : vérificateur LRAT (format texte) écrit pour ce test.
// Chaque clause ajoutée doit être justifiée par ses indications : sous la
// négation de la clause, chaque indication sauf la dernière doit devenir
// unitaire, la dernière doit être falsifiée (RUP strict, sans RAT).
// Le succès exige l'ajout de la clause vide.
//
// Usage : verifier_lrat_y formule.cnf preuve.lrat
// Sortie : « VERIFIE » et code 0, sinon un message et code 1.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <unordered_map>
#include <vector>

static void echec(const char* m, long long ligne) {
    std::printf("ECHEC : %s (ligne %lld)\n", m, ligne);
    std::exit(1);
}

struct Lecteur {
    FILE* f;
    int c;
    explicit Lecteur(FILE* ff) : f(ff) { c = std::fgetc(f); }
    void blancs() { while (c == ' ' || c == '\t' || c == '\r' || c == '\n') c = std::fgetc(f); }
    void ligne_suivante() { while (c != '\n' && c != EOF) c = std::fgetc(f); }
    bool entier(long long& v) {
        blancs();
        if (c == EOF) return false;
        bool neg = false;
        if (c == '-') { neg = true; c = std::fgetc(f); }
        if (c < '0' || c > '9') return false;
        v = 0;
        while (c >= '0' && c <= '9') { v = v * 10 + (c - '0'); c = std::fgetc(f); }
        if (neg) v = -v;
        return true;
    }
};

int main(int argc, char** argv) {
    if (argc != 3) { std::fprintf(stderr, "usage: verifier_lrat_y f.cnf p.lrat\n"); return 2; }
    FILE* fc = std::fopen(argv[1], "r");
    FILE* fp = std::fopen(argv[2], "r");
    if (!fc || !fp) echec("fichier manquant", 0);
    // lecture de la CNF
    Lecteur L(fc);
    L.blancs();
    while (L.c == 'c') { L.ligne_suivante(); L.blancs(); }
    char p[8], cnf[8];
    long long nv = 0, nc = 0;
    if (L.c != 'p') echec("en-tête absent", 0);
    {
        std::string s;
        while (L.c != '\n' && L.c != EOF) { s.push_back((char)L.c); L.c = std::fgetc(fc); }
        if (std::sscanf(s.c_str(), "%7s %7s %lld %lld", p, cnf, &nv, &nc) != 4 || std::strcmp(cnf, "cnf"))
            echec("en-tête invalide", 0);
    }
    std::unordered_map<long long, std::vector<int>> actives;
    actives.reserve((size_t)nc * 2 + 16);
    for (long long i = 1; i <= nc; ++i) {
        std::vector<int> cl;
        long long v;
        while (true) {
            if (!L.entier(v)) echec("CNF tronquée", i);
            if (v == 0) break;
            if (v > nv || v < -nv) echec("littéral hors domaine", i);
            cl.push_back((int)v);
        }
        actives[i] = std::move(cl);
    }
    // valeurs : 0 inconnu, 1 vrai, -1 faux (indexées par variable)
    std::vector<signed char> val(nv + 1, 0);
    std::vector<int> pile;
    Lecteur P(fp);
    long long ligne = 0, ajouts = 0, suppressions = 0;
    bool vide = false;
    long long dernier = nc;
    while (true) {
        P.blancs();
        if (P.c == EOF) break;
        if (P.c == 'c') { P.ligne_suivante(); continue; }
        ++ligne;
        long long id;
        if (!P.entier(id)) echec("identifiant illisible", ligne);
        P.blancs();
        if (P.c == 'd') {
            P.c = std::fgetc(fp);
            long long k;
            while (true) {
                if (!P.entier(k)) echec("suppression illisible", ligne);
                if (k == 0) break;
                if (!actives.erase(k)) echec("suppression d'une clause absente", ligne);
                ++suppressions;
            }
            continue;
        }
        if (id <= dernier || actives.count(id)) echec("identifiant non croissant", ligne);
        dernier = id;
        std::vector<int> cl;
        long long v;
        while (true) {
            if (!P.entier(v)) echec("clause illisible", ligne);
            if (v == 0) break;
            if (v > nv || v < -nv) echec("littéral hors domaine", ligne);
            cl.push_back((int)v);
        }
        // négation de la clause
        pile.clear();
        bool taut = false;
        for (int l : cl) {
            int x = std::abs(l);
            signed char s = l > 0 ? -1 : 1;  // on rend l faux
            if (val[x] == -s) taut = true;
            if (val[x] == 0) { val[x] = s; pile.push_back(x); }
        }
        if (taut) echec("clause tautologique", ligne);
        bool conflit = false;
        long long k;
        while (true) {
            if (!P.entier(k)) echec("indications illisibles", ligne);
            if (k == 0) break;
            if (conflit) echec("indication après le conflit", ligne);
            if (k < 0) echec("indication RAT non acceptée", ligne);
            auto it = actives.find(k);
            if (it == actives.end()) echec("indication vers une clause absente", ligne);
            int libre = 0, nlibres = 0;
            bool satisfaite = false;
            for (int l : it->second) {
                int x = std::abs(l);
                signed char s = l > 0 ? 1 : -1;
                if (val[x] == s) { satisfaite = true; break; }
                if (val[x] == 0) {
                    if (nlibres == 0 || libre != l) { if (nlibres == 0) libre = l; ++nlibres; }
                }
            }
            if (satisfaite) echec("indication déjà satisfaite", ligne);
            if (nlibres == 0) { conflit = true; continue; }
            if (nlibres > 1) echec("indication non unitaire", ligne);
            int x = std::abs(libre);
            val[x] = libre > 0 ? 1 : -1;
            pile.push_back(x);
        }
        for (int x : pile) val[x] = 0;
        if (!conflit) echec("pas de conflit à la fin des indications", ligne);
        ++ajouts;
        if (cl.empty()) vide = true;
        actives[id] = std::move(cl);
    }
    if (!vide) echec("clause vide jamais ajoutée", ligne);
    std::printf("VERIFIE : %lld clauses initiales, %lld ajouts, %lld suppressions\n", nc, ajouts,
                suppressions);
    return 0;
}
