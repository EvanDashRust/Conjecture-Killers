// Finite search for radius_three.md, C++20. The output is a sequence of
// choices of which vertex to extend. Independently replay it in Python.
// No cap is imposed on a target graph or on the degree of the center.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>

using Mask = std::uint64_t;
constexpr Mask bit(int i) { return Mask(1) << i; }
constexpr int first(Mask m) { return std::countr_zero(m); }

struct State {
    int n = 0;
    std::array<Mask,64> adj{};
    std::array<int,64> layer{};
    std::array<Mask,4> sites{};

    int create(int color) {
        if (n >= 64) std::abort();
        int v = n++;
        layer[v] = color;
        sites[color] |= bit(v);
        return v;
    }

    void link(int x, int y) {
        if (x == y || (adj[x]&bit(y))) std::abort();
        adj[x] |= bit(y);
        adj[y] |= bit(x);
    }

    // i counts one plus the number of old path edges already taken.
    bool bad_path(int x, int y, int i, Mask used) const {
        if ((i == 3 || i == 7 || i == 15) && (adj[x]&bit(y))) return true;
        if (i >= 15 || (i >= 7 && n < 16) || (i >= 3 && n < 8)) return false;
        for (Mask m = adj[x]&~used; m; m &= m-1) {
            int z = first(m);
            if (bad_path(z,y,i+1,used|bit(z))) return true;
        }
        return false;
    }

    bool extend(int x, int y) {
        if (bad_path(x,y,1,bit(x)|bit(y))) return false;
        link(x,y);
        return true;
    }

    bool parent(int x) const { return adj[x]&sites[layer[x]-1]; }
    bool deficient(int x) const { return std::popcount(adj[x]) < 3 || !parent(x); }

    // callback returns false for an early stop in the ordering heuristic only.
    template<class Emit> void children(int x, Emit emit) const {
        int a = layer[x];
        bool has = parent(x);
        State h;
        for (int y = 1; y < n; ++y) {
            int b = layer[y];
            if (x == y || (adj[x]&bit(y)) || std::abs(a-b)>1) continue;
            if (!has && b != a-1) continue;
            if (a+b == 3) continue; // Every 2 already has its unique 1.
            h = *this;
            if (h.extend(x,y) && !emit(h)) return;
        }
        for (int b = std::max(1,a-1); b <= std::min(3,has?a+1:a-1); ++b) {
            if (b == 1 && a == 2) continue;
            if (b == 1) {
                h = *this;
                int y = h.create(1);
                h.link(y,0);
                if (h.extend(x,y) && !emit(h)) return;
            } else if (b == 2 && a != 1) {
                for (Mask m = sites[1]; m; m &= m-1) {
                    h = *this;
                    int t = h.create(2);
                    h.link(x,t);
                    if (h.extend(t,first(m)) && !emit(h)) return;
                }
                h = *this;
                int t = h.create(2), s = h.create(1);
                h.link(s,0);
                h.link(t,s);
                if (h.extend(x,t) && !emit(h)) return;
            } else {
                h = *this;
                int y = h.create(b);
                h.link(x,y);
                if (!emit(h)) return;
            }
        }
    }
};

std::string trace;
int peak = 0, depth = 0, leaves = 0;

void explore(const State &g, int d) {
    peak = std::max(peak,g.n);
    depth = std::max(depth,d);
    int pick = -1, limit = 100000;
    for (int x = 1; x < g.n; ++x) {
        if (!g.deficient(x)) continue;
        if (g.layer[x]<3 && pick>0 && g.layer[pick]>=3) continue;
        if (g.layer[x]==3 && (pick<0 || g.layer[pick]<3)) limit = 100000;
        int count = 0;
        g.children(x,[&](const State &){ return ++count < limit; });
        if (count < limit) {
            pick = x;
            limit = count;
        }
        if (count == 0) break;
    }
    if (pick < 1) std::abort(); // A saturated candidate is never pruned.
    constexpr char alphabet[] = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_";
    trace += alphabet[pick];
    if (!limit) ++leaves;
    g.children(pick,[&](const State &h){ explore(h,d+1); return true; });
}

int main() {
    State g;
    g.create(0); g.create(1); g.link(0,1);
    explore(g,0);
    for (std::size_t i = 0; i < trace.size(); i += 96)
        std::puts(trace.substr(i,96).c_str());
    std::fprintf(stderr,"states %zu leaves %d peak %d depth %d\n",
                 trace.size(),leaves,peak,depth);
}
