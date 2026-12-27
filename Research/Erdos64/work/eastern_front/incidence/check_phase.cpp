// Inductive certificate for PhaseTree.md. No input or external graph library.
// g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_phase.cpp -o /tmp/check_phase
#include <algorithm>
#include <array>
#include <compare>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

using namespace std;

enum Color { zero, hole, freeMark, ownerOnly };

// Physical packing data, independent of the chosen positive-arm assignments.
struct Packing {
    int f = 0, o = 0;     // exposed free / owner-only marks at distances 0..5
    int marked = 0, gain = 0, star = 0, ext = 0;
    int owners = 0, blanks = 0;  // only used in the two-contact run
    auto operator<=>(const Packing&) const = default;
};

struct Key {
    Packing pack;
    int kind = 0;  // 0 = true zero. 1,2,3 = site count mod 3, using 3 for residue 0.
    int down = 0;  // a zero below receives the piece extending to the parent
    auto operator<=>(const Key&) const = default;
};

struct Arm {
    Packing pack;
    int up = 0;    // receive an offer at the parent zero
    auto operator<=>(const Arm&) const = default;
};

bool across6(int a, int b) {
    for (int i = 0; i <= 4; ++i)
        if ((a & (1 << i)) && (b & (1 << (4-i)))) return true;
    return false;
}

struct Run {
    bool restricted;
    map<Key,int> bound;
    long long siteChecks = 0, zeroChecks = 0;
    int siteRoot = -10000, zeroRoot = -10000, dualRoot = -10000, manyRoot = -10000;
    int armsChecked = 0;
    bool changed = false;
    explicit Run(bool fewOwners) : restricted(fewOwners) {}

    // Exactly the tree-packing recurrence of VirtualZeros and DualRoot.
    bool physical(Color t, const Packing& a, const Packing& b, Packing& s) const {
        bool marked = t == freeMark || t == ownerOnly;
        s.owners = restricted ? a.owners + b.owners + (t == ownerOnly) : 0;
        if (s.owners > 2) return false;
        s.blanks = restricted ? min(5, a.blanks + b.blanks + !marked) : 0;
        int F = a.f | b.f, O = a.o | b.o;
        if (((a.o & 1) && (b.o & 1)) || across6(a.o,b.o) ||
            (t == ownerOnly && (O & 34))) return false;
        bool triple = (((a.o | a.f) & 1) && ((b.o | b.f) & 1)) ||
            (marked && ((F | O) & 2));
        bool seven = across6(a.f,b.f) || (t == freeMark && (F & 32));
        s.marked = marked;
        s.gain = triple || seven || (marked && (a.star || b.star));
        s.star = !marked && a.marked && b.marked && s.gain + a.gain + b.gain == 1;
        s.f = s.gain ? 0 : (((F << 1) | (t == freeMark)) & 63);
        s.o = s.gain ? 0 : (((O << 1) | (t == ownerOnly)) & 63);
        s.ext = 0;
        if (a.marked) s.ext = max(s.ext, 2 - s.gain - a.gain);
        if (b.marked) s.ext = max(s.ext, 2 - s.gain - b.gain);
        if (a.marked && b.marked) s.ext = max(s.ext, 3 - s.gain - a.gain - b.gain);
        return true;
    }

    void record(const Key& k, int v, bool verify) {
        if (v > 1000 || v < -10000) throw logic_error("score out of range");
        auto pos = bound.find(k);
        if (verify) {
            if (pos == bound.end() || v > pos->second)
                throw logic_error("transition not certified");
            return;
        }
        if (pos == bound.end() || v > pos->second) {
            bound[k] = v;
            changed = true;
        }
    }

    // A site has at most one child. A segment is closed only when it
    // reaches an actual zero or the final root.
    void site(const Key& child, int value, bool verify) {
        int r = child.kind % 3 + 1;
        for (Color t : {hole,freeMark,ownerOnly}) {
            Packing s;
            if (!physical(t,child.pack,{},s)) continue;
            int v = value + (s.marked ? 8 : -13) - 24*s.gain;
            record({s,r,child.down}, v, verify);
            if (!verify) continue;
            ++siteChecks;
            // At the final root this segment has no zero above it.
            if (child.down != (r != 3)) continue;
            v -= 10*(r == 1);
            siteRoot = max(siteRoot, v);
            if (s.blanks == 5) manyRoot = max(manyRoot, v);
            if (t == freeMark && !(child.pack.o & 34)) {
                int improved = max(child.pack.ext, (child.pack.f & 32) ? 1 : 0);
                dualRoot = max(dualRoot, v - 24*(improved - s.gain));
            }
        }
    }

    // When the parent is a true zero, only its child's physical state
    // and the number (0 or 1) of upward offers affect the combination.
    // Compress by taking the largest bound for each such pair.
    void pass(bool verify) {
        changed = false;
        auto old = bound;
        map<Arm,int> arms;
        site({}, 0, verify);
        for (const auto& [k,v] : old) {
            site(k, v, verify);
            // An incoming offer cannot be claimed below a direct zero
            // edge or on a closed segment of residue zero.
            bool positive = k.kind == 1 || k.kind == 2;
            if (k.down && !positive) continue;
            Arm arm{k.pack, positive && !k.down};
            int adjusted = v - 10*(k.kind == 1);
            auto [pos,inserted] = arms.emplace(arm, adjusted);
            if (!inserted) pos->second = max(pos->second, adjusted);
        }
        // Entry zero is the absent child.
        vector<pair<Arm,int>> rows{{{},0}};
        rows.insert(rows.end(), arms.begin(), arms.end());
        if (verify) armsChecked = int(arms.size());
        for (size_t i = 0; i < rows.size(); ++i) {
            const auto& [a,L] = rows[i];
            for (size_t j = 0; j <= i; ++j) {
                const auto& [b,R] = rows[j];
                Packing s;
                if (!physical(zero,a.pack,b.pack,s)) continue;
                for (int down = 0; down <= 1; ++down) {
                    int hits = a.up + b.up + down;
                    int loss = hits == 0 ? 2 : hits-1;
                    int v = L + R - 13 - 24*s.gain - 10*loss;
                    record({s,0,down}, v, verify);
                    if (!verify) continue;
                    ++zeroChecks;
                    // Choose a leaf as final root, with no incoming offer.
                    if (down == 0 && j == 0) {
                        zeroRoot = max(zeroRoot, v);
                        if (s.blanks == 5) manyRoot = max(manyRoot, v);
                    }
                }
            }
        }
    }

    void certify() {
        do { pass(false); } while (changed);
        // Independent closure pass on the complete table.
        pass(true);
        if (max(siteRoot,zeroRoot) > (restricted ? 12 : 18) ||
            dualRoot > (restricted ? 9 : 15) || (restricted && manyRoot > -3))
            throw logic_error("root inequality violated");
        cout << (restricted ? "at most two owner-only marks" : "unrestricted") << '\n';
        cout << "states " << bound.size() << ", nonempty arm states " << armsChecked << '\n';
        cout << "site transitions " << siteChecks << ", zero transitions " << zeroChecks << '\n';
        cout << "site root " << siteRoot << ", zero root " << zeroRoot
             << ", dual leaf " << dualRoot << '\n';
        if (restricted) cout << "at least five blank vertices " << manyRoot << '\n';
    }
};

#ifndef EASTERN_PHASE_LIBRARY
int main() {
    Run(false).certify();
    Run(true).certify();
}
#endif

