#pragma once

// Couplages, mouvements alternés et composantes après ajout de liaisons.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using Word = unsigned __int128;
using namespace std;

struct Hash {
    size_t operator()(Word word) const {
        return uint64_t(word) ^ (uint64_t(word >> 64) * 0x9e3779b97f4a7c15ULL);
    }
};

struct Cycle {
    Word mask = 0, even = 0;
};

using Relations = vector<set<int>>;
vector<array<pair<int, int>, 3>> rows;
vector<Cycle> cycles;
vector<Word> matchings, intersection;
unordered_map<Word, int, Hash> index_of;
vector<int> component, sizes;

Word bit(int edge) { return Word(1) << edge; }

void enumerate(uint64_t remaining, uint64_t used, Word word) {
    if (!remaining) {
        bool inserted = index_of.emplace(word, matchings.size()).second;
        assert(inserted);
        matchings.push_back(word);
        return;
    }
    int best = -1, smallest = 4;
    for (auto t = remaining; t; t &= t - 1) {
        int site = __builtin_ctzll(t), choices = 0;
        for (auto [b, e] : rows[site]) choices += !(used & (1ULL << b));
        if (!choices) return;
        if (choices < smallest) {
            best = site;
            smallest = choices;
            if (choices == 1) break;
        }
    }
    for (auto [b, e] : rows[best]) {
        if (!(used & (1ULL << b))) {
            enumerate(remaining ^ (1ULL << best), used | (1ULL << b), word | bit(e));
        }
    }
}

template <typename Visit>
void neighbors(Word w, Visit visit) {
    for (auto c : cycles) {
        Word a = w & c.mask;
        if (a == c.even || a == (c.mask ^ c.even)) visit(w ^ c.mask);
    }
}

void classify() {
    component.assign(matchings.size(), -1);
    for (int i = 0; i < int(matchings.size()); ++i) {
        if (component[i] != -1) continue;
        int id = sizes.size();
        vector<int> queue{i};
        component[i] = id;
        Word common = matchings[i];
        for (size_t p = 0; p < queue.size(); ++p) {
            Word w = matchings[queue[p]];
            common &= w;
            neighbors(w, [&](Word other) {
                int j = index_of.at(other);
                if (component[j] == -1) {
                    component[j] = id;
                    queue.push_back(j);
                }
            });
        }
        sizes.push_back(queue.size());
        intersection.push_back(common);
    }
}

// H contient une ou deux arêtes disjointes qu'un tour ajoute au couplage.
// Les mots intermédiaires possèdent un bit supplémentaire en chacun de leurs bouts.
Relations through(Word h) {
    unordered_set<Word, Hash> seen;
    Relations relation(sizes.size());
    for (auto m : matchings) {
        if ((m & h) || !seen.insert(m | h).second) continue;
        vector<Word> queue{m | h};
        set<int> endpoints;
        for (size_t p = 0; p < queue.size(); ++p) {
            Word w = queue[p];
            if ((w & h) == h) endpoints.insert(component[index_of.at(w ^ h)]);
            neighbors(w, [&](Word other) {
                if (seen.insert(other).second) queue.push_back(other);
            });
        }
        for (int c : endpoints) relation[c].insert(endpoints.begin(), endpoints.end());
    }
    return relation;
}

void append(Relations &to, const Relations &from) {
    for (size_t i = 0; i < to.size(); ++i) to[i].insert(from[i].begin(), from[i].end());
}

set<int> connected(int source, const Relations &relations) {
    vector<int> queue{source};
    set<int> reached{source};
    for (size_t i = 0; i < queue.size(); ++i) {
        for (int v : relations[queue[i]]) if (reached.insert(v).second) queue.push_back(v);
    }
    return reached;
}

