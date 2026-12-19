// Certifie les passages entre classes d'une couche active et les préparations des auxiliaires.
#include "couplages.hpp"

enum Mode { libre, sans_lecture_dans_couplage, avec_lecture_dans_couplage };

void initialiser(Mode mode, const vector<Cycle>& catalogue) {
    cycles.clear();
    matchings.clear();
    index_of.clear();
    sizes.clear();
    intersection.clear();
    for (const auto& cycle : catalogue) {
        if (mode == libre || !(cycle.mask & bit(0))) cycles.push_back(cycle);
    }
    enumerate((1ULL << 36) - 1, 0, 0);
    if (mode != libre) {
        bool lecture_dans_couplage = mode == avec_lecture_dans_couplage;
        matchings.erase(remove_if(matchings.begin(), matchings.end(), [&](Word mot) {
            return bool(mot & bit(0)) != lecture_dans_couplage;
        }), matchings.end());
        index_of.clear();
        for (int i = 0; i < int(matchings.size()); ++i) index_of.emplace(matchings[i], i);
    }
    classify();
    assert(sizes.size() == 11);
    const int attendus[] = {263640, 175760, 87880};
    assert(int(matchings.size()) == attendus[mode]);
}

bool absence_preparable(Word paire) {
    vector<bool> possible(sizes.size());
    for (int i = 0; i < int(matchings.size()); ++i) {
        if (!(matchings[i] & paire)) possible[component[i]] = true;
    }
    return all_of(possible.begin(), possible.end(), [](bool present) { return present; });
}

int main() {
    rows.resize(36);
    for (auto& row : rows) for (auto& edge : row) cin >> edge.first >> edge.second;
    int nombre;
    cin >> nombre;
    vector<Cycle> catalogue(nombre);
    for (auto& cycle : catalogue) {
        int longueur;
        cin >> longueur;
        for (int i = 0; i < longueur; ++i) {
            int e;
            cin >> e;
            cycle.mask |= bit(e);
            if (i % 2 == 0) cycle.even |= bit(e);
        }
    }
    int n_paires;
    cin >> n_paires;
    vector<Word> paires;
    for (int i = 0; i < n_paires; ++i) {
        int e, f;
        cin >> e >> f;
        paires.push_back(bit(e) | bit(f));
    }
    assert(cin && nombre == 234);
    const Mode modes[] = {libre, sans_lecture_dans_couplage, avec_lecture_dans_couplage};
    for (Mode mode : modes) {
        initialiser(mode, catalogue);
        paires.erase(remove_if(paires.begin(), paires.end(), [](Word h) {
            return !absence_preparable(h);
        }), paires.end());
    }
    cout << "Paires préparables dans chaque classe des trois modes : " << paires.size() << endl;
    for (Mode mode : modes) {
        initialiser(mode, catalogue);
        Word reference = 0;
        int type = mode == avec_lecture_dans_couplage ? 0 : 2;
        for (int e = type; e < 108; e += 3) reference |= bit(e);
        int origine = component[index_of.at(reference)];
        Relations passages(sizes.size());
        int essayees = 0;
        for (auto h : paires) {
            append(passages, through(h));
            ++essayees;
            if (connected(origine, passages).size() == sizes.size()) break;
        }
        assert(connected(origine, passages).size() == 11);
        cout << "Mode " << mode << " : 11 classes reliées après " << essayees << " paires." << endl;
    }
}
