// An independent longest-path search. Replay commands and counts are in
// short_independent.txt. Uses only C++20 and the standard library.
//
// Theorem certified by a completed default run. Let H be finite and simple,
// without squares or octagons. Let s,t be distinct nonadjacent vertices
// such that H+st is 3-connected. Write d,b for the shortest and longest
// lengths of simple s-t paths in H, in edges. Then b >= 11. If b <= 2d,
// then b >= 19 and d >= 10. No upper degree bound is used.
//
// Proof of the search reduction.
//
// For a row (lo,b), suppose such H exists with d >= lo and longest length b.
// Start its physical subgraph G at a longest s-t path, vertices 0,...,b.
// The edge st is virtual throughout. G+st starts as a cycle. It remains
// 2-connected after adding a chord or a tripod with three distinct old
// feet, one new center, and internally disjoint positive-length arms using
// only new vertices. Indeed, after deleting one old vertex the remainder
// of the tripod is attached to the surviving old graph, and deleting one
// new vertex leaves every new component attached to at least one foot.
//
// A deficient vertex lacks an incidence needed for the minimum degree
// three of H+st. At ANY such vertex v choose a missing edge of H. If its
// other end is old this is a chord. Otherwise the component of H-V(G)
// there has at least three distinct neighbors in G. Deleting at most two
// contacts would disconnect H+st since G already has at least three
// vertices. Keep the missing edge and one contact edge to each of two
// further old vertices. A tree in the component joining the three inside
// ends, with these three edges attached and unnecessary branches trimmed,
// is a tripod. Coincident inside ends cause no problem.
//
// For any two old feet u,v, their path through the new center is an ear.
// In G+st with that ear added there is a simple cycle through st and a
// chosen ear edge, by 2-connectivity (subdivide both edges and use Menger).
// The cycle contains the whole ear. Deleting st gives a physical s-t path,
// so the ear length is at most b. Apply this separately to each of the
// three pairs of feet. Any simple cycle or terminal path using new edges
// uses exactly one such ear, since every passage through the new tree
// traverses the center. Thus testing all three pair lengths suffices.
//
// At each node we choose one deficient vertex with fewest extensions and
// recursively visit ALL its admissible extensions. A putative H still
// contains at least one of these daughters. Reaching a graph with no
// deficiency aborts the run, even if its completion fails 3-connectivity.
// Running out of storage likewise aborts. Thus finishing a row excludes
// the hypothesized H, without an a priori bound on its order.
//
// Nonadjacency and 3-connectivity of H+st give b >= d >= 2. Rows up to
// b=10 use lo=2. For b=11,...,18 narrowness b <= 2d gives lo=ceil(b/2).

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint64_t;
constexpr int capacity = std::numeric_limits<Mask>::digits;
static Mask bit(int i) { return Mask{1} << i; }
static int pop(Mask& m) {
    const int i = std::countr_zero(m);
    m &= m - 1;
    return i;
}

struct Graph {
    int n = 0;
    std::array<Mask, capacity> adj{};
    int add() {
        if (n == capacity) throw std::runtime_error("vertex storage exhausted");
        return n++;
    }
    void edge(int i, int j) {
        if (i == j || (adj[i] & bit(j))) throw std::logic_error("invalid edge");
        adj[i] |= bit(j);
        adj[j] |= bit(i);
    }
    void ear(int i, int j, int length) {
        for (; length > 1; --length) {
            int next = add();
            edge(i, next);
            i = next;
        }
        edge(i, j);
    }
};

struct EarTest {
    const Graph& g;
    int u, v, lo, b;
    int least = capacity, most = -1;

