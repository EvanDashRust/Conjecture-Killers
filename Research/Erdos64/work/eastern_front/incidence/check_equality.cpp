// Finite induction for mixed singles at and immediately below the bound of PhaseTree.md.
// g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_equality.cpp -o /tmp/check_equality
#define EASTERN_PHASE_LIBRARY
#include "check_phase.cpp"
#include <set>

struct Edge {
    Color t;
    int i, j;
};

struct Rows {
    int best = 0;
    vector<int> ids;
};

// The first table's index i becomes i*step+loss, recording an exact
// deficit below its bound. State 0 is the empty child with loss zero.
#if defined(EASTERN_ACYCLIC)
constexpr int lim = 3*EASTERN_ACYCLIC;
static_assert(lim == 9 || lim == 12 || lim == 15);
constexpr int cap = lim == 9 ? 20 : lim == 12 ? 27 : 26;
constexpr int pathLimit = lim == 12 ? 5 : 4;
#elif defined(EASTERN_THIRD)
constexpr int lim = 9, cap = 20;
#elif defined(EASTERN_PROMOTION)
constexpr int lim = 6, cap = 13;
#elif defined(EASTERN_NEAR)
constexpr int lim = 3, cap = 23;
#else
constexpr int lim = 0, cap = 7;
#endif
constexpr int step = lim+1;
struct Grammar : Run {
    vector<Key> keys{{}};
    vector<int> score{0};
    map<Key,int> id;
    vector<vector<Edge>> edges;
    vector<int> roots[3]; // indexed by d = 1 or 2

    Grammar() : Run(false) {
        certify();
        if (siteRoot != 18 || dualRoot != 15) throw logic_error("wrong starting bounds");
        for (const auto& [k,v] : bound) {
            id[k] = int(keys.size());
            keys.push_back(k);
            score.push_back(v);
        }
        edges.resize(keys.size()*step);
        map<Arm,Rows> arms;
        for (int i = 0; i < int(keys.size()); ++i) {
            const auto& k = keys[i];
            int r = k.kind % 3 + 1;
            for (Color t : {hole,freeMark,ownerOnly}) {
                Packing s;
                if (!physical(t,k.pack,{},s)) continue;
                int v = score[i] + (s.marked ? 8 : -13) - 24*s.gain;
                int dest = id.at({s,r,k.down});
                if (v > score[dest]) throw logic_error("site upper bound");
                for (int a = 0; a <= (i ? lim : 0) && score[dest]-v+a <= lim; ++a)
                    edges[dest*step+score[dest]-v+a].push_back({t,i*step+a,0});
                // Final roots are dual leaves.
                if (t != freeMark || k.down != (r != 3) || (k.pack.o & 34)) continue;
                v -= 10*(r == 1);
                if (v >= siteRoot-lim) roots[2].push_back(i*step+v-siteRoot+lim);
                int extra = max(k.pack.ext, (k.pack.f & 32) ? 1 : 0);
                v -= 24*(extra-s.gain);
                if (v >= dualRoot-lim) roots[1].push_back(i*step+v-dualRoot+lim);
            }
            if (i == 0) continue;
            bool positive = k.kind == 1 || k.kind == 2;
            if (k.down && !positive) continue;
            Arm arm{k.pack,positive && !k.down};
            int v = score[i] - 10*(k.kind == 1);
            auto& row = arms[arm];
            if (row.ids.empty() || v > row.best) row.best = v;
            row.ids.push_back(i);
        }
        vector<pair<Arm,Rows>> rows{{{},{0,{0}}}};
        rows.insert(rows.end(),arms.begin(),arms.end());
        for (size_t i = 0; i < rows.size(); ++i) {
            const auto& [a,L] = rows[i];
            for (size_t j = 0; j <= i; ++j) {
                const auto& [b,R] = rows[j];
                Packing s;
                if (!physical(zero,a.pack,b.pack,s)) continue;
                for (int down = 0; down <= 1; ++down) {
                    int hits = a.up + b.up + down;
                    int v = L.best + R.best - 13 - 24*s.gain - 10*(hits ? hits-1 : 2);
                    int dest = id.at({s,0,down});
                    if (v > score[dest]) throw logic_error("zero upper bound");
                    if (v < score[dest]-lim) continue;
                    for (int x : L.ids) for (int y : R.ids) {
                        // Even suboptimal rows are included at their exact
                        // cost before the two child deficits are added.
                        int l = score[x] - 10*(keys[x].kind == 1);
                        int r = score[y] - 10*(keys[y].kind == 1);
                        int slack = score[dest] - v + L.best + R.best - l - r;
                        if (slack < 0) throw logic_error("arm upper bound");
                        for (int cx = 0; cx <= (x ? lim : 0) && slack+cx <= lim; ++cx)
                            for (int cy = 0; cy <= (y ? lim : 0) && slack+cx+cy <= lim; ++cy)
                                edges[dest*step+slack+cx+cy].push_back({zero,x*step+cx,y*step+cy});
                    }
                }
            }
        }
    }

