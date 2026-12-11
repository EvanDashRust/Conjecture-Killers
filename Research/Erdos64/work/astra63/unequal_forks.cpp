// Necessary transit menus for unequal fork trees. See unequal_forks.md.
#ifdef NDEBUG
#error Compile with assertions enabled
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Mask = unsigned __int128;
static Mask bit(int i) {
    assert(i >= 0 && i < 128);
    return Mask{1} << i;
}
static int weight(Mask x) {
    return __builtin_popcountll(uint64_t(x)) + __builtin_popcountll(uint64_t(x >> 64));
}

struct Row { Mask menu, bad, lifted; int size; };
struct Test {
    int lo, hi;
    bool scaled;
    int left(int depth) const { return max(0, lo - 3 * depth); }
    int right(int depth) const { return hi - 4 * depth; }

    // The bit at i denotes the length left(depth)+i.
    vector<Mask> sources(int depth) const {
        vector<Mask> out;
        const int l = left(depth), r = right(depth);
        for (int a = l; a <= r; ++a) for (int b = a; b <= r; ++b) {
            int delta = b - 2*a;
            if (!scaled && (a < 2 || b < 19 || delta < 3)) continue;
            int x = max(0, 5*a - 2*b - (scaled ? 12 : 6));
            if (a + 3*x > b) continue;
            Mask m = 0;
            for (int j = 0; j <= x; ++j) m |= bit(a + 3*j - l) | bit(b - j - l);
            if (scaled) {
                out.push_back(m);
                continue;
            }
            if (delta <= 6 && (delta <= 4 || b < 3*a - 4))
                m |= bit(a + 1 - l) | bit(b - 1 - l);
            if (a == 14 && b == 32) m |= bit(a + 4 - l);
            if (((a == 32 || a == 33) && b == 80) || (a == 35 && b == 84)
                || (a == 16 && (b == 39 || b == 40))) {
                out.push_back(m | bit(a + 3 - l) | bit(b - 1 - l));
                if (a != 35) out.push_back(m | bit(a + 1 - l) | bit(b - 1 - l));
            } else if ((a == 8 && b == 24) || (a == 14 && b == 35) || (a == 11 && b == 28)) {
                for (int t = a; t <= b-2; ++t) out.push_back(m | bit(t-l) | bit(t+2-l));
            } else out.push_back(m);
        }
        return out;
    }
    Row encode(Mask m, int depth) const {
        const int l = left(depth), r = right(depth);
        assert(m && (m >> (r - l + 1)) == 0);
        Mask bad = 0;
        for (int i = 0; i <= r - l; ++i) if (m & bit(i))
            for (int t = scaled ? 6 : 5; t <= 6; ++t)
                for (int p = 4; p <= 2*r + 6; p *= 2) {
                    int j = p - t - 2*l - i;
                    if (0 <= j && j <= r - l) bad |= bit(j);
                }
        int shift = l + 3 - left(depth - 1);
        assert(0 <= shift && shift <= 3 && r - l + shift + 1 < 128);
        return {m, bad, (m | (m << 1)) << shift, weight(m)};
    }
    vector<Row> next(const vector<Row> &children, int depth) const {
        auto cand = sources(depth);
        vector<Row> mixed;
        for (auto c : children)
            if (c.menu & c.bad) mixed.push_back(c);
            else cand.push_back(c.lifted); // self-compatible union dominates all larger unions
        for (size_t i = 0; i < mixed.size(); ++i)
            for (size_t j = 0; j < i; ++j)
                if (!(mixed[i].menu & mixed[j].bad))
                    cand.push_back(mixed[i].lifted | mixed[j].lifted);
        sort(cand.begin(), cand.end(), [](Mask a, Mask b) {
            return weight(a) == weight(b) ? a < b : weight(a) < weight(b);
        });
        cand.erase(unique(cand.begin(), cand.end()), cand.end());
        vector<Row> out;
        for (Mask m : cand) {
            bool keep = true;
            for (const auto &s : out) {
                if (s.size == weight(m)) break;
                if ((m & s.menu) == s.menu) { keep = false; break; }
            }
            if (keep) out.push_back(encode(m, depth));
        }
        return out;
    }

    // Independent small check. Absolute lengths, all child pairs and all pair sums,
    // no reflected forbidden masks or cardinality sorting. Shares only leaf rules.
    vector<Mask> plain(const vector<Mask> &old, int depth) const {
        vector<Mask> cand;
        for (auto m : sources(depth)) cand.push_back(m << left(depth));
        for (auto p : old) for (auto q : old) {
            bool good = true;
            for (int i = 0; i <= hi && good; ++i) if (p & bit(i))
                for (int j = 0; j <= hi; ++j) if (q & bit(j))
                    for (int t = scaled ? 6 : 5; t <= 6; ++t) {
                        int sum = i + j + t;
                        if (!(sum & (sum - 1))) good = false;
                    }
            if (good) cand.push_back(((p | q) << 3) | ((p | q) << 4));
        }
        vector<Mask> out;
        for (auto m : cand) {
            if (any_of(out.begin(), out.end(), [m](Mask n) { return (m & n) == n; })) continue;
            out.erase(remove_if(out.begin(), out.end(), [m](Mask n) { return (m & n) == m; }), out.end());
            out.push_back(m);
        }
        sort(out.begin(), out.end());
        return out;
    }
    size_t run(bool check = false) const {
        vector<Row> rows;
        vector<Mask> exact;
        for (int h = hi/4; h >= 0; --h) {
            rows = next(rows, h);
            if (check) {
                exact = plain(exact, h);
                vector<Mask> got;
                for (const auto &s : rows) got.push_back(s.menu << left(h));
                sort(got.begin(), got.end());
                assert(got == exact);
            }
        }
        return rows.size();
    }
};
int main() {
    int nonempty = 0;
    for (int d = 1; d <= 20; ++d)
        for (bool scaled : {false, true}) nonempty += (Test{d, 2*d, scaled}.run(true) != 0);
    cout << "40 small comparisons, nonempty " << nonempty << '\n';
    for (int d = 1; d <= 114; ++d) assert((Test{d, 2*d, false}.run() == 0));
    cout << "114 ordinary windows empty\n";
    for (int d = 58; d <= 115; ++d) if (d != 113)
        assert((Test{d, 2*d, true}.run() == 0));
    cout << "57 scaled windows empty\n";
    assert((Test{111, 223, true}.run() == 0));
    cout << "shifted window [111,223] empty\n";
}
