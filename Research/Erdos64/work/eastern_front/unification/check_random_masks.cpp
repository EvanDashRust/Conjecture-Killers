// Clean singles with d >= 1, C = nu = r, exterior sites X.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
using Mask = std::uint64_t;

int pack(Mask starts, int width) {
    int count = 0;
    while (starts) {
        starts >>= std::countr_zero(starts) + width;
        ++count;
    }
    return count;
}

int triples(Mask m) { return pack(m & (m >> 2), 3); }

// Start positions of direct seven-site paths and three-site legs.
bool violates(Mask free, Mask owner, int g) {
    Mask legs = ((free >> 2) & owner) | ((owner >> 2) & free);
    Mask direct = free & (free >> 6);
    if (pack(direct, 7) > g || std::min(2, pack(legs, 3)-1) > g)
        return true;
    for (Mask d = direct; d; d &= d-1) {
        int i = std::countr_zero(d);
        Mask other = legs & ~((Mask(511) << i) >> 2);
        if (1 + std::min(2, pack(other, 3)-1) > g)
            return true;
        if (g == 2) {
            for (Mask e = d & ~(Mask(127) << i); e; e &= e-1) {
                int j = std::countr_zero(e);
                if (pack(other & ~((Mask(511) << j) >> 2), 3) >= 2)
                    return true;
            }
        }
    }
    return false;
}

struct Search {
    int n, x, r, d, m;
    Mask full, duals;
    static constexpr Mask bad = (Mask(1)<<2) | (Mask(1)<<6)
                              | (Mask(1)<<14) | (Mask(1)<<30);

    void owners(Mask holes, Mask owner, Mask open, int prefix) const {
        Mask partial = ((Mask(1)<<prefix)-1) & (~(owner | holes) | duals);
        if (violates(partial, owner, d))
            return;
        if (open) {
            int i = std::countr_zero(open);
            open &= open-1;
            owners(holes, owner, open, i+1);
            owners(holes, owner | (Mask(1)<<i), open & ~(bad<<i), i+1);
            return;
        }
        if (std::popcount(owner) < 2)
            return;
        Mask free = (full & ~(holes | owner)) | duals;
        int f = std::max(m-2, triples(free));
        if (d == 2)
            f = std::max(f, 1 + triples(free & ~owner));
        int g = m + d - 2 - f;
        if (g < 0 || violates(free, owner, g))
            return;
        std::string word;
        for (int j=0; j<n; ++j)
            word += "XAVD"[((owner>>j)&1)*2 + ((free>>j)&1)];
        if (d == 2 && std::string(word.rbegin(), word.rend()) < word)
            return;
        std::cout << word << ' ' << f << ' ' << g << '\n';
    }

    void choose_holes(Mask holes, int count, int prefix) const {
        Mask marked = ((Mask(1)<<prefix)-1) & ~holes;
        if (triples(marked) > m || pack(marked & (marked>>6),7) > d+2)
            return;
        if (count) {
            for (int i=prefix; i <= n-count-(d-1); ++i)
                choose_holes(holes | (Mask(1)<<i), count-1, i+1);
            return;
        }
        marked = full & ~holes;
        if (triples(marked) != m || pack(marked & (marked>>6),7) > d+2)
            return;
        Mask open = marked & ~duals & ~bad;
        if (d == 2)
            for (int gap : {2,6,14,30})
                if (gap < n)
                    open &= ~(Mask(1) << (n-1-gap));
        owners(holes, duals, open, 0);
    }

    void run() {
        full = (Mask(1)<<n)-1;
        duals = 1 | (Mask(d-1) << (n-1));
        if (duals & bad)
            return;
        m = n/3 - x + r;
        if (m >= 0)
            choose_holes(0, x, 1);
    }
};

int main() {
    for (int d : {1,2})
        for (auto [r,x] : {std::pair{0,2}, {1,4}, {2,4}, {2,5}, {2,6}})
            for (int n=r+3; n<=6+2*x+7*(d+2); n+=3) {
                Search test{n,x,r,d,0,0,0};
                test.run();
            }
}