    void visit(int x, set<int>& used) const {
        if (!used.insert(x).second) return;
        for (auto e : edges[x]) {
            visit(e.i,used);
            visit(e.j,used);
        }
    }
};

// For seven-vertex paths, all marked ends are eligible.
// "dual" counts the other designated dual leaf, excluding the final root.
struct Signature {
    int dual = 0, blanks = 0, exposed = 0;
    auto operator<=>(const Signature&) const = default;
};

struct Record {
    int owners = 0; // depths 0..13 of owner-only and designated dual contacts
    int value = 0;  // A - 8p, with p the maximum disjoint seven-path count
    bool dominates(Record x) const {
        return !(owners & ~x.owners) && value >= x.value;
    }
};

using Table = vector<map<Signature,vector<Record>>>;

struct Refine {
    const Grammar& g;
    int d;
    set<int> used;
    Table tab;
    array<int,1<<14> forbidden{};
    long long checks = 0;
    bool changed = false;
    static constexpr int below = (1<<1) | (1<<5) | (1<<13);

    Refine(const Grammar& gram, int count) : g(gram), d(count), tab(g.edges.size()) {
        for (int x : g.roots[d]) g.visit(x,used);
        for (int m = 0; m < (1<<14); ++m)
            for (int sum : {0,4,12}) for (int j = 0; j <= sum; ++j)
                if (m & (1<<j)) forbidden[m] |= 1<<(sum-j);
        tab[0][{}].push_back({});
    }

    void store(int i, Signature s, Record r, bool verify) {
        if (r.value < -10000 || r.value > 10000) throw logic_error("score out of range");
        if (verify) ++checks;
        auto& entries = tab[i][s];
        for (const auto& e : entries) if (e.dominates(r)) return;
        if (verify) throw logic_error("missing upper bound");
        erase_if(entries, [r](Record x) { return r.dominates(x); });
        entries.push_back(r);
        changed = true;
    }

    void pass(bool verify) {
        changed = false;
        const auto old = tab;
        for (int i : used) for (auto [t,x,y] : g.edges[i]) {
#ifdef EASTERN_THIRD
            // The cost-three test is only for k=0, C=2. No closed
            // piece of residue one, and exactly one offer per zero.
            if (t == zero) {
                const auto& l = g.keys[x/step];
                const auto& r = g.keys[y/step];
                if (l.kind == 1 || r.kind == 1) continue;
                int hits = (l.kind == 2 && !l.down) + (r.kind == 2 && !r.down)
                          + g.keys[i/step].down;
                if (hits != 1) continue;
            }
#endif
            bool marked = t == freeMark || t == ownerOnly;
#ifdef EASTERN_ACYCLIC
            // At rank zero, each true zero has two children when rooted at a dual leaf.
            if (t == zero && !y) continue;
#endif
            for (const auto& [a,L] : old[x]) for (const auto& [b,R] : old[y]) {
                if (a.dual + b.dual >= d) continue;
                bool gain = across6(a.exposed,b.exposed) ||
                    (marked && ((a.exposed | b.exposed) & 32));
                int exposed = gain ? 0 : ((((a.exposed | b.exposed)<<1) | marked) & 63);
                int blanks = min(cap,a.blanks + b.blanks + !marked);
#ifdef EASTERN_THIRD
                if (blanks > 17+d) continue;
#elif defined(EASTERN_ACYCLIC)
                if (blanks == cap) continue;
#endif
                for (auto l : L) for (auto r : R) {
                    if (forbidden[l.owners] & r.owners) continue;
                    int contacts = l.owners | r.owners;
                    int value = l.value + r.value + !marked - 8*gain;
#ifdef EASTERN_THIRD
                    if (value < blanks - 8*(4+d)) continue;
#elif defined(EASTERN_ACYCLIC)
                    if (value < blanks - 8*pathLimit) continue;
#endif
                    for (int extra = 0; extra <= 1; ++extra) {
                        if (extra && (t != freeMark || x)) continue;
                        int count = a.dual + b.dual + extra;
                        if (count >= d) continue;
                        bool owner = t == ownerOnly || extra;
                        if (owner && (contacts & below)) continue;
                        int mask = ((contacts<<1) | owner) & ((1<<14)-1);
                        store(i,{count,blanks,exposed},{mask,value},verify);
                    }
                }
            }
        }
    }

