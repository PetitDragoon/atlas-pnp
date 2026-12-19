// Raccord d'un produit horizontal donné à quatre masques égaux.
// Le lanceur a_bandes.py fournit le noyau de CYC-0056 et le réseau étiqueté.
#include "couches_cyc0056.hpp"
#include <deque>
#include <optional>
#include <queue>
#include <set>
#include <tuple>

using Masks = std::array<unsigned, layers>;
using State = std::array<Word, layers>;
using BandNode = std::tuple<unsigned, int, int>; // masque central, classes du dessous et du dessus

struct Step {
    int move;
    Word below, above; // témoins de départ immédiatement avant le cycle
};

int count(unsigned mask) { return static_cast<int>(std::bitset<cells>(mask).count()); }

struct Search {
    Graph graph;
    std::map<std::tuple<int, unsigned, unsigned>, Partition> cache;
    std::array<std::map<Word, int>, layers> local;
    std::array<std::vector<int>, layers> band_moves;

    Search() {
        for (int id = 0; id < int(graph.moves.size()); ++id) {
            const Move& move = graph.moves[id];
            if (move.vertical == Masks{}) {
                int k = move.edges.front() / 64;
                local[k].emplace(move.horizontal[k], id);
            } else for (int k = 0; k < layers; ++k) {
                if (count(move.vertical[k]) == 2 &&
                    std::count(move.vertical.begin(), move.vertical.end(), 0u) == 3)
                    band_moves[k].push_back(id);
            }
        }
    }
    const Partition& get(int k, unsigned bottom, unsigned top) {
        auto [it, is_new] = cache.try_emplace({k, bottom, top});
        if (is_new) it->second = partition(graph.layer[k], bottom, top);
        return it->second;
    }
    static std::map<int, Word> exits(const Partition& from, int group,
                                     const Partition& to, Word horizontal) {
        std::map<int, Word> options;
        for (auto [word, id] : from.states) {
            if (id != group) continue;
            int next = to.id(word ^ horizontal);
            if (next >= 0) options.emplace(next, word);
        }
        return options;
    }
    std::optional<std::vector<Step>> band(const Masks& masks, const Tuple& groups, int k,
                                          unsigned goal, int budget) {
        int p = (k+3)%4, n = (k+1)%4;
        BandNode start{masks[k], groups[p], groups[k]};
        using Candidate = std::tuple<int, int, BandNode>;
        std::priority_queue<Candidate, std::vector<Candidate>, std::greater<Candidate>> queue;
        std::map<BandNode, std::pair<BandNode, Step>> parents;
        queue.emplace(count(masks[k]^goal), 0, start);
        parents.emplace(start, std::make_pair(start, Step{}));
        for (int visited = 0; visited < budget && !queue.empty(); ++visited) {
            auto [distance, depth, node] = queue.top(); queue.pop();
            auto [center, below_id, above_id] = node;
            if (distance == 0) {
                std::vector<Step> path;
                for (auto v = node; v != start; v = parents.at(v).first)
                    path.push_back(parents.at(v).second);
                std::reverse(path.begin(), path.end());
                return path;
            }
            const auto& below = get(p, masks[p], center);
            const auto& above = get(k, center, masks[n]);
            for (int id : band_moves[k]) {
                const auto& move = graph.moves[id];
                unsigned flip = move.vertical[k];
                if (count(center & flip) != 1) continue;
                unsigned next_mask = center ^ flip;
                auto a = exits(below, below_id, get(p, masks[p], next_mask), move.horizontal[p]);
                if (a.empty()) continue;
                auto b = exits(above, above_id, get(k, next_mask, masks[n]), move.horizontal[k]);
                for (auto [x, wx] : a) for (auto [y, wy] : b) {
                    BandNode target{next_mask, x, y};
                    if (parents.emplace(target, std::make_pair(node, Step{id, wx, wy})).second)
                        queue.emplace(count(next_mask ^ goal), depth+1, target);
                }
            }
        }
        return std::nullopt;
    }
    void turn(State& state, int id, std::vector<int>& path) const {
        const auto& move = graph.moves[id];
        bool expected = bool(state[move.edges[0]/64] & bit(move.edges[0]%64));
        for (int edge : move.edges) {
            check(edge != 0 && bool(state[edge/64] & bit(edge%64)) == expected,
                  "la lecture ou l'alternance du cycle est incorrecte");
            expected = !expected;
        }
        for (int edge : move.edges) state[edge/64] ^= bit(edge%64);
        path.push_back(id);
    }
    static constexpr Word vertical = 0x8888888888888888ULL;
    void prepare(State& state, int k, Word goal, const Partition& part,
                 std::vector<int>& path) const {
        Word first = state[k] & ~vertical;
        check(part.id(first) >= 0 && part.id(first) == part.id(goal), "préparation impossible");
        std::map<Word, std::pair<Word,int>> parents;
        parents.emplace(first, std::make_pair(first,-1));
        std::deque<Word> queue{first};
        while (!parents.count(goal)) {
            check(!queue.empty(), "témoin horizontal injoignable");
            Word w = queue.front(); queue.pop_front();
            for (auto [h,id] : local[k])
                if (part.id(w^h) >= 0 && parents.emplace(w^h, std::make_pair(w,id)).second)
                    queue.push_back(w^h);
        }
        std::vector<int> steps;
        for (Word w = goal; w != first; w = parents.at(w).first) steps.push_back(parents.at(w).second);
        for (auto it = steps.rbegin(); it != steps.rend(); ++it) turn(state,*it,path);
    }
    void isolates(int first, int second, int c, int d) {
        check(0 <= first && first < second && second < layers, "jonctions invalides");
        check(0 <= c && c < d && d < cells, "colonnes invalides");
        unsigned pair = (1u << c) | (1u << d);
        int isolated = 0;
        for (unsigned start = 0; start < patterns; ++start) {
            if (count(start) != 8 || count(start & pair) != 1) continue;
            Masks masks{start};
            for (int k = 1; k < layers; ++k)
                masks[k] = masks[k-1] ^ ((k-1 == first || k-1 == second) ? pair : 0u);
            std::array<std::vector<unsigned>,layers> available;
            for (int k = 0; k < layers; ++k) {
                auto part = partition(graph.layer[k], masks[k], masks[(k+1)%4]);
                auto& flags = available[k];
                flags.resize(part.sizes.size());
                for (auto [word, group] : part.states) for (int a = 1; a < cells; ++a) {
                    if (!(pair & bit(a)) && bool(word & bit(4*a)) != bool(start & bit(a)))
                        flags[group] |= 1u << a;
                }
            }
            for (int a = 0; a < int(available[0].size()); ++a)
                for (int b = 0; b < int(available[1].size()); ++b)
                    for (int u = 0; u < int(available[2].size()); ++u)
                        for (int v = 0; v < int(available[3].size()); ++v) {
                            if (available[0][a] & available[1][b] & available[2][u] & available[3][v])
                                continue;
                            ++isolated;
                            std::cout << "isole";
                            for (auto mask : masks) std::cout << ' ' << mask;
                            std::cout << ' ' << a << ' ' << b << ' ' << u << ' ' << v << '\n';
                        }
        }
        std::cout << "total_isoles " << isolated << '\n';
    }
    Tuple classes(const Masks& masks, const State& state) {
        Tuple groups;
        for (int k=0; k<layers; ++k) {
            Word v = 0;
            for (int c=0; c<cells; ++c) if (masks[k]&bit(c)) v |= bit(4*c+3);
            check((state[k]&vertical) == v && (state[0]&1), "masque vertical ou lecture");
            groups[k] = get(k,masks[k],masks[(k+1)%4]).id(state[k] & ~vertical);
            check(groups[k] >= 0, "orientation hors quotas");
        }
        return groups;
    }
    State representative(const Masks& masks, const Tuple& groups) {
        State state{};
        for (int k=0; k<layers; ++k) {
            const auto& part = get(k,masks[k],masks[(k+1)%4]);
            auto it = std::find_if(part.states.begin(),part.states.end(),
                                   [&](auto w){return w.second == groups[k];});
            check(it != part.states.end(),"classe initiale vide");
            state[k] = it->first;
            for (int c=0; c<cells; ++c) if (masks[k]&bit(c)) state[k] |= bit(4*c+3);
        }
        return state;
    }
    bool uniform(const Masks& input, const Tuple& groups, int budget) {
        auto initial = representative(input,groups);
        check(classes(input,initial) == groups,"classe initiale incohérente");
        Word size = 1;
        for (int k = 0; k < layers; ++k) {
            Word factor = get(k,input[k],input[(k+1)%4]).sizes.at(groups[k]);
            check(factor && size <= std::numeric_limits<Word>::max()/factor,"dépassement d'effectif");
            size *= factor;
        }
        std::cout << "effectif " << size << '\n';
        std::vector<unsigned> goals(input.begin(),input.end());
        std::sort(goals.begin(),goals.end());
        goals.erase(std::unique(goals.begin(),goals.end()),goals.end());
        std::stable_sort(goals.begin(),goals.end(),[&](auto a,auto b){
            return std::count(input.begin(),input.end(),a) > std::count(input.begin(),input.end(),b);
        });
        for (unsigned goal:goals) {
            std::vector<int> stages;
            for(int i=0;i<layers;++i) if (input[i]!=goal) stages.push_back(i);
            do {
                State state=initial; Masks masks=input; std::vector<int> path;
                bool success=true;
                for (int k : stages) {
                    auto steps=band(masks,classes(masks,state),k,goal,budget);
                    if (!steps) {success=false;break;}
                    int p=(k+3)%4, n=(k+1)%4;
                    for (const auto& s:*steps) {
                        prepare(state,p,s.below,get(p,masks[p],masks[k]),path);
                        prepare(state,k,s.above,get(k,masks[k],masks[n]),path);
                        turn(state,s.move,path);
                        masks[k]^=graph.moves[s.move].vertical[k];
                        classes(masks,state);
                    }
                    check(masks[k]==goal,"objectif de bande manqué");
                }
                if (success) {
                    check(std::all_of(masks.begin(),masks.end(),[&](auto m){return m==goal;}),
                          "quatre masques égaux manqués");
                    State replay=initial; std::vector<int> copy;
                    for (int id:path) turn(replay,id,copy);
                    check(replay==state && classes(masks,replay)==classes(masks,state),"rejeu manqué");
                    std::cout<<"depart"; for(Word w:initial)std::cout<<' '<<std::hex<<w;
                    std::cout<<"\narrivee"; for(Word w:state)std::cout<<' '<<std::hex<<w;
                    std::cout<<"\nmasque_uniforme "<<std::dec<<goal<<"\ncycles "<<path.size()<<'\n';
                    for(int id:path) {for(int e:graph.moves[id].edges)std::cout<<e<<' ';std::cout<<'\n';}
                    return true;
                }
            } while(std::next_permutation(stages.begin(),stages.end()));
        }
        return false;
    }
};

int main(int argc, char** argv) {
    try {
        if (argc == 6 && std::string(argv[1]) == "--isoles") {
            Search search;
            search.isolates(std::stoi(argv[2]), std::stoi(argv[3]), std::stoi(argv[4]), std::stoi(argv[5]));
            return 0;
        }
        check(argc==10,"quatre masques décimaux, quatre classes et un budget de bande sont requis");
        Masks masks; Tuple groups; Search search;
        for(int k=0;k<layers;++k) {
            const int m=std::stoi(argv[1+k]); check(m>=0 && m<patterns,"masque invalide");
            masks[k]=m; groups[k]=std::stoi(argv[5+k]);
        }
        const int budget=std::stoi(argv[9]); check(budget>0,"budget invalide");
        if (!search.uniform(masks,groups,budget)) {std::cerr<<"aucun chemin trouvé sous ce budget\n";return 2;}
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