    // Enumerate simple 0-to-b paths forced to take one artificial jump
    // between u and v, in either direction. The first foot visited must
    // immediately take the jump, as it cannot be visited a second time.
    // Each such path has |seen|-2 old edges. The added ear must work
    // for all these paths. A single count >= b excludes every length.
    void paths(int at, Mask seen, bool jumped) {
        if (at == b) {
            if (jumped) {
                int outside = std::popcount(seen) - 2;
                least = std::min(least, outside);
                most = std::max(most, outside);
            }
            return;
        }
        if (!jumped && (at == u || at == v)) {
            int next = at == u ? v : u;
            if (!(seen & bit(next))) paths(next, seen | bit(next), true);
            return;
        }
        Mask left = g.adj[at] & ~seen;
        while (left && most < b) {
            int j = pop(left);
            paths(j, seen | bit(j), jumped);
        }
    }

    // A cycle involving the ear closes it by an old simple u-v path.
    void cycles(int at, Mask seen, int distance, Mask& ok) const {
        if (at == v) {
            if (distance < 4) ok &= ~bit(4 - distance);
            ok &= ~bit(8 - distance);
            return;
        }
        if (distance == 7) return;
        Mask left = g.adj[at] & ~seen;
        while (left && ok) {
            int j = pop(left);
            cycles(j, seen | bit(j), distance + 1, ok);
        }
    }

    Mask allowed() {
        paths(0, bit(0), false);
        if (most < 0) throw std::logic_error("missing linkage");
        int low = std::max(1, lo - least);
        int high = b - most;
        if (high < low) return 0;
        Mask ok = bit(high + 1) - bit(low);
        if ((g.adj[u] & bit(v)) || (u == 0 && v == b) || (u == b && v == 0))
            ok &= ~bit(1);
        cycles(u, bit(u), 0, ok);
        return ok;
    }
};

// Optional cross-check. Physically insert each possible ear and enumerate
// paths and cycles directly. Every new cycle goes through the first foot.
static bool path_violation(const Graph& g, int lo, int b, int at, Mask seen) {
    if (at == b) {
        int length = std::popcount(seen) - 1;
        return length < lo || length > b;
    }
    Mask rest = g.adj[at] & ~seen;
    while (rest) {
        int j = pop(rest);
        if (path_violation(g, lo, b, j, seen | bit(j))) return true;
    }
    return false;
}
static bool cycle_violation(const Graph& g, int root, int at, Mask seen) {
    int order = std::popcount(seen);
    if ((order == 4 || order == 8) && (g.adj[at] & bit(root))) return true;
    if (order == 8) return false;
    Mask rest = g.adj[at] & ~seen;
    while (rest) {
        int j = pop(rest);
        if (cycle_violation(g, root, j, seen | bit(j))) return true;
    }
    return false;
}
static Mask direct(const Graph& g, int u, int v, int lo, int b) {
    Mask ans = 0;
    for (int len = 1; len <= b; ++len) {
        if (len == 1 && ((g.adj[u] & bit(v)) ||
                         (std::min(u,v) == 0 && std::max(u,v) == b))) continue;
        Graph h = g;
        h.ear(u, v, len);
        if (!cycle_violation(h, u, u, bit(u)) && !path_violation(h, lo, b, 0, bit(0)))
            ans |= bit(len);
    }
    return ans;
}

struct Move {
    // Chord to i for j == -1. Otherwise use feet v,i,j and arms x,y,z.
    int i, j, x, y, z;
};

struct Options {
    const Graph& g;
    int lo, b;
    bool audit;
    std::array<Mask, capacity> known{};
    Mask table[capacity][capacity];
    Options(const Graph& g_, int lo_, int b_, bool audit_)
        : g(g_), lo(lo_), b(b_), audit(audit_) {}

    Mask lengths(int i, int j) {
        if (!(known[i] & bit(j))) {
            Mask ok = EarTest{g, i, j, lo, b}.allowed();
            if (audit && ok != direct(g, i, j, lo, b))
                throw std::logic_error("ear mask disagreement");
            known[i] |= bit(j);
            known[j] |= bit(i);
            table[i][j] = table[j][i] = ok;
        }
        return table[i][j];
    }