    void certifyRefinement() {
        do { pass(false); } while (changed);
        pass(true);
        size_t rows = 0, transitions = 0;
        for (int i : used) {
            transitions += g.edges[i].size();
            for (const auto& [s,v] : tab[i]) rows += v.size();
        }
        cout << "d=" << d << ", root choices " << g.roots[d].size()
             << ", reachable states " << used.size()
             << ", transitions " << transitions << '\n';
        cout << "refined rows " << rows << ", transition checks " << checks << '\n';
        array<int,cap+1> best;
        best.fill(-100000);
        for (int i : g.roots[d]) for (const auto& [s,v] : tab[i]) {
            if (s.dual != d-1) continue;
#ifdef EASTERN_THIRD
            if (g.keys[i/step].kind % 3 == 0) continue; // root would close residue one
#endif
            for (auto r : v) {
                if (r.owners & below) continue;
                int score = r.value - 8*bool(s.exposed & 32);
                best[s.blanks] = max(best[s.blanks],score);
            }
        }
        cout << "upper bounds on A-8p at A=0,1,...," << cap-1 << ",>=" << cap << ':';
        for (int v : best)
            if (v == -100000) cout << " absent"; else cout << ' ' << v;
        cout << '\n';
        for (int a = 0; a <= cap; ++a) {
            if (lim == 0) {
                if (d == 1 && best[a] != -100000) throw logic_error("one dual survives");
                if (d == 2 && a != 6 && best[a] >= -26)
                    throw logic_error("unexpected blank count at two duals");
            } else if (lim == 3) {
                if (d == 1 && best[a] >= -20 && !(a == 12 && best[a] <= -20))
                    throw logic_error("unexpected case at one dual");
                if (d == 2 && best[a] >= -27 && !(a == 5 || (a == 13 && best[a] <= -19) ||
                                                  (a == 21 && best[a] <= -27)))
                    throw logic_error("unexpected case at two duals");
#ifdef EASTERN_ACYCLIC
            } else if (lim == 9 && (a == 13+d || a == 15+d) && best[a] >= a-32) {
                throw logic_error("need five paths at cost three");
            } else if (lim == 12 && (a == 24 || a == 26) && best[a] >= a-40) {
                throw logic_error("need six paths at cost four");
            } else if (lim == 12 && a == 18 && best[a] > a-32) {
                throw logic_error("need four paths at eighteen blanks");
            } else if (lim == 15 && a == 25 && best[a] >= a-32) {
                throw logic_error("need five paths at cost five");
#else
            } else if (lim == 9 && a == 17+d && best[a] > a-32) {
                throw logic_error("fewer than four marked seven-paths");
#endif
            }
        }
    }
};

#ifndef EASTERN_REFINED_LIBRARY
int main() {
    Grammar grammar;
#if !defined(EASTERN_ACYCLIC) || EASTERN_ACYCLIC == 3
    Refine(grammar,1).certifyRefinement();
#endif
    Refine(grammar,2).certifyRefinement();
}
#endif
