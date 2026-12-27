// Finite inductive certificates for VirtualZeros.md and DualRoot.md.
// Compile with g++ -std=c++20 -O3 check_virtual.cpp -o /tmp/check_virtual
// Pass --dual for DualRoot.md. No external graph library or randomization.
#include <algorithm>
#include <array>
#include <compare>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;

enum Color { blank, freeMark, ownerOnly };

struct State {
    int f, o;                 // distances 0..5 to exposed free or owner-only marks
    int marked, gain, star;   // root marked, gain over children, parent may complete a star
    int owners, unmarked;     // exact up to mode-specific caps
    int ext;                  // ordinary packet gain for an extra dual root
    auto operator<=>(const State&) const = default;
};

struct Entry { State state; int bound; };

bool cross(int x, int y) {  // distance 6 across child subtrees
    for (int j = 0; j <= 4; ++j)
        if ((x & (1 << j)) && (y & (1 << (4 - j)))) return true;
    return false;
}

struct Certificate {
    bool atMostTwo, dual;
    // Entry zero denotes an absent child. It has no exposed vertices.
    vector<Entry> table{{{},0}};
    map<State, int> index;
    long long checks = 0;

    Certificate(bool restricted, bool extraRoot) : atMostTwo(restricted), dual(extraRoot) {}

    bool combine(Color t, int i, int j, bool verify) {
        auto [a,L] = table.at(i);
        auto [b,R] = table.at(j);
        if (t != blank && j != 0) throw logic_error("degree at a marked vertex");
        int owners = atMostTwo ? a.owners + b.owners + (t == ownerOnly) : 0;
        if (owners > 2) return false;
        int unmarked = min(atMostTwo ? 5 : 1,
                           a.unmarked + b.unmarked + (t == blank));
        int F = a.f | b.f, O = a.o | b.o;
        // Two owner-only endpoints at distance 2 or 6 are forbidden.
        if (((a.o & 1) && (b.o & 1)) || cross(a.o,b.o) ||
            (t == ownerOnly && (O & ((1 << 1) | (1 << 5))))) return false;

        bool triple = (((a.o | a.f) & 1) && ((b.o | b.f) & 1))
            || (t != blank && ((F | O) & (1 << 1)));
        bool longPath = cross(a.f,b.f) || (t == freeMark && (F & (1 << 5)));
        bool upgrade = t != blank && (a.star || b.star);
        int gain = triple || longPath || upgrade;
        int star = t == blank && a.marked && b.marked && gain + a.gain + b.gain == 1;
        int exposedF = gain ? 0 : (((F << 1) | (t == freeMark)) & 63);
        int exposedO = gain ? 0 : (((O << 1) | (t == ownerOnly)) & 63);
        int ext = 0;
        if (dual) {
            if (a.marked) ext = max(ext, 2 - gain - a.gain);
            if (b.marked) ext = max(ext, 2 - gain - b.gain);
            if (a.marked && b.marked)
                ext = max(ext, 3 - gain - a.gain - b.gain);
        }
        State state{exposedF, exposedO, t != blank, gain, star, owners, unmarked, ext};

        // The final root is chosen at a leaf. Two children always imply
        // three incident tree edges, hence a true zero and the extra cost 3.
        int score = L + R - (j ? 3 : 0);
        if (dual) score += (t == blank ? -108 : 66) - 198 * gain;
        else score += (t == blank ? -82 : 50) - 150 * gain;
        auto it = index.find(state);
        if (verify) {
            ++checks;
            if (it == index.end() || table.at(it->second).bound < score)
                throw logic_error("certificate fails at a transition");
            return false;
        }
        if (score > 132 || score < -10000) throw logic_error("score outside checked range");
        if (it == index.end()) {
            index[state] = int(table.size());
            table.push_back({state,score});
            return true;
        }
        int &bound = table.at(it->second).bound;
        if (bound >= score) return false;
        bound = score;
        return true;
    }

    bool pass(bool verify) {
        bool changed = false;
        int n = int(table.size());
        for (int i = 0; i < n; ++i) {
            changed |= combine(freeMark,i,0,verify);
            changed |= combine(ownerOnly,i,0,verify);
            for (int j = 0; j <= i; ++j) changed |= combine(blank,i,j,verify);
        }
        return changed;
    }

    void run() {
        while (pass(false)) {}
        pass(true);
        array<int,6> best;
        best.fill(-10000);
        int dualBest = -10000;
        for (const auto &[s,idx] : index) {
            int val = table.at(idx).bound;
            best.at(s.unmarked) = max(best.at(s.unmarked), val);
            if (!s.unmarked) continue;
            int target = !atMostTwo ? 96 : s.unmarked == 5 ? 28 : 66;
            if (dual) {
                target = !atMostTwo ? 132 : s.unmarked == 5 ? 42 : 90;
                // Attach a dual leaf at distance one from the subtree root.
                if (!(s.o & ((1 << 1) | (1 << 5)))) {
                    int extra = max(s.ext, (s.f & (1 << 5)) ? 1 : 0);
                    dualBest = max(dualBest, val + 66 - 198 * extra);
                }
            }
            if (val > target) throw logic_error("root bound violated");
        }
        cout << (atMostTwo ? "at most two owner-only marks" : "unrestricted") << '\n';
        cout << "states " << index.size() << ", transitions checked " << checks << '\n';
        cout << "maxima by capped count of unmarked vertices";
        for (int i = 0; i <= (atMostTwo ? 5 : 1); ++i) cout << ' ' << best.at(i);
        cout << '\n';
        if (dual) {
            if (dualBest > 84) throw logic_error("dual leaf bound violated");
            cout << "dual leaf upper bound " << dualBest << '\n';
        }
    }
};

int main(int argc, char **argv) {
    if (argc > 2 || (argc == 2 && string(argv[1]) != "--dual")) return 2;
    Certificate(false, argc == 2).run();
    Certificate(true, argc == 2).run();
}