    // Stop counting only once this vertex cannot improve on a previous
    // choice. A vector truncated at 'limit' is never used for branching.
    std::vector<Move> enumerate(int v, std::size_t limit) {
        std::vector<Move> moves;
        for (int j = 0; j < g.n; ++j) if (j != v) {
            Mask vj = lengths(v, j);
            if (vj & bit(1)) {
                moves.push_back({j,-1,0,0,0});
                if (moves.size() == limit) return moves;
            }
            vj &= ~bit(1);
            if (!vj) continue;
            for (int i = 0; i < j; ++i) if (i != v) {
                Mask vi = lengths(v, i) & ~bit(1);
                if (!vi) continue;
                Mask ij = lengths(i, j) & ~bit(1);
                if (!ij) continue;

                // A=x+y and B=x+z. Try every positive x that leaves
                // y,z positive, and check the third pair sum y+z.
                for (Mask a = vi; a;) {
                    int A = pop(a);
                    for (Mask c = vj; c;) {
                        int B = pop(c);
                        for (int x = 1; x < std::min(A,B); ++x) {
                            int y = A - x, z = B - x;
                            if (ij & bit(y + z)) {
                                moves.push_back({i,j,x,y,z});
                                if (moves.size() == limit) return moves;
                            }
                        }
                    }
                }
            }
        }
        return moves;
    }
};

struct Search {
    int lo, b;
    bool audit;
    long long nodes = 0, leaves = 0, chords = 0, tripods = 0;
    int height = 0, order = 0;

    void visit(const Graph& g, int depth) {
        ++nodes;
        height = std::max(height, depth);
        order = std::max(order, g.n);
        int v = -1;
        std::vector<Move> best;
        Options opts(g, lo, b, audit);
        for (int i = g.n - 1; i >= 0; --i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (std::popcount(g.adj[i]) >= need) continue;
            auto moves = opts.enumerate(i, v < 0 ? best.max_size() : best.size());
            if (moves.empty()) {
                ++leaves;
                return;
            }
            if (v < 0 || moves.size() < best.size()) {
                v = i;
                best.swap(moves);
            }
        }
        if (v < 0) throw std::runtime_error("surviving branch with all degrees met");
        for (auto [i,j,x,y,z] : best) {
            Graph next = g;
            if (j < 0) {
                next.edge(v,i);
                ++chords;
            } else {
                int h = next.add();
                next.ear(h,v,x);
                next.ear(h,i,y);
                next.ear(h,j,z);
                ++tripods;
            }
            visit(next, depth + 1);
        }
    }

    void run() {
        // Neither the largest length pair sum nor any length-mask shift
        // can exceed 2*b. Vertex indices are checked separately on creation.
        if (lo < 2 || lo > b || 2*b >= capacity) throw std::logic_error("bad row");
        Graph path;
        path.add();
        for (int i = 1; i <= b; ++i) {
            path.add();
            path.edge(i-1,i);
        }
        visit(path,0);
        if (nodes != 1 + chords + tripods) throw std::logic_error("bad branch count");
        std::cout << lo << ' ' << b << ' ' << nodes << ' ' << leaves << ' '
                  << chords << ' ' << tripods << ' ' << height << ' ' << order
                  << " CLOSED" << std::endl;
    }
};

int main(int argc, char** argv) {
    bool audit = argc == 2 && std::string(argv[1]) == "--audit-small";
    if (argc != 1 && !audit) {
        std::cerr << "Usage: short_independent [--audit-small]\n";
        return 2;
    }
    std::cout << "min_length b nodes leaves chords tripods max_depth max_order result\n";
    for (int b = 2; b <= (audit ? 10 : 18); ++b)
        Search{b <= 10 ? 2 : (b+1)/2, b, audit}.run();
    std::cout << (audit ? "Direct ear comparison passed for b=2..10\n"
                        : "All 17 rows closed\n");
}
