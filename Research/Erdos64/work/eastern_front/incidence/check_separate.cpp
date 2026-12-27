// Resolving the simultaneous four- and eight-edge budgets at cost one.
// g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_separate.cpp -o /tmp/check_separate
#define EASTERN_NEAR
#define EASTERN_REFINED_LIBRARY
#include "check_equality.cpp"

namespace Separate {

// One direct path has seven cubic vertices and free ends. One leg has
// three cubic vertices, an owner contact at one end and a free contact
// at the other. Internally use vertex-disjoint packings of both.
// Rows use exact direct counts 0..2. An entry is zero for impossible,
// otherwise one plus the best leg count clipped to three. Columns:
// 0 unrestricted, 1..6 free path to a free mark at depths 0..5,
// 7..8 free path to an owner contact at depths 0..1.
struct Legs {
    array<array<int,9>,3> v{};
    bool weaker(const Legs& b) const {
        for (int i = 0; i < 3; ++i) for (int j = 0; j < 9; ++j)
            if (v[i][j] > b.v[i][j]) return false;
        return true;
    }
};

// Return false only when a disjoint packing already forces g >= 3.
bool combine(const Legs& a, const Legs& b, bool free, bool owner, Legs& dest) {
    auto add = [](int x, int y, int extra = 0) {
        return x && y ? min(4,x+y-1+extra) : 0;
    };
    for (int i = 0; i <= 2; ++i) for (int j = 0; j <= 2; ++j) {
        const auto& x = a.v[i];
        const auto& y = b.v[j];
        int h = i+j;
        int w = add(x[0],y[0]);
        if (!w) continue;
        if (h > 2) return false;
        auto& r = dest.v[h];

        // Nothing uses the new root.
        r[0] = max(r[0],w);
        if (free) r[1] = max(r[1],w);
        if (owner) r[7] = max(r[7],w);
        for (int k : {1,2,3,4,5,7})
            r[k+1] = max({r[k+1],add(x[k],y[0]),add(x[0],y[k])});

        // A new leg uses the root. Either the root is its middle
        // vertex or one of its ends.
        r[0] = max({r[0],add(x[1],y[7],1),add(x[7],y[1],1)});
        if (owner) r[0] = max({r[0],add(x[2],y[0],1),add(x[0],y[2],1)});
        if (free) r[0] = max({r[0],add(x[8],y[0],1),add(x[0],y[8],1)});

        // A new direct path uses the root.
        int path = free ? max(add(x[6],y[0]),add(x[0],y[6])) : 0;
        for (int k = 1; k <= 5; ++k) path = max(path,add(x[k],y[6-k]));
        if (path) {
            if (h >= 2) return false;
            dest.v[h+1][0] = max(dest.v[h+1][0],path);
        }
    }
    // Two directs plus two legs, or one direct plus three legs.
    return dest.v[2][0] < 3 && dest.v[1][0] < 4;
}

struct Sig {
    int dual = 0, blanks = 0;
    // Exposed free marks at depth 0 or 1 for disjoint free triples.
    int exposed = 0;
    // W_0 - m_F. Here -1 means that no further test on the difference
    // is needed, as it reached at least three in a descendant.
    int diff = 0;
    auto operator<=>(const Sig&) const = default;
};

Sig packet(const Sig& a, const Sig& b, bool free, int gain, int blanks, int dual) {
    if (a.diff < 0 || b.diff < 0) return {dual,blanks,0,-1};
    int both = a.exposed | b.exposed;
    bool triple = ((a.exposed & 1) && (b.exposed & 1)) || (free && (both & 2));
    int diff = a.diff+b.diff+gain-triple;
    if (diff < 0) throw logic_error("negative packing difference");
    if (diff >= 3) return {dual,blanks,0,-1};
    int exposed = triple ? 0 : (((both<<1) | free) & 3);
    return {dual,blanks,exposed,diff};
}

struct Row {
    int contacts = 0;  // depths 0..5 of owner-only and designated dual marks
    Legs legs;
    bool covers(const Row& x) const {
        return !(contacts & ~x.contacts) && legs.weaker(x.legs);
    }
};

struct Test {
    const Grammar& g;
    set<int> used;
    vector<map<Sig,vector<Row>>> tab;
    long long checks = 0;
    bool changed = false;
    Row empty;

    explicit Test(const Grammar& gram) : g(gram), tab(g.edges.size()) {
        static_assert(lim == 3);
        for (int i : g.roots[2]) g.visit(i,used);
        empty.legs.v[0][0] = 1;
        tab[0][{}].push_back(empty);
    }

    void record(int i, Sig s, const Row& r, bool verify) {
        if (verify) ++checks;
        auto& rows = tab[i][s];
        for (const auto& e : rows) if (e.covers(r)) return;
        if (verify) throw logic_error("missing covering row");
        erase_if(rows, [&r](const Row& e) { return r.covers(e); });
        rows.push_back(r);
        changed = true;
    }

    void pass(bool verify) {
        changed = false;
        const auto old = tab;
        for (int i : used) for (auto [t,x,y] : g.edges[i]) {
            bool free = t == freeMark;
            for (const auto& [a,L] : old[x]) for (const auto& [b,R] : old[y]) {
                int blanks = a.blanks+b.blanks+(t == zero || t == hole);
                if (blanks > 13 || a.dual+b.dual > 1) continue;
                for (int extra = 0; extra <= 1; ++extra) {
                    if (extra && (!free || x)) continue;
                    int dual = a.dual+b.dual+extra;
                    if (dual > 1) continue;
                    bool owner = t == ownerOnly || extra;
                    auto s = packet(a,b,free,g.keys[i/step].pack.gain,blanks,dual);
                    for (const auto& l : L) for (const auto& r : R) {
                        if ((l.contacts & r.contacts & 1) || across6(l.contacts,r.contacts))
                            continue;
                        int contacts = l.contacts | r.contacts;
                        if (owner && (contacts & 34)) continue;
                        Row row;
                        row.contacts = ((contacts<<1) | owner) & 63;
                        if (!combine(l.legs,r.legs,free,owner,row.legs)) continue;
                        record(i,s,row,verify);
                    }
                }
            }
        }
    }

    void certify() {
        do { pass(false); } while (changed);
        pass(true);
        size_t rows = 0, transitions = 0, roots = 0;
        for (int i : used) {
            transitions += g.edges[i].size();
            for (const auto& [s,v] : tab[i]) rows += v.size();
        }
        for (int i : g.roots[2]) for (const auto& [s,v] : tab[i]) {
            if (s.dual != 1) continue;
            const auto& p = g.keys[i/step].pack;
            Packing root;
            if (!g.physical(freeMark,p,{},root)) throw logic_error("missing root");
            int diff = packet(s,{},true,root.gain,s.blanks,2).diff;
            if (diff >= 0 && diff < 2) continue;
            for (const auto& r : v) {
                if (r.contacts & 34) continue;
                Legs finalLegs;
                if (combine(r.legs,empty.legs,true,true,finalLegs)) ++roots;
            }
        }
        cout << "deficit " << lim << ", first states " << used.size()
             << ", transitions " << transitions << '\n';
        cout << "refined rows " << rows << ", transition checks " << checks
             << ", surviving roots through 13 blanks " << roots << '\n';
        if (roots) throw logic_error("surviving root");
    }
};

} // namespace Separate

int main() {
    Grammar grammar;
    Separate::Test(grammar).certify();
}
