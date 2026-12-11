// Exhaustive upper bounds on local menus in unequal_forks.md.
// Stop with an error on any representation limit or unexpected completion.
#ifdef NDEBUG
#error Compile with assertions enabled
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
using Mask = uint64_t;
Mask bit(int i) { assert(0 <= i && i < 64); return Mask{1} << i; }
Mask interval(int i, int j) { return bit(j + 1) - bit(i); }
int take(Mask &m) {
    assert(m);
    int i = __builtin_ctzll(m);
    m &= m-1;
    return i;
}

struct Search {
    // kind 2 ordinary, 3 end, 4 middle retaining the opposite hub.
    // The prescribed path is 0,1,...,b. Only kind 4 permits dyadics through b.
    int kind, b, n, peak;
    uint64_t visits = 0, full = 0;
    Mask g[64] = {};
    Search(int kind, int b): kind(kind), b(b), n(b+1), peak(n) {}
    void toggle(int u, int v) {
        assert(0 <= u && u < 64 && 0 <= v && v < 64 && u != v);
        g[u] ^= bit(v);
        g[v] ^= bit(u);
    }

    // Per-state scratch. Never consulted after the first recursive child.
    int cap[64][64];
    Mask open, forbid[64];
    void right(int v, int x, Mask used, int d) {
        if (open & bit(x)) cap[x][v] = cap[v][x] = min(cap[x][v], b-d);
        for (Mask m = g[x] & ~used; m;) {
            int y = take(m);
            right(v, y, used | bit(y), d+1);
        }
    }
    void left(int x, Mask used, int d) {
        if (open & bit(x)) right(x, b, used, d);
        for (Mask m = g[x] & ~used; m;) {
            int y = take(m);
            left(y, used | bit(y), d+1);
        }
    }
    void cycles(int x, Mask used, int d) {
        if (open & bit(x)) {
            for (int p = 4; p <= d+b; p *= 2)
                if (p > d) forbid[x] |= bit(p-d);
        }
        for (Mask m = g[x] & ~used; m;) {
            int y = take(m);
            cycles(y, used | bit(y), d+1);
        }
    }
    Mask paths(int x, int y, Mask used, int d = 0) {
        if (x == y) return bit(d);
        Mask out = 0;
        for (Mask m = g[x] & ~used; m;) {
            int z = take(m);
            out |= paths(z, y, used | bit(z), d+1);
        }
        return out;
    }
    // Simultaneous disjoint pair, joining the second pair after a first path.
    Mask pairs(int x, int y, int p, int q, Mask used, int d = 0) {
        if (x == y) {
            if (used & (bit(p) | bit(q))) return 0;
            return paths(p, q, used | bit(p)) << d;
        }
        Mask out = 0;
        for (Mask m = g[x] & ~used; m;) {
            int z = take(m);
            out |= pairs(z, y, p, q, used | bit(z), d+1);
        }
        return out;
    }
    void completed(int other) {
        ++full;
        assert(kind != 2);
        assert(n < 64 && other > 0 && other != b);
        for (int x = 0; x < n; ++x)
            assert(__builtin_popcountll(g[x]) == (x == 0 || x == b || x == other ? 2 : 3));
        assert((63 - __builtin_clzll(paths(0,b,bit(0)))) == b);
        if (kind == 3) {
            array<Mask,3> a{paths(0,b,bit(0)), paths(0,other,bit(0)), paths(b,other,bit(b))};
            sort(a.begin(), a.end());
            if (n == 3) assert(a[0] == interval(1,2) && a[2] == a[0]);
            else if (n == 7) {
                assert(a[1] == interval(2,6) && a[2] == a[1]);
                assert(a[0] == a[1] || a[0] == interval(3,6));
            } else {
                assert(n == 15 && a[0] == interval(5,14));
                assert(a[1] == interval(3,14) && a[2] == a[1]);
            }
            return;
        }

        Mask r = g[b];
        int p = take(r), q = take(r);
        assert(p && q && p != other && q != other);
        const int l[] = {0,other}, h[] = {p,q};
        int s[4], t[4];
        Mask menu[4];
        for (int i = 0; i < 4; ++i) {
            int x = l[i/2], y = h[i%2];
            menu[i] = paths(x,y,bit(b) | bit(x));
            if (!menu[i]) return; // the required physical middle is connected
            s[i] = __builtin_ctzll(menu[i]);
            t[i] = 63 - __builtin_clzll(menu[i]);
        }
        int m = min(s[0]+s[3], s[1]+s[2]), M = max(s[0]+s[3], s[1]+s[2]);
        int E = max(t[0]+t[3], t[1]+t[2]) - 2*m - 2;
        if (E < 1 || E > 6 || M > E+2) return;
        Mask a = paths(0,other,bit(b) | bit(0)), c = paths(p,q,bit(b) | bit(p));
        if (E == 2) {
            assert(n-1 == 6 && m == 3);
            for (Mask u : menu)
                assert(u == (bit(1) | interval(4,5)) || u == interval(2,5));
            assert(min(a,c) == interval(3,4) && max(a,c) == interval(2,4));
            Mask both = pairs(0,p,other,q,bit(0) | bit(b)) |
                        pairs(0,q,other,p,bit(0) | bit(b));
            assert(both == interval(3,4));
        } else if (E == 4) {
            assert((n-1 == 6 && m == 2) || (n-1 == 8 && m == 4));
            Mask req = bit(3) | bit(5);
            assert((a & c & req) == req);
        } else assert(E == 6 && n-1 == 8 && m == 3);
    }

