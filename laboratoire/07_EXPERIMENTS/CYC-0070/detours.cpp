// Sorties des classes de poids huit non reliées par la seule préparation.
// Les numéros de mouvements sont leurs positions dans le catalogue de CYC-0056.
#include "couches.hpp"
#include <fstream>
#include <set>
#include <sstream>
#include <string>

using Etat = std::array<Word,4>;
using Masques = std::array<unsigned,4>;
using Cle = std::pair<Masques,Etat>;
int poids(unsigned m) { return int(std::bitset<16>(m).count()); }

struct CycleRapide {
    Etat support{}, parite{};
    Masques vertical{};
    explicit CycleRapide(const Move& c) : vertical(c.vertical) {
        for (size_t i = 0; i < c.edges.size(); ++i) {
            int e = c.edges[i];
            support[e/64] |= bit(e%64);
            if (i % 2 == 0) parite[e/64] |= bit(e%64);
        }
    }
    bool possible(const Etat& s) const {
        bool direct = true, inverse = true;
        for (int k = 0; k < 4; ++k) {
            Word choisi = s[k] & support[k];
            direct = direct && choisi == parite[k];
            inverse = inverse && choisi == (support[k] ^ parite[k]);
            if (!direct && !inverse) return false;
        }
        return true;
    }
    void inverser(Etat& s, Masques& m) const {
        for (int k = 0; k < 4; ++k) {
            s[k] ^= support[k]; m[k] ^= vertical[k];
        }
    }
};

struct Classes {
    std::map<std::array<int,3>, std::map<Word,Word>> canoniques;
    const Graph& graphe;
    explicit Classes(const Graph& g) : graphe(g) {}
    Cle canonique(const Etat& s, const Masques& m) {
        Etat rep{};
        for (int k=0; k<4; ++k) {
            unsigned bas=m[k], haut=m[(k+1)%4];
            auto [it, neuf]=canoniques.try_emplace({k,int(bas),int(haut)});
            auto& mots=it->second;
            if (neuf) {
                Partition p=partition(graphe.layer[k],bas,haut);
                std::vector<Word> minima(p.sizes.size(),std::numeric_limits<Word>::max());
                for (auto [mot,groupe]:p.states) minima[groupe]=std::min(minima[groupe],mot);
                for (auto [mot,groupe]:p.states) mots.emplace(mot,minima[groupe]);
            }
            rep[k]=mots.at(s[k]&0x7777777777777777ULL);
        }
        return {m,rep};
    }
};

struct Point { Etat s; Masques m; };

Point decoder(const Cle& cle) {
    Point p{cle.second,cle.first};
    for (int k=0;k<4;++k)
        for (int i=0;i<16;++i) if (p.m[k] & bit(i)) p.s[k] |= bit(4*i+3);
    return p;
}

int desaccord(const Masques& m) {
    int d=0;
    for (int k=0;k<4;++k) d+=poids(m[k]^m[(k+1)%4]);
    return d;
}

struct Recherche {
    Classes classes;
    std::vector<CycleRapide> cycles;
    std::set<Cle> restes;
    std::set<std::pair<int,int>> paires;
    std::vector<Cle> departs;
    explicit Recherche(const Graph& graphe) : classes(graphe) {
        for (const Move& m : graphe.moves) cycles.emplace_back(m);
    }
    void lire(const char* fichier) {
        std::ifstream in(fichier); check(bool(in),"inventaire manquant");
        std::string ligne;
        while (std::getline(in,ligne)) {
            std::istringstream entree(ligne);
            std::string type; int a,b,j,fixe;
            if (!(entree>>type>>a>>b>>j>>fixe)) continue;
            if (type=="secteur") {paires.insert({a,b}); continue;}
            if (type!="reste") continue;
            unsigned m; int racine; Etat h{};
            entree>>m>>racine;
            for (auto& w:h) entree>>w;
            check(!entree.fail(),"reste tronqué");
            Masques masques{};
            for (int k=0;k<4;++k) {
                masques[k]=m;
                if (j & (1<<k)) m^=unsigned(bit(a)|bit(b));
            }
            Cle cle{masques,h};
            check(restes.insert(cle).second,"classe résiduelle dupliquée");
            departs.push_back(cle);
        }
    }
    bool ancre(const Point& p) {
        int d=desaccord(p.m), w=poids(p.m[0]);
        if (d==0 || w==1 || w==15) return true;
        if (d!=4 || w!=8) return false;
        unsigned ecart=0;
        for (int k=0;k<4;++k) ecart |= p.m[k]^p.m[(k+1)%4];
        check(poids(ecart)==2,"profil hors classification");
        int a=__builtin_ctz(ecart), b=__builtin_ctz(ecart&(ecart-1));
        if (!paires.count({a,b})) return false;
        return !restes.count(classes.canonique(p.s,p.m));
    }
    bool chercher(const Point& source, int profondeur, std::vector<int>& chemin) {
        if (profondeur==0) return ancre(source);
        for (int i=0; i<int(cycles.size()); ++i) {
            if (!chemin.empty() && i==chemin.back()) continue;
            const auto& cycle=cycles[i];
            if (!cycle.possible(source.s)) continue;
            Point p=source;
            cycle.inverser(p.s,p.m);
            if (profondeur==1 && p.m==source.m && !chemin.empty()) {
                // Un dernier pas horizontal conserve la classe et toutes les cibles de ancre().
                continue;
            }
            chemin.push_back(i);
            if (chercher(p,profondeur-1,chemin)) return true;
            chemin.pop_back();
        }
        return false;
    }
};

int main(int argc, char** argv) {
    try {
        check(argc==3,"inventaire et profondeur attendus");
        Graph graph; Recherche recherche(graph); recherche.lire(argv[1]);
        int limite=std::stoi(argv[2]);
        for (size_t n=0;n<recherche.departs.size();++n) {
            const Cle& cle=recherche.departs[n];
            const Point p=decoder(cle);
            check((p.s[0]&1) && recherche.classes.canonique(p.s,p.m)==cle,"représentant invalide");
            std::vector<int> chemin;
            bool gagne=false;
            for (int l=1;l<=limite&&!gagne;++l) gagne=recherche.chercher(p,l,chemin);
            std::cout << (gagne?"sortie":"ouvert") << ' ' << n;
            for (int i:chemin) {
                std::cout << ' ';
                const auto& support = graph.moves[i].edges;
                for (size_t j=0; j<support.size(); ++j) {
                    if (j) std::cout << ',';
                    std::cout << support[j];
                }
            }
            std::cout << '\n';
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n'; return 1;
    }
}
