// Lecteur du format oracle: taille unaire, puis triplets signés en base 1.
// Chaque fenêtre est dépliée, y compris les deux fenêtres à cheval sur la coupure.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cinttypes>
#include <iostream>
#include <string>
#include <vector>

struct Port {
    std::uint64_t position;
    std::size_t clause;
};

int main() {
    std::setvbuf(stdin, nullptr, _IOFBF, 1 << 20);
    std::uint64_t total = 0, queries = 0, fingerprint = 0, positive = 0;
    std::string unary;
    std::uint64_t n;
    while (std::scanf("%" SCNu64, &n) == 1) {
        // Longueur de trame redondante pour lire le mot unaire en bloc.
        if (std::getchar() != '\n') return 8;
        if (n < 5 || n % 2 || n > (UINT64_MAX >> 2)) return 1;
        unary.resize(n);
        if (std::fread(unary.data(),1,n,stdin) != n || std::getchar() != '\n') return 8;
        std::size_t t;
        if (std::scanf("%zu", &t) != 1) return 2;
        std::vector<Port> ports;
        bool planar = true;
        for (std::size_t c = 0; c < t; ++c) {
            int side = -1;
            for (int k = 0; k != 3; ++k) {
                std::int64_t lit;
                if (std::scanf("%" SCNd64, &lit) != 1 || !lit || lit < -static_cast<std::int64_t>(n)
                    || lit > static_cast<std::int64_t>(n)) return 3;
                auto p = static_cast<std::uint64_t>(lit > 0 ? lit-1 : -lit-1);
                if (side >= 0 && side != static_cast<int>(p%2)) planar = false;
                side = p%2;
                ports.push_back({p, c});
            }
        }
        if (std::getchar() != '\n') return 4;
        std::sort(ports.begin(), ports.end(), [](Port a, Port b){return a.position < b.position;});
        std::vector<unsigned char> seen(t);
        std::array<std::vector<std::size_t>, 2> stack;
        for (std::size_t k = 0; k < ports.size(); ++k) {
            auto [p,c] = ports[k];
            if (k && ports[k-1].position == p) return 5;
            auto &page = stack[p%2];
            if (!seen[c]) page.push_back(c);
            if (page.empty() || page.back() != c) planar = false;
            if (++seen[c] == 3 && !page.empty()) page.pop_back();
        }
        for (std::uint64_t i = 0; i < n; ++i) {
            if (unary[i] != '1') return 6;
            const auto a = i == 0 ? n - 1 : i - 1;
            const auto b = i + 1 == n ? 0 : i + 1;
            // Sommets P_i pairs, W_i impairs. W_i représente la fenêtre centrée en i.
            const std::array<std::uint64_t, 3> window{2*a, 2*i, 2*b};
            const auto side = 1 - i % 2;
            auto rail = [side](std::uint64_t j) { return 2*j + (j % 2 != side); };
            if (rail(i) != 2*i+1 || rail(a) != window[0] || rail(b) != window[2]
                || (rail(i)^1) != window[1]) return 7;
            fingerprint = (fingerprint ^ (window[0] + 3*window[1] + 7*window[2])) * 1099511628211ULL;
        }
        total += n;
        ++queries;
        positive += planar;
        std::cout << (planar ? "P" : "N") << std::endl;
    }
    std::cout << queries << " cercles, " << positive << " planaires, " << total
              << " fenêtres, empreinte " << fingerprint << '\n';
}