    // Each vertex in A needs one incidence, or can receive the unique
    // as-yet-unplaced third port mark. No other site can support an ear.
    void visit(Mask A, int mark) {
        ++visits;
        peak = max(peak,n);
        if (!A) {
            if (kind == 2 || mark >= 0) completed(mark);
            return;
        }
        open = A;
        for (Mask j = A; j;) {
            int x = take(j);
            for (Mask a = A; a;) cap[x][take(a)] = b+1;
        }
        left(0, bit(0) | bit(b), 0);

        Mask cand[64] = {};
        int pick = -1, best = 100000;
        auto canMark = [&](int x) {
            return kind != 2 && mark < 0 && x && x != b && (kind != 4 || !(g[x] & bit(b)));
        };
        for (Mask i = A; i;) {
            int x = take(i), count = canMark(x);
            fill(forbid, forbid+n, 0);
            if (kind != 4 || x != b) cycles(x, bit(x) | (kind == 4 ? bit(b) : 0), 0);
            for (Mask j = A & ~bit(x); j;) {
                int y = take(j), bound = cap[x][y];
                assert(bound <= b); // at least one disjoint access pair exists
                Mask opts = bound <= 0 ? 0 : interval(1,bound) & ~forbid[y];
                if (g[x] & bit(y)) opts &= ~bit(1);
                if (kind == 4 && ((x == b && (y == 0 || y == mark)) ||
                    (y == b && (x == 0 || x == mark)))) opts &= ~bit(1);
                forbid[y] = opts;
                count += __builtin_popcountll(opts);
                if (count >= best) break;
            }
            if (!count) return;
            if (count < best) {
                best = count;
                pick = x;
                copy(forbid, forbid+n, cand);
            }
        }
        int x = pick;
        assert(x >= 0);
        if (canMark(x)) visit(A ^ bit(x), x);
        for (Mask j = A & ~bit(x); j;) {
            int y = take(j);
            while (cand[y]) {
                int len = take(cand[y]), old = n, cur = x;
                Mask next = A ^ bit(x) ^ bit(y);
                for (int i = 1; i < len; ++i) {
                    toggle(cur,n);
                    next |= bit(n);
                    cur = n++;
                }
                toggle(cur,y);
                visit(next,mark);
                toggle(cur,y);
                while (n > old) {
                    int v = --n;
                    toggle(v,v == old ? x : v-1);
                }
            }
        }
    }
    void run() {
        for (int x = 0; x < b; ++x) toggle(x,x+1);
        visit(bit(n)-1,-1);
    }
};

int main() {
    for (int k : {2,3,4}) {
        uint64_t visits = 0, full = 0;
        int peak = 0;
        for (int b = 2; b <= (k == 2 ? 18 : k == 3 ? 14 : 13); ++b) {
            Search test(k,b);
            test.run();
            visits += test.visits;
            full += test.full;
            peak = max(peak,test.peak);
        }
        cout << k << " ports, calls " << visits << ", full " << full << ", peak " << peak << endl;
    }
}
