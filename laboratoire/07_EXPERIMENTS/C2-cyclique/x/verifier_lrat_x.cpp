// Programme X (C2-cyclique) : copie du contrôleur RUP/LRAT du cycle 71 (CYC-0071/verifier_rup.cpp),
// généralisée à un nombre quelconque de variables (lu dans l'en-tête) ; la logique de contrôle est inchangée.
// Rejoue les indications de propagation unitaire (RUP) d'une trace LRAT textuelle.
#include <array>
#include <charconv>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

static void exiger(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

class Ligne {
    const char* p;
    const char* fin;

public:
    explicit Ligne(const std::string& s) : p(s.data()), fin(p + s.size()) {}

    void blancs() {
        while (p != fin && (*p == ' ' || *p == '\t' || *p == '\r')) ++p;
    }

    bool terminee() { blancs(); return p == fin; }

    bool lire_d() {
        blancs();
        if (p == fin || *p != 'd') return false;
        ++p;
        return true;
    }

    int entier() {
        blancs();
        int n;
        auto r = std::from_chars(p, fin, n);
        exiger(r.ec == std::errc(), "entier illisible");
        p = r.ptr;
        return n;
    }
};

struct Clause {
    std::vector<int> litteraux;
    bool active = false;
};

static int NV = 0;
static int variable(int lit) {
    exiger(lit >= -NV && lit <= NV && lit != 0, "littéral hors domaine");
    return std::abs(lit);
}

static std::vector<int> lire_clause(Ligne& ligne) {
    std::vector<int> resultat;
    for (int lit = ligne.entier(); lit; lit = ligne.entier()) {
        variable(lit);
        resultat.push_back(lit);
    }
    return resultat;
}

static void verifier(const char* formule, const char* preuve) {
    std::ifstream cnf(formule), trace(preuve);
    exiger(cnf.is_open() && trace.is_open(), "fichier manquant");
    std::string s;
    std::getline(cnf, s);
    std::istringstream entete(s);
    std::string p, format;
    int variables, n;
    exiger(bool(entete >> p >> format >> variables >> n) && p == "p" && format == "cnf" &&
           variables > 0 && n > 0, "en-tête CNF invalide");
    NV = variables;
    std::vector<int> valeurs(NV + 1, 0);
    std::vector<Clause> clauses(1);
    for (int i = 0; i < n; ++i) {
        exiger(bool(std::getline(cnf, s)), "CNF tronquée");
        Ligne ligne(s);
        clauses.push_back({lire_clause(ligne), true});
        exiger(ligne.terminee(), "clause CNF mal terminée");
    }
    exiger(!std::getline(cnf, s), "clauses CNF supplémentaires");
    int ajouts = 0;
    while (std::getline(trace, s)) {
        if (s.empty() || s[0] == 'c') continue;
        Ligne ligne(s);
        int id = ligne.entier();
        if (ligne.lire_d()) {
            for (int k = ligne.entier(); k; k = ligne.entier()) {
                exiger(k > 0 && size_t(k) < clauses.size() && clauses[k].active, "suppression invalide");
                clauses[k] = {};
            }
            exiger(ligne.terminee(), "suppression mal terminée");
            continue;
        }
        exiger(id > 0 && size_t(id) >= clauses.size(), "identifiant de clause non croissant");
        auto proposition = lire_clause(ligne);
        std::vector<int> touches;
        for (int lit : proposition) {
            int oppose = lit > 0 ? -1 : 1;
            int& valeur = valeurs[variable(lit)];
            exiger(valeur == 0 || valeur == oppose, "clause proposée tautologique");
            valeur = oppose;
            touches.push_back(variable(lit));
        }
        bool conflit = false;
        for (int k = ligne.entier(); k; k = ligne.entier()) {
            exiger(!conflit && k > 0 && size_t(k) < clauses.size() && clauses[k].active,
                   "indication RUP invalide");
            int libre = 0;
            for (int lit : clauses[k].litteraux) {
                int val = valeurs[std::abs(lit)];
                exiger(val != (lit > 0 ? 1 : -1), "prémisse déjà satisfaite");
                if (val == 0) {
                    exiger(libre == 0, "prémisse non unitaire");
                    libre = lit;
                }
            }
            if (libre == 0) conflit = true;
            else { valeurs[std::abs(libre)] = libre > 0 ? 1 : -1; touches.push_back(std::abs(libre)); }
        }
        for (int v : touches) valeurs[v] = 0;
        exiger(conflit && ligne.terminee(), "absence de contradiction");
        ++ajouts;
        if (proposition.empty()) {
            std::cout << ajouts << " ajouts RUP vérifiés jusqu’à la clause vide.\n";
            return;
        }
        clauses.resize(size_t(id) + 1);
        clauses[id] = {std::move(proposition), true};
    }
    throw std::runtime_error("aucune clause vide dérivée");
}

int main(int argc, char** argv) {
    try {
        exiger(argc == 3, "arguments attendus : formule.cnf preuve.lrat");
        verifier(argv[1], argv[2]);
        return 0;
    } catch (const std::exception& erreur) {
        std::cerr << erreur.what() << '\n';
        return 1;
    }
}
