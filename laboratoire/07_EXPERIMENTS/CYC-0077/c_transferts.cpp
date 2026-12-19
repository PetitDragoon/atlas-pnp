// CYC-0077, exploration C. Entrée fournie par c_verifier.py.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Mask = uint64_t;
struct Matching {
  Mask one, two;
  int64_t key;
  int digit(int site) const {
    return int((one >> site) & 1) + 2 * int((two >> site) & 1);
  }
};
struct UnionFind {
  vector<int> p;
  explicit UnionFind(size_t n) : p(n, -1) {}
  int root(int i) { return p[i] < 0 ? i : p[i] = root(p[i]); }
  void join(int i, int j) {
    i = root(i);
    j = root(j);
    if (i != j) {
      if (p[i] > p[j])
        swap(i, j);
      p[i] += p[j];
      p[j] = i;
    }
  }
};
struct Move {
  Mask active;
  Matching from;
  int64_t delta;
  bool anchor;
};
constexpr int n = 36;
array<array<int, 3>, 36> neighbor;
array<Mask, 36> options;
array<int64_t, 36> weight;
array<vector<int>, 72> adj;
vector<Matching> states;
vector<Move> moves;
void list_matchings(Mask free_a, Mask used_b, Matching s) {
  if (!free_a) {
    states.push_back(s);
    return;
  }
  int best = -1, size = 4;
  for (Mask m = free_a; m; m &= m - 1) {
    int a = __builtin_ctzll(m);
    int k = __builtin_popcountll(options[a] & ~used_b);
    if (!k)
      return;
    if (k < size) {
      best = a;
      size = k;
      if (k == 1)
        break;
    }
  }
  Mask site_bit = Mask(1) << best;
  for (int j = 0; j < 3; ++j) {
    Mask pb = Mask(1) << neighbor[best][j];
    if (used_b & pb)
      continue;
    list_matchings(free_a ^ site_bit, used_b | pb,
                   {s.one | (j == 1 ? site_bit : 0),
                    s.two | (j == 2 ? site_bit : 0), s.key + j * weight[best]});
  }
}
Matching alternating_half(const vector<int> &path, int parity) {
  Matching s{};
  int k = path.size();
  for (int i = parity; i < k; i += 2) {
    int a = path[i], b = path[(i + 1) % k];
    if (a >= n)
      swap(a, b);
    b -= n;
    int j = 0;
    while (neighbor[a][j] != b)
      ++j;
    Mask bit = Mask(1) << a;
    if (j == 1)
      s.one |= bit;
    if (j == 2)
      s.two |= bit;
    s.key += j * weight[a];
  }
  return s;
}
void list_cycles(vector<int> &path, array<bool, 72> &seen) {
  int first = path.front(), last = path.back();
  for (int v : adj[last]) {
    if (v == first && path.size() >= 4 && path[1] < last) {
      Matching from = alternating_half(path, 0), to = alternating_half(path, 1);
      Mask active = 0;
      for (int w : path)
        if (w < n)
          active |= Mask(1) << w;
      // La liaison publiée est le choix 0 au site A de numéro 0.
      bool anchor = (active & 1) && (((from.one | from.two) & 1) == 0 ||
                                     ((to.one | to.two) & 1) == 0);
      moves.push_back({active, from, to.key - from.key, anchor});
    }
    if (v > first && !seen[v] && path.size() < 12) {
      path.push_back(v);
      seen[v] = true;
      list_cycles(path, seen);
      seen[v] = false;
      path.pop_back();
    }
  }
}
int main() {
  for (int a = 0; a < n; ++a) {
    weight[a] = (a ? weight[a - 1] * 3 : 1);
    for (int &b : neighbor[a]) {
      if (!(cin >> b) || b < 0 || b >= n)
        throw invalid_argument("indice de site B invalide");
      options[a] |= Mask(1) << b;
      adj[a].push_back(n + b);
      adj[n + b].push_back(a);
    }
  }
  for (int v = 0; v < 2 * n; ++v) {
    vector<int> path = {v};
    array<bool, 72> seen{};
    seen[v] = true;
    list_cycles(path, seen);
  }
  list_matchings((Mask(1) << n) - 1, 0, {});
  unordered_map<int64_t, int> index;
  index.reserve(states.size());
  for (int i = 0; i < (int)states.size(); ++i)
    if (!index.emplace(states[i].key, i).second)
      return 2;
  UnionFind all(states.size()), pinned(states.size());
  long long matches = 0;
  for (const Move &m : moves)
    for (int i = 0; i < (int)states.size(); ++i) {
      const auto &s = states[i];
      if (((s.one ^ m.from.one) | (s.two ^ m.from.two)) & m.active)
        continue;
      int j = index.at(s.key + m.delta);
      all.join(i, j);
      if (!m.anchor)
        pinned.join(i, j);
      ++matches;
    }
  vector<int> plane_class(states.size()), pinned_class(states.size());
  unordered_map<int, int> plane_labels, pinned_labels;
  auto label = [](auto &m, auto i) {
    auto it = m.find(i);
    if (it != m.end())
      return it->second;
    int j = m.size();
    m.emplace(i, j);
    return j;
  };
  for (int i = 0; i < (int)states.size(); ++i) {
    plane_class[i] = label(plane_labels, all.root(i));
    pinned_class[i] = label(pinned_labels, pinned.root(i));
  }
  int u = plane_labels.size(), p = pinned_labels.size();
  auto anchor = [&](int i) {
    return ((states[i].one | states[i].two) & 1) == 0;
  };
  UnionFind free_pairs(2 * u * u), pinned_pairs(2 * p * u);
  // Pour chaque permutation témoin G, énumérer les décompositions du complément
  // en F et H.
  int64_t witness_key;
  size_t witnesses = 0;
  while (cin >> witness_key) {
    ++witnesses;
    int i = index.at(witness_key);
    const Matching &witness = states[i];
    vector<pair<int, int>> free_transitions, pinned_transitions;
    auto split_complement = [&](auto &&split_complement, int a, Mask used_b,
                                int64_t key_f, int64_t key_h) -> void {
      if (a == n) {
        int j = index.at(key_f), k = index.at(key_h);
        free_transitions.emplace_back(plane_class[j], plane_class[k]);
        if (!anchor(i) && !anchor(j))
          pinned_transitions.emplace_back(pinned_class[j], pinned_class[k]);
        return;
      }
      int move_digit = witness.digit(a);
      for (int d = 0; d < 3; ++d) {
        Mask bit = Mask(1) << neighbor[a][d];
        if (d == move_digit || (used_b & bit))
          continue;
        split_complement(split_complement, a + 1, used_b | bit,
                         key_f + d * weight[a],
                         key_h + (3 - d - move_digit) * weight[a]);
      }
    };
    split_complement(split_complement, 0, 0, 0, 0);
    auto uniq = [](auto &v) {
      sort(v.begin(), v.end());
      v.erase(unique(v.begin(), v.end()), v.end());
    };
    uniq(free_transitions);
    uniq(pinned_transitions);
    // Dans une paire de couches, la permutation G doit être identique sur les
    // deux plans ramenés au modèle pair.
    for (auto [j, k] : free_transitions)
      for (auto [l, m] : free_transitions)
        free_pairs.join(j * u + l, (u + k) * u + m);
    for (auto [j, k] : pinned_transitions)
      for (auto [l, m] : free_transitions)
        pinned_pairs.join(j * u + l, (p + k) * u + m);
  }
  // Pour cette couche, fixer l'état de la liaison distingue exactement
  // deux copies des classes planes, une de chaque valeur du bit.
  vector<int> pin_by_class(2 * u, -1), class_sizes(u), pinned_sizes(2 * u);
  for (int i = 0; i < (int)states.size(); ++i) {
    int entry = anchor(i) * u + plane_class[i];
    if (pin_by_class[entry] >= 0 && pin_by_class[entry] != pinned_class[i])
      throw logic_error("classe plane scindée");
    pin_by_class[entry] = pinned_class[i];
    ++pinned_sizes[entry];
    ++class_sizes[plane_class[i]];
  }
  if (find(pin_by_class.begin(), pin_by_class.end(), -1) != pin_by_class.end())
    throw logic_error("classe plane absente");
  int ref = index.at([&] {
    int64_t v = 0;
    for (int a = 0; a < n; ++a)
      v += 2 * weight[a];
    return v;
  }());
  int reference_class = plane_class[ref];
  // Partenaires impairs des couches (0, 2, 4) dans les cinq appariements sans
  // croisement.
  const array<array<int, 3>, 5> partners = {
      {{1, 3, 5}, {5, 1, 3}, {3, 1, 5}, {1, 5, 3}, {5, 3, 1}}};
  int count = 1;
  for (int k = 0; k < 6; ++k)
    count *= u;
  UnionFind global(2 * count);
  for (const auto &odd : partners) {
    unordered_map<int64_t, int> reg;
    for (int side = 0; side < 2; ++side)
      for (int code = 0; code < count; ++code) {
        int v = code;
        array<int, 6> q;
        for (int &z : q) {
          z = v % u;
          v /= u;
        }
        int z = pinned_pairs.root(
            (side * p + pin_by_class[side * u + q[0]]) * u + q[odd[0]]);
        int b = free_pairs.root((side * u + q[2]) * u + q[odd[1]]),
            c = free_pairs.root((side * u + q[4]) * u + q[odd[2]]);
        // Une classe isolée interdit de synchroniser la première bascule.
        if (pinned_pairs.p[z] == -1 || free_pairs.p[b] == -1 ||
            free_pairs.p[c] == -1)
          continue;
        int64_t key = (int64_t(z) * 2 * u * u + b) * 2 * u * u + c;
        int id = side * count + code;
        auto entry = reg.emplace(key, id);
        if (!entry.second)
          global.join(id, entry.first->second);
      }
  }
  // P a toutes ses liaisons verticales à zéro et son appariement plan de
  // type 2.
  int reference_code = 0;
  for (int i = 0; i < 6; ++i)
    reference_code = reference_code * u + reference_class;
  int home = global.root(reference_code);
  long long reachable[2] = {};
  unordered_map<int, int> histogram;
  __uint128_t weighted[2] = {};
  for (int i = 0; i < 2 * count; ++i) {
    int root = global.root(i);
    if (root == home) {
      int side = i / count;
      int v = i % count;
      ++reachable[side];
      __uint128_t product = pinned_sizes[side * u + v % u];
      v /= u;
      for (int k = 1; k < 6; ++k) {
        product *= class_sizes[v % u];
        v /= u;
      }
      weighted[side] += product;
    }
    ++histogram[root];
  }
  auto decimal = [](__uint128_t v) {
    string out;
    do {
      out += char(48 + v % 10);
      v /= 10;
    } while (v);
    reverse(out.begin(), out.end());
    return out;
  };
  cout << "PLANS " << moves.size() << ' ' << states.size() << ' ' << matches
       << ' ' << witnesses << '\n';
  cout << "TOTAL " << u << ' ' << p << ' ' << histogram.size() << ' '
       << reachable[0] << ' ' << reachable[1] << ' ' << count << endl;
  cout << "WEIGHT " << decimal(weighted[0]) << ' ' << decimal(weighted[1])
       << endl;
  for (int scenario = 0; scenario < count; ++scenario) {
    if (global.root(scenario) == home)
      continue;
    cout << "EXEMPLE_NON_COUVERT";
    int encoded = scenario;
    for (int layer = 0; layer < 6; ++layer) {
      int id = encoded % u;
      encoded /= u;
      for (int i = 0; i < (int)states.size(); ++i) {
        if (plane_class[i] == id && (layer != 0 || !anchor(i))) {
          cout << ' ' << states[i].key;
          break;
        }
      }
    }
    cout << '\n';
    break;
  }
  for (int i = 0; i < u; ++i)
    cout << "size " << i << ' ' << class_sizes[i] << ' ' << pinned_sizes[i]
         << ' ' << pinned_sizes[u + i] << endl;
}
