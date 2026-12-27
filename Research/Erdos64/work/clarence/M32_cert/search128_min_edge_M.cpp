// 128-bit cache-lean exact search + deficit-guided beam/diving hunter (search128_v2.cpp)
//
// Upgrades over search128_fast.cpp:
//   1) Compact flat heap/reusable table in Options (g.n * g.n * 16B instead of 256KB stack array!)
//   2) Tracks min_deficit across search nodes and reports it on TIMEOUT
//   3) Full dyadic cycle verifier (up to 2 * g.n) on ANY candidate (and glued double for ordinary_sum)
//   4) New `hunt` mode: deficit-minimizing beam search + 5,000 randomized greedy-chord dives
//
// CLI:
//   ordinary     b_lo b_hi [audit_through=0] [avoid32=0] [timeout=180] [threads=4]
//   paired       b_lo b_hi [audit_through=0] [timeout=240] [adj_filter=-1] [avoid32=0] [threads=4]
//   ordinary_sum offset b_lo b_hi [audit_through=0] [timeout=120] [avoid32=0] [threads=4]
//   hunt         <ordinary|ordinary_sum> <offset> <b> <avoid32> <beam_width> <max_steps> <timeout_sec>

#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <chrono>
#include <cstdint>
#include <functional>
#include <iostream>
#include <limits>
#include <mutex>
#include <random>
#include <stdexcept>
#include <string>
#include <thread>
#include <unordered_set>
#include <vector>

using Mask = unsigned __int128;
constexpr int capacity = 128;

static inline Mask bit(int i) { return Mask{1} << i; }
static inline int popcount128(Mask m) {
    return std::popcount(static_cast<std::uint64_t>(m))
         + std::popcount(static_cast<std::uint64_t>(m >> 64));
}
static inline int ctz128(Mask m) {
    auto lo = static_cast<std::uint64_t>(m);
    if (lo != 0) return std::countr_zero(lo);
    return 64 + std::countr_zero(static_cast<std::uint64_t>(m >> 64));
}
static inline int pop(Mask& m) {
    const int i = ctz128(m);
    m &= (m - 1);
    return i;
}

static bool clashes_offset(Mask s, int offset, bool allow_128 = true) {
    static constexpr int dyadics_all[] = {4, 8, 16, 32, 64, 128};
    int nd = allow_128 ? 6 : 5;
    for (int k = 0; k < nd; ++k) {
        int d = dyadics_all[k];
        Mask c = s;
        while (c) {
            int j = d - offset - pop(c);
            if (j >= 0 && j < capacity && (s & bit(j))) return true;
        }
    }
    return false;
}

static void print_mask(std::ostream& os, Mask m) {
    os << "{";
    bool first = true;
    while (m) {
        int x = pop(m);
        if (!first) os << ",";
        os << x;
        first = false;
    }
    os << "}";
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
    void dump(std::ostream& os) const {
        for (int i = 0; i < n; ++i) {
            os << i << ":";
            for (int j = 0; j < n; ++j) if (adj[i] & bit(j)) os << " " << j;
            os << "\n";
        }
    }
    uint64_t hash64() const {
        // Fast canonical-ish state hash (by vertex index) for dedup in beam search
        uint64_t h = static_cast<uint64_t>(n) * 0x9E3779B97F4A7C15ULL;
        for (int i = 0; i < n; ++i) {
            uint64_t lo = static_cast<uint64_t>(adj[i]);
            uint64_t hi = static_cast<uint64_t>(adj[i] >> 64);
            uint64_t x = lo ^ (hi * 0xBF58476D1CE4E5B9ULL) ^ (static_cast<uint64_t>(i) * 0x94D049BB133111EBULL);
            x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL;
            x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
            x ^= (x >> 31);
            h ^= x + 0x9E3779B97F4A7C15ULL + (h << 6) + (h >> 2);
        }
        return h;
    }
};

// Standalone exact cycle checker for arbitrary simple graph up to order 256 (for candidate verification!)
static bool verify_no_dyadic_cycles_adj(const std::vector<std::vector<int>>& adj, const std::string& tag) {
    int n = static_cast<int>(adj.size());
    std::cout << "  [VERIFY " << tag << "] n=" << n << ":";
    bool any_found = false;
    for (int L = 4; L <= n; L *= 2) {
        std::vector<int> dist(n);
        std::vector<uint8_t> vis(n, 0);
        bool found = false;
        long long nodes = 0;
        const long long cap_nodes = 50000000LL;
        bool aborted = false;
        std::function<void(int, int, int, int)> dfs = [&](int r, int cur, int rem, int allow_min) {
            if (found || aborted) return;
            if ((++nodes & 65535) == 0 && nodes > cap_nodes) { aborted = true; return; }
            if (rem == 1) {
                for (int x : adj[cur]) if (x == r) { found = true; return; }
                return;
            }
            for (int nxt : adj[cur]) {
                if (nxt <= allow_min || vis[nxt]) continue;
                if (dist[nxt] > rem - 1) continue;
                vis[nxt] = 1;
                dfs(r, nxt, rem - 1, allow_min);
                vis[nxt] = 0;
                if (found || aborted) return;
            }
        };
        for (int r = 0; r <= n - L && !found && !aborted; ++r) {
            std::fill(dist.begin(), dist.end(), n + 1);
            std::vector<int> q;
            dist[r] = 0; q.push_back(r);
            for (size_t qi = 0; qi < q.size(); ++qi) {
                int x = q[qi];
                if (dist[x] == L / 2) continue;
                for (int y : adj[x]) {
                    if (y > r && dist[y] > dist[x] + 1) {
                        dist[y] = dist[x] + 1;
                        q.push_back(y);
                    }
                }
            }
            vis[r] = 1;
            dfs(r, r, L, r);
            vis[r] = 0;
        }
        if (found) {
            std::cout << " C" << L << "=YES";
            any_found = true;
        } else if (aborted) {
            std::cout << " C" << L << "=TIMEOUT";
        } else {
            std::cout << " C" << L << "=NO";
        }
    }
    std::cout << std::endl;
    return !any_found;
}

static void verify_candidate_full(const Graph& g, int b, bool use_sum, int offset, bool is_paired, int spare) {
    std::cout << "=== FULL CANDIDATE VERIFICATION ===\n";
    std::cout << "  b=" << b << " n=" << g.n << " use_sum=" << use_sum << " offset=" << offset
              << " paired=" << is_paired << " spare=" << spare << "\n";
    std::vector<std::vector<int>> adj(g.n);
    int mindeg = g.n;
    for (int i = 0; i < g.n; ++i) {
        for (int j = 0; j < g.n; ++j) if (g.adj[i] & bit(j)) adj[i].push_back(j);
        mindeg = std::min(mindeg, static_cast<int>(adj[i].size()));
    }
    std::cout << "  min_deg(g)=" << mindeg << "\n";
    verify_no_dyadic_cycles_adj(adj, "base_g");

    if (use_sum && !is_paired && offset >= 0 && offset <= 2) {
        // Glue two copies of g to form delta >= 3 candidate!
        // offset=0: identify 0_1=0_2 and b_1=b_2 (wait: if edge 0-b exists in g, skip duplicate!)
        // offset=1: identify 0_1=0_2 and add edge b_1-b_2
        // offset=2: add edges 0_1-0_2 and b_1-b_2
        std::vector<std::vector<int>> dbl;
        if (offset == 0) {
            int N = 2 * g.n - 2;
            dbl.assign(N, {});
            auto map2 = [&](int v) {
                if (v == 0) return 0;
                if (v == b) return b;
                return g.n + (v < b ? v - 1 : v - 2);
            };
            auto add_u = [&](int u, int v) {
                if (u == v) return;
                if (std::find(dbl[u].begin(), dbl[u].end(), v) == dbl[u].end()) {
                    dbl[u].push_back(v); dbl[v].push_back(u);
                }
            };
            for (int i = 0; i < g.n; ++i) for (int j : adj[i]) if (i < j) {
                add_u(i, j);
                add_u(map2(i), map2(j));
            }
        } else if (offset == 1) {
            int N = 2 * g.n - 1;
            dbl.assign(N, {});
            auto map2 = [&](int v) { return v == 0 ? 0 : (g.n + v - 1); };
            auto add_u = [&](int u, int v) {
                if (u == v) return;
                if (std::find(dbl[u].begin(), dbl[u].end(), v) == dbl[u].end()) {
                    dbl[u].push_back(v); dbl[v].push_back(u);
                }
            };
            for (int i = 0; i < g.n; ++i) for (int j : adj[i]) if (i < j) {
                add_u(i, j);
                add_u(map2(i), map2(j));
            }
            add_u(b, map2(b));
        } else {
            int N = 2 * g.n;
            dbl.assign(N, {});
            for (int i = 0; i < g.n; ++i) for (int j : adj[i]) if (i < j) {
                dbl[i].push_back(j); dbl[j].push_back(i);
                dbl[g.n + i].push_back(g.n + j); dbl[g.n + j].push_back(g.n + i);
            }
            dbl[0].push_back(g.n + 0); dbl[g.n + 0].push_back(0);
            dbl[b].push_back(g.n + b); dbl[g.n + b].push_back(b);
        }
        int md2 = 999;
        for (const auto& row : dbl) md2 = std::min(md2, static_cast<int>(row.size()));
        std::cout << "  min_deg(glued_double)=" << md2 << " (offset=" << offset << ")\n";
        verify_no_dyadic_cycles_adj(dbl, "glued_double");
    }
    std::cout << std::flush;
}

static Mask paths_of(const Graph& g, int b, int v, Mask seen) {
    if (v == b) return bit(popcount128(seen) - 1);
    Mask left = g.adj[v] & ~seen, r = 0;
    while (left) {
        int j = pop(left);
        r |= paths_of(g, b, j, seen | bit(j));
    }
    return r;
}

static bool path_violation(const Graph& g, int lo, int b, int at, Mask seen) {
    if (at == b) {
        int length = popcount128(seen) - 1;
        return length < lo || length > b;
    }
    Mask rest = g.adj[at] & ~seen;
    while (rest) {
        int j = pop(rest);
        if (path_violation(g, lo, b, j, seen | bit(j))) return true;
    }
    return false;
}

static bool cycle_violation(const Graph& g, int root, int at, Mask seen, bool avoid32) {
    int order = popcount128(seen);
    int cap = avoid32 ? 32 : 16;
    if ((order == 4 || order == 8 || order == 16 || (avoid32 && order == 32)) && (g.adj[at] & bit(root)))
        return true;
    if (order == cap) return false;
    Mask rest = g.adj[at] & ~seen;
    while (rest) {
        int j = pop(rest);
        if (cycle_violation(g, root, j, seen | bit(j), avoid32)) return true;
    }
    return false;
}

static void full_lengths(const Graph& g, int b, int v, Mask seen, int depth, std::vector<int>& dest) {
    if (v == b) { dest.push_back(depth); return; }
    for (int u = 0; u < g.n; ++u)
        if ((g.adj[v] & bit(u)) && !(seen & bit(u)))
            full_lengths(g, b, u, seen | bit(u), depth + 1, dest);
}

static bool forbidden_pair_offset(const Graph& g, int b, int offset) {
    std::vector<int> prices;
    full_lengths(g, b, 0, bit(0), 0, prices);
    for (int a : prices) for (int t : prices) {
        int s = offset + a + t;
        if (s >= 4 && std::has_single_bit(static_cast<unsigned>(s))) return true;
    }
    return false;
}

static Mask direct(const Graph& g, int u, int v, int lo, int b, bool use_sum, int sum_offset, bool avoid32) {
    Mask ans = 0;
    for (int len = 1; len <= b; ++len) {
        if (len == 1 && ((g.adj[u] & bit(v)) ||
                         (std::min(u, v) == 0 && std::max(u, v) == b))) continue;
        Graph h = g;
        h.ear(u, v, len);
        if (!cycle_violation(h, u, u, bit(u), avoid32) &&
            !path_violation(h, lo, b, 0, bit(0)) &&
            (!use_sum || !forbidden_pair_offset(h, b, sum_offset)))
            ans |= bit(len);
    }
    return ans;
}

static inline int compute_max_need(Mask ok, bool avoid32) {
    if (!ok) return 0;
    int mx = 0;
    auto checkD = [&](int D) {
        Mask m = ok & (bit(D) - Mask{2});
        if (m) {
            int min_len = ctz128(m);
            int need = D - min_len;
            if (need > mx) mx = need;
        }
    };
    checkD(4);
    checkD(8);
    checkD(16);
    if (avoid32) checkD(32);
    return mx;
}

struct EarTest {
    const Graph& g;
    int u, v, lo, b;
    Mask active;
    bool use_sum;
    int sum_offset;
    bool avoid32;
    int max_ear_len = capacity;
    int least = capacity, most = -1;
    Mask extra = 0;
    std::array<Mask, 32> reach{};

    void paths(int at, Mask seen, bool jumped) {
        if (at == b) {
            if (jumped) {
                int outside = popcount128(seen) - 2;
                if (use_sum) extra |= bit(outside);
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

    void cycles(int at, Mask seen, int distance, Mask& ok, int& max_need) const {
        if (at == v) {
            if (distance < 4) ok &= ~bit(4 - distance);
            if (distance < 8) ok &= ~bit(8 - distance);
            if (distance < 16) ok &= ~bit(16 - distance);
            if (avoid32 && distance < 32) ok &= ~bit(32 - distance);
            max_need = compute_max_need(ok, avoid32);
            return;
        }
        if (distance >= max_need) return;
        int rem = max_need - distance - 1;
        Mask left = g.adj[at] & ~seen & reach[rem];
        while (left && ok && distance < max_need) {
            int j = pop(left);
            cycles(j, seen | bit(j), distance + 1, ok, max_need);
            if (distance >= max_need) return;
            int new_rem = max_need - distance - 1;
            if (new_rem != rem) {
                rem = new_rem;
                left &= reach[rem];
            }
        }
    }

    Mask allowed() {
        if (max_ear_len == 1) {
            if ((g.adj[u] & bit(v)) || (u == 0 && v == b) || (u == b && v == 0))
                return 0;
            // Fast bitwise C4 (3-path between u and v) rejection before BFS/DFS
            Mask nu = g.adj[u] & ~bit(v);
            Mask nv = g.adj[v] & ~bit(u);
            Mask scan = nu;
            while (scan) {
                if (g.adj[pop(scan)] & nv) return 0;
            }
            // Check remaining dyadic cycles (C4, C8, C16, and C32 if avoid32) before paths()
            Mask ok = bit(1);
            int max_need = compute_max_need(ok, avoid32);
            if (max_need > 0) {
                Mask frontier = bit(v), seen_bfs = bit(v);
                reach[0] = seen_bfs;
                for (int d = 1; d <= max_need; ++d) {
                    Mask nxt = 0;
                    Mask f = frontier;
                    while (f) {
                        int x = pop(f);
                        nxt |= g.adj[x];
                    }
                    nxt &= ~seen_bfs;
                    seen_bfs |= nxt;
                    reach[d] = seen_bfs;
                    frontier = nxt;
                    if (!frontier) {
                        for (int dd = d + 1; dd <= max_need; ++dd) reach[dd] = seen_bfs;
                        break;
                    }
                }
                if (reach[max_need] & bit(u)) {
                    cycles(u, bit(u), 0, ok, max_need);
                    if (!ok) return 0;
                }
            }
            paths(0, bit(0), false);
            if (most < 0) throw std::logic_error("missing linkage");
            if (lo - least > 1 || b - most < 1) return 0;
            if (use_sum && clashes_offset(active | (extra << 1), sum_offset)) return 0;
            return bit(1);
        }
        paths(0, bit(0), false);
        if (most < 0) throw std::logic_error("missing linkage");
        int low = std::max(1, lo - least);
        int high = std::min(b - most, max_ear_len);
        if (high < low) return 0;
        Mask ok = bit(high + 1) - bit(low);
        if ((g.adj[u] & bit(v)) || (u == 0 && v == b) || (u == b && v == 0))
            ok &= ~bit(1);
        if (use_sum) {
            for (Mask a = ok; a;) {
                int i = pop(a);
                if (clashes_offset(active | (extra << i), sum_offset)) ok &= ~bit(i);
            }
        }
        int max_need = compute_max_need(ok, avoid32);
        if (max_need <= 0) return ok;
        Mask frontier = bit(v), seen_bfs = bit(v);
        reach[0] = seen_bfs;
        for (int d = 1; d <= max_need; ++d) {
            Mask nxt = 0;
            Mask f = frontier;
            while (f) {
                int x = pop(f);
                nxt |= g.adj[x];
            }
            nxt &= ~seen_bfs;
            seen_bfs |= nxt;
            reach[d] = seen_bfs;
            frontier = nxt;
            if (!frontier) {
                for (int dd = d + 1; dd <= max_need; ++dd) reach[dd] = seen_bfs;
                break;
            }
        }
        if (!(reach[max_need] & bit(u))) return ok;
        cycles(u, bit(u), 0, ok, max_need);
        return ok;
    }
};

struct Move { int i, j, x, y, z; };

// Compact flat heap buffer (g.n * g.n * 16B instead of 256KB stack array!)
struct Options {
    const Graph& g;
    int n, lo, b;
    bool audit, cap_poles, use_sum;
    int sum_offset;
    bool avoid32;
    int max_n;
    int budget;
    int max_ear_len;
    bool min_edge_M;
    Mask deg3p = 0;
    Mask high = 0;
    Mask blocked = 0;
    Mask active;
    std::vector<Mask> known;
    std::vector<Mask> table;

    Options(const Graph& g_, int lo_, int b_, bool audit_, bool cap_poles_, bool use_sum_, int sum_offset_, bool avoid32_, int max_n_ = capacity, bool min_edge_M_ = false)
        : g(g_), n(g_.n), lo(lo_), b(b_), audit(audit_), cap_poles(cap_poles_), use_sum(use_sum_),
          sum_offset(sum_offset_), avoid32(avoid32_), max_n(max_n_),
          budget(max_n_ - g_.n), max_ear_len(std::min(b_, std::max(1, max_n_ - g_.n + 1))),
          min_edge_M(min_edge_M_),
          active(use_sum_ ? paths_of(g_, b_, 0, bit(0)) : Mask{0}),
          known(n, Mask{0}),
          table(static_cast<std::size_t>(n) * static_cast<std::size_t>(n), Mask{0}) {
        if (min_edge_M) {
            Mask poles = bit(0) | bit(b);
            for (int u = 0; u < n; ++u) {
                int d = popcount128(g.adj[u]);
                if (d >= 3) deg3p |= bit(u);
                if (d >= 4) high |= bit(u);
            }
            // Verify invariant: Y is independent and no pole neighbor has degree >= 4
            for (Mask hm = high; hm;) {
                int u = pop(hm);
                if ((g.adj[u] & high) || (g.adj[u] & poles))
                    throw std::logic_error("min_edge_M invariant violated!");
            }
            for (Mask dm = deg3p; dm;) {
                int u = pop(dm);
                if ((g.adj[u] & high) || (g.adj[u] & poles))
                    blocked |= bit(u);
            }
        }
    }

    Mask lengths(int i, int j) {
        if (cap_poles) {
            if ((i == 0 || i == b) && popcount128(g.adj[i]) >= 2) return 0;
            if ((j == 0 || j == b) && popcount128(g.adj[j]) >= 2) return 0;
        }
        if (min_edge_M && ((blocked & bit(i)) || (blocked & bit(j)))) return 0;
        if (!(known[i] & bit(j))) {
            Mask ok = EarTest{g, i, j, lo, b, active, use_sum, sum_offset, avoid32, max_ear_len}.allowed();
            if (audit) {
                Mask dmask = direct(g, i, j, lo, b, use_sum, sum_offset, avoid32) & (bit(max_ear_len + 1) - Mask{1});
                if (ok != dmask) throw std::logic_error("ear mask disagreement");
            }
            known[i] |= bit(j);
            known[j] |= bit(i);
            table[static_cast<std::size_t>(i) * n + j] = table[static_cast<std::size_t>(j) * n + i] = ok;
        }
        return table[static_cast<std::size_t>(i) * n + j];
    }

    std::vector<Move> enumerate(int v, std::size_t limit) {
        std::vector<Move> moves;
        bool v_is_pole = (v == 0 || v == b);
        for (int j = 0; j < n; ++j) if (j != v) {
            if (min_edge_M && (blocked & bit(j))) continue;
            Mask vj = lengths(v, j);
            if (vj & bit(1)) {
                bool legal_chord = true;
                if (min_edge_M && v_is_pole && (deg3p & bit(j))) legal_chord = false;
                if (legal_chord) {
                    moves.push_back({j, -1, 0, 0, 0});
                    if (moves.size() == limit) return moves;
                }
            }
            if (budget <= 0) continue;
            vj &= ~bit(1);
            if (!vj) continue;
            bool j_d3 = (deg3p & bit(j)) != 0;
            for (int i = 0; i < j; ++i) if (i != v) {
                if (min_edge_M) {
                    if (blocked & bit(i)) continue;
                    if (j_d3 && (deg3p & bit(i)) && (g.adj[i] & bit(j))) continue;
                }
                Mask vi = lengths(v, i) & ~bit(1);
                if (!vi) continue;
                Mask ij = lengths(i, j) & ~bit(1);
                if (!ij) continue;
                for (Mask a = vi; a;) {
                    int A = pop(a);
                    if (A > budget + 1) continue;
                    for (Mask c = vj; c;) {
                        int B = pop(c);
                        if (B > budget + 1) continue;
                        int x_lo = std::max(1, A + B - budget - 2);
                        int x_hi = std::min(A, B);
                        for (int x = x_lo; x < x_hi; ++x) {
                            int y = A - x, z = B - x;
                            if (ij & bit(y + z)) {
                                moves.push_back({i, j, x, y, z});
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

static std::mutex g_io_mtx;

struct OrdinaryStats {
    long long nodes = 0, leaves = 0, chords = 0, tripods = 0;
    int height = 0, order = 0;
    int max_active_pop = 0;
    Mask best_active_mask = 0;
    int min_def = 999999;
    int min_def_n = 0, min_def_depth = 0;
    Mask min_def_active = 0;
    bool timed_out = false;
    bool found = false;
};

struct OrdinarySearch {
    int lo, b;
    bool audit, use_sum, avoid32;
    int sum_offset;
    int threads;
    int max_n = capacity;
    bool min_edge_M = false;

    static Graph apply_move(const Graph& g, int v, const Move& mv) {
        Graph next = g;
        if (mv.j < 0) {
            next.edge(v, mv.i);
        } else {
            int h = next.add();
            next.ear(h, v, mv.x);
            next.ear(h, mv.i, mv.y);
            next.ear(h, mv.j, mv.z);
        }
        return next;
    }

    int count_deficits(const Graph& g) const {
        int def = 0;
        for (int i = g.n - 1; i >= 0; --i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (popcount128(g.adj[i]) < need) ++def;
        }
        return def;
    }

    void visit(const Graph& g, int depth, OrdinaryStats& st,
               std::chrono::steady_clock::time_point deadline,
               std::atomic<bool>& stop_flag) const {
        if (stop_flag.load(std::memory_order_relaxed)) return;
        if (g.n > max_n) throw std::logic_error("max_n exceeded!");
        ++st.nodes;
        if ((st.nodes & 4095) == 0 && std::chrono::steady_clock::now() > deadline) {
            st.timed_out = true;
            return;
        }
        st.height = std::max(st.height, depth);
        st.order = std::max(st.order, g.n);
        int v = -1;
        int def_cnt = 0;
        std::vector<Move> best;
        Options opts(g, lo, b, audit, true, use_sum, sum_offset, avoid32, max_n, min_edge_M);
        if (use_sum) {
            if (clashes_offset(opts.active, sum_offset)) return;
            int ap = popcount128(opts.active);
            if (ap > st.max_active_pop) {
                st.max_active_pop = ap;
                st.best_active_mask = opts.active;
            }
        }
        for (int i = g.n - 1; i >= 0; --i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (popcount128(g.adj[i]) >= need) continue;
            ++def_cnt;
        }
        if (depth >= 3 && def_cnt < st.min_def) {
            st.min_def = def_cnt;
            st.min_def_n = g.n;
            st.min_def_depth = depth;
            st.min_def_active = opts.active;
        }
        for (int i = g.n - 1; i >= 0; --i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (popcount128(g.adj[i]) >= need) continue;
            auto moves = opts.enumerate(i, v < 0 ? best.max_size() : best.size());
            if (moves.empty()) {
                ++st.leaves;
                return;
            }
            if (v < 0 || moves.size() < best.size()) {
                v = i;
                best.swap(moves);
            }
        }
        if (v < 0) {
            std::lock_guard<std::mutex> lk(g_io_mtx);
            if (!stop_flag.exchange(true)) {
                st.found = true;
                std::cout << "CANDIDATE FOUND b=" << b << " n=" << g.n << "\n";
                g.dump(std::cout);
                verify_candidate_full(g, b, use_sum, sum_offset, false, -1);
            }
            return;
        }
        for (const auto& mv : best) {
            if (st.timed_out || stop_flag.load(std::memory_order_relaxed)) return;
            if (mv.j < 0) ++st.chords;
            else ++st.tripods;
            visit(apply_move(g, v, mv), depth + 1, st, deadline, stop_flag);
        }
    }

    bool expand_one(const Graph& g, int depth, OrdinaryStats& st,
                    std::vector<std::pair<Graph, int>>& children) const {
        if (g.n > max_n) throw std::logic_error("max_n exceeded!");
        ++st.nodes;
        st.height = std::max(st.height, depth);
        st.order = std::max(st.order, g.n);
        int v = -1;
        std::vector<Move> best;
        Options opts(g, lo, b, audit, true, use_sum, sum_offset, avoid32, max_n, min_edge_M);
        if (use_sum) {
            if (clashes_offset(opts.active, sum_offset)) return true;
            int ap = popcount128(opts.active);
            if (ap > st.max_active_pop) {
                st.max_active_pop = ap;
                st.best_active_mask = opts.active;
            }
        }
        for (int i = g.n - 1; i >= 0; --i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (popcount128(g.adj[i]) >= need) continue;
            auto moves = opts.enumerate(i, v < 0 ? best.max_size() : best.size());
            if (moves.empty()) {
                ++st.leaves;
                return true;
            }
            if (v < 0 || moves.size() < best.size()) {
                v = i;
                best.swap(moves);
            }
        }
        if (v < 0) {
            st.found = true;
            std::cout << "CANDIDATE FOUND b=" << b << " n=" << g.n << "\n";
            g.dump(std::cout);
            verify_candidate_full(g, b, use_sum, sum_offset, false, -1);
            return false;
        }
        for (const auto& mv : best) {
            if (mv.j < 0) ++st.chords;
            else ++st.tripods;
            children.push_back({apply_move(g, v, mv), depth + 1});
        }
        return true;
    }

    void run(double timeout_sec) const {
        if (lo < 2 || lo > b || 2 * b >= capacity) throw std::logic_error("bad row");
        if (max_n > capacity) throw std::logic_error("max_n > capacity");
        if (b + 1 > max_n) {
            std::cout << lo << ' ' << b << " max_n=" << max_n << " 0 0 0 0 0 0 CLOSED (0s)" << std::endl;
            return;
        }
        auto deadline = std::chrono::steady_clock::now() + std::chrono::milliseconds(static_cast<long long>(timeout_sec * 1000));
        auto t0 = std::chrono::steady_clock::now();
        Graph path;
        path.add();
        for (int i = 1; i <= b; ++i) {
            path.add();
            path.edge(i - 1, i);
        }
        OrdinaryStats total;
        std::atomic<bool> stop_flag{false};

        if (threads <= 1) {
            visit(path, 0, total, deadline, stop_flag);
        } else {
            std::vector<std::pair<Graph, int>> work;
            if (!expand_one(path, 0, total, work)) throw std::runtime_error("surviving branch with all degrees met");
            if (!work.empty() && work.size() < 16) {
                std::vector<std::pair<Graph, int>> work2;
                for (const auto& item : work) {
                    if (!expand_one(item.first, item.second, total, work2))
                        throw std::runtime_error("surviving branch with all degrees met");
                }
                work.swap(work2);
            }
            if (!work.empty()) {
                int nthr = std::min(threads, static_cast<int>(work.size()));
                std::vector<OrdinaryStats> local(nthr);
                std::vector<std::thread> pool;
                std::atomic<std::size_t> idx{0};
                std::mutex err_mtx;
                std::exception_ptr eptr = nullptr;
                for (int t = 0; t < nthr; ++t) {
                    pool.emplace_back([&, t]() {
                        try {
                            for (;;) {
                                if (stop_flag.load(std::memory_order_relaxed)) break;
                                if (std::chrono::steady_clock::now() > deadline) {
                                    local[t].timed_out = true;
                                    break;
                                }
                                std::size_t k = idx.fetch_add(1, std::memory_order_relaxed);
                                if (k >= work.size()) break;
                                visit(work[k].first, work[k].second, local[t], deadline, stop_flag);
                                if (local[t].timed_out || local[t].found) break;
                            }
                        } catch (...) {
                            stop_flag.store(true);
                            std::lock_guard<std::mutex> lk(err_mtx);
                            if (!eptr) eptr = std::current_exception();
                        }
                    });
                }
                for (auto& th : pool) th.join();
                if (eptr) std::rethrow_exception(eptr);
                for (const auto& l : local) {
                    total.nodes += l.nodes;
                    total.leaves += l.leaves;
                    total.chords += l.chords;
                    total.tripods += l.tripods;
                    total.height = std::max(total.height, l.height);
                    total.order = std::max(total.order, l.order);
                    if (l.max_active_pop > total.max_active_pop) {
                        total.max_active_pop = l.max_active_pop;
                        total.best_active_mask = l.best_active_mask;
                    }
                    if (l.min_def < total.min_def) {
                        total.min_def = l.min_def;
                        total.min_def_n = l.min_def_n;
                        total.min_def_depth = l.min_def_depth;
                        total.min_def_active = l.min_def_active;
                    }
                    total.timed_out |= l.timed_out;
                    total.found |= l.found;
                }
            }
        }
        if (total.found) throw std::runtime_error("surviving branch with all degrees met");
        double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (!total.timed_out && total.nodes != 1 + total.chords + total.tripods)
            throw std::logic_error("bad branch count");
        std::cout << lo << ' ' << b;
        if (max_n != capacity) std::cout << " max_n=" << max_n;
        std::cout << ' ' << total.nodes << ' ' << total.leaves << ' '
                  << total.chords << ' ' << total.tripods << ' ' << total.height << ' ' << total.order
                  << (total.timed_out ? " TIMEOUT" : " CLOSED") << " (" << secs << "s)";
        if (total.timed_out) {
            std::cout << " [minDef=" << total.min_def << " n=" << total.min_def_n
                      << " depth=" << total.min_def_depth;
            if (use_sum) {
                std::cout << " minDefActive=";
                print_mask(std::cout, total.min_def_active);
                std::cout << " maxActive=" << total.max_active_pop << " ";
                print_mask(std::cout, total.best_active_mask);
            }
            std::cout << "]";
        }
        std::cout << std::endl;
    }
};

struct PairedStats {
    long long nodes = 0, complete = 0, leaves = 0, mark = 0, ears = 0, chords = 0, trees = 0;
    int order = 0;
    int min_def = 999999;
    bool timed_out = false;
    bool found = false;
};

struct PairedItem { Graph g; int spare; };

struct PairedSearch {
    int b;
    bool adjacent, audit, avoid32;
    int threads;

    static Graph apply_move(const Graph& g, int v, const Move& m) {
        Graph h = g;
        if (m.j < 0) h.edge(v, m.i);
        else {
            int center = h.add();
            h.ear(center, v, m.x);
            h.ear(center, m.i, m.y);
            h.ear(center, m.j, m.z);
        }
        return h;
    }

    void visit(const Graph& g, int spare, PairedStats& st,
               std::chrono::steady_clock::time_point deadline,
               std::atomic<bool>& stop_flag) const {
        if (stop_flag.load(std::memory_order_relaxed)) return;
        ++st.nodes;
        if ((st.nodes & 4095) == 0 && std::chrono::steady_clock::now() > deadline) {
            st.timed_out = true;
            return;
        }
        st.order = std::max(st.order, g.n);
        Options opt(g, adjacent ? 1 : 2, b, audit, false, true, 4, avoid32);
        if (clashes_offset(opt.active, 4)) return;
        int v = -1;
        int def_cnt = 0;
        std::vector<Move> best;
        for (int i = 0; i < g.n; ++i) {
            int need = (i == 0 || i == b || i == spare) ? 2 : 3;
            if (popcount128(g.adj[i]) >= need) continue;
            ++def_cnt;
        }
        if (g.n > b + 2 && def_cnt < st.min_def) st.min_def = def_cnt;
        for (int i = 0; i < g.n; ++i) {
            int need = (i == 0 || i == b || i == spare) ? 2 : 3;
            if (popcount128(g.adj[i]) >= need) continue;
            if (v >= 0 && best.empty()) break;
            auto trial = opt.enumerate(i, v < 0 ? best.max_size() : best.size());
            if (v < 0 || trial.size() < best.size()) {
                v = i;
                best.swap(trial);
            }
        }
        if (v < 0) {
            std::lock_guard<std::mutex> lk(g_io_mtx);
            if (!stop_flag.exchange(true)) {
                ++st.complete;
                st.found = true;
                std::cout << "PAIRED CANDIDATE FOUND b=" << b << " adj=" << adjacent
                          << " n=" << g.n << " spare=" << spare << "\n";
                g.dump(std::cout);
                verify_candidate_full(g, b, true, 4, true, spare);
            }
            return;
        }
        auto before = st.nodes;
        if (spare < 0) {
            if (v != 0 && v != b) {
                ++st.mark;
                visit(g, v, st, deadline, stop_flag);
                if (st.timed_out || stop_flag.load(std::memory_order_relaxed)) return;
            }
            for (int u = 0; u < g.n; ++u) if (u != v) {
                Mask ls = opt.lengths(u, v) & ~bit(1);
                while (ls) {
                    if (st.timed_out || stop_flag.load(std::memory_order_relaxed)) return;
                    Graph h = g;
                    h.ear(v, u, pop(ls));
                    for (int z = g.n; z < h.n; ++z) {
                        if (st.timed_out || stop_flag.load(std::memory_order_relaxed)) return;
                        ++st.ears;
                        visit(h, z, st, deadline, stop_flag);
                    }
                }
            }
        }
        for (const auto& m : best) {
            if (st.timed_out || stop_flag.load(std::memory_order_relaxed)) return;
            if (m.j < 0) ++st.chords;
            else ++st.trees;
            visit(apply_move(g, v, m), spare, st, deadline, stop_flag);
        }
        if (!st.timed_out && !stop_flag.load(std::memory_order_relaxed) && st.nodes == before) ++st.leaves;
    }

    bool expand_one(const Graph& g, int spare, PairedStats& st, std::vector<PairedItem>& children) const {
        ++st.nodes;
        st.order = std::max(st.order, g.n);
        Options opt(g, adjacent ? 1 : 2, b, audit, false, true, 4, avoid32);
        if (clashes_offset(opt.active, 4)) return true;
        int v = -1;
        std::vector<Move> best;
        for (int i = 0; i < g.n; ++i) {
            int need = (i == 0 || i == b || i == spare) ? 2 : 3;
            if (popcount128(g.adj[i]) >= need) continue;
            if (v >= 0 && best.empty()) break;
            auto trial = opt.enumerate(i, v < 0 ? best.max_size() : best.size());
            if (v < 0 || trial.size() < best.size()) {
                v = i;
                best.swap(trial);
            }
        }
        if (v < 0) {
            ++st.complete;
            st.found = true;
            std::cout << "PAIRED CANDIDATE FOUND b=" << b << " adj=" << adjacent
                      << " n=" << g.n << " spare=" << spare << "\n";
            g.dump(std::cout);
            verify_candidate_full(g, b, true, 4, true, spare);
            return false;
        }
        std::size_t before = children.size();
        if (spare < 0) {
            if (v != 0 && v != b) {
                ++st.mark;
                children.push_back({g, v});
            }
            for (int u = 0; u < g.n; ++u) if (u != v) {
                Mask ls = opt.lengths(u, v) & ~bit(1);
                while (ls) {
                    Graph h = g;
                    h.ear(v, u, pop(ls));
                    for (int z = g.n; z < h.n; ++z) {
                        ++st.ears;
                        children.push_back({h, z});
                    }
                }
            }
        }
        for (const auto& m : best) {
            if (m.j < 0) ++st.chords;
            else ++st.trees;
            children.push_back({apply_move(g, v, m), spare});
        }
        if (children.size() == before) ++st.leaves;
        return true;
    }

    void run(double timeout_sec) const {
        if (b < 2 || 2 * b >= capacity) throw std::logic_error("length");
        auto deadline = std::chrono::steady_clock::now() + std::chrono::milliseconds(static_cast<long long>(timeout_sec * 1000));
        auto t0 = std::chrono::steady_clock::now();
        Graph g;
        g.add();
        for (int i = 1; i <= b; ++i) { g.add(); g.edge(i - 1, i); }
        if (adjacent) g.edge(0, b);
        if (adjacent && (b == 3 || b == 7 || b == 15 || b == 31 || b == 63)) return;

        PairedStats total;
        std::atomic<bool> stop_flag{false};

        if (threads <= 1) {
            visit(g, -1, total, deadline, stop_flag);
        } else {
            std::vector<PairedItem> work;
            if (!expand_one(g, -1, total, work)) throw std::runtime_error("candidate reached");
            if (!work.empty() && work.size() < 16) {
                std::vector<PairedItem> work2;
                for (const auto& item : work) {
                    if (!expand_one(item.g, item.spare, total, work2)) throw std::runtime_error("candidate reached");
                }
                work.swap(work2);
            }
            if (!work.empty()) {
                int nthr = std::min(threads, static_cast<int>(work.size()));
                std::vector<PairedStats> local(nthr);
                std::vector<std::thread> pool;
                std::atomic<std::size_t> idx{0};
                std::mutex err_mtx;
                std::exception_ptr eptr = nullptr;
                for (int t = 0; t < nthr; ++t) {
                    pool.emplace_back([&, t]() {
                        try {
                            for (;;) {
                                if (stop_flag.load(std::memory_order_relaxed)) break;
                                if (std::chrono::steady_clock::now() > deadline) {
                                    local[t].timed_out = true;
                                    break;
                                }
                                std::size_t k = idx.fetch_add(1, std::memory_order_relaxed);
                                if (k >= work.size()) break;
                                visit(work[k].g, work[k].spare, local[t], deadline, stop_flag);
                                if (local[t].timed_out || local[t].found) break;
                            }
                        } catch (...) {
                            stop_flag.store(true);
                            std::lock_guard<std::mutex> lk(err_mtx);
                            if (!eptr) eptr = std::current_exception();
                        }
                    });
                }
                for (auto& th : pool) th.join();
                if (eptr) std::rethrow_exception(eptr);
                for (const auto& l : local) {
                    total.nodes += l.nodes;
                    total.complete += l.complete;
                    total.leaves += l.leaves;
                    total.mark += l.mark;
                    total.ears += l.ears;
                    total.chords += l.chords;
                    total.trees += l.trees;
                    total.order = std::max(total.order, l.order);
                    total.min_def = std::min(total.min_def, l.min_def);
                    total.timed_out |= l.timed_out;
                    total.found |= l.found;
                }
            }
        }
        if (total.found) throw std::runtime_error("candidate reached");
        double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (!total.timed_out && 1 + total.mark + total.ears + total.chords + total.trees != total.nodes)
            throw std::logic_error("count");
        std::cout << b << ' ' << adjacent << ' ' << total.nodes << ' ' << total.complete << ' '
                  << total.leaves << ' ' << total.mark << ' ' << total.ears << ' ' << total.chords << ' '
                  << total.trees << ' ' << total.order << (total.timed_out ? " TIMEOUT" : " CLOSED")
                  << " (" << secs << "s)";
        if (total.timed_out) std::cout << " [minDef=" << total.min_def << "]";
        std::cout << std::endl;
    }
};

// ============================================================
// Deficit-Guided Beam + Randomized Greedy-Chord Diving Hunter
// ============================================================
struct HuntState {
    Graph g;
    int def = 0;
    int depth = 0;
    Mask active = 0;
    uint64_t h = 0;
};

static void run_hunt(const std::string& target, int offset, int b, bool avoid32,
                     int beam_width, int max_steps, double timeout_sec) {
    bool use_sum = (target == "ordinary_sum");
    if (b < 2 || 2 * b >= capacity) throw std::logic_error("bad b");
    auto t0 = std::chrono::steady_clock::now();
    auto deadline = t0 + std::chrono::milliseconds(static_cast<long long>(timeout_sec * 1000));
    std::mt19937_64 rng(0xE64B5EED00ULL + b * 131ULL + offset * 17ULL + (use_sum ? 7ULL : 0ULL));

    auto def_of = [&](const Graph& g) {
        int d = 0;
        for (int i = 0; i < g.n; ++i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (popcount128(g.adj[i]) < need) ++d;
        }
        return d;
    };

    Graph init;
    init.add();
    for (int i = 1; i <= b; ++i) { init.add(); init.edge(i - 1, i); }
    Mask init_act = use_sum ? paths_of(init, b, 0, bit(0)) : Mask{0};
    if (use_sum && clashes_offset(init_act, offset)) {
        std::cout << "HUNT " << target << " off=" << offset << " b=" << b << " CLOSED AT ROOT!\n";
        return;
    }

    int best_def = def_of(init);
    int best_n = init.n;
    int best_depth = 0;
    Mask best_act = init_act;
    Graph best_g = init;
    bool found = false;

    auto update_best = [&](const Graph& g, int d, int dep, Mask act) {
        if (d < best_def || (d == best_def && g.n < best_n)) {
            best_def = d; best_n = g.n; best_depth = dep; best_act = act; best_g = g;
        }
    };

    // Pass 1: Layered deficit-minimizing beam search (dedup via 64-bit hash)
    std::vector<HuntState> beam;
    beam.push_back({init, def_of(init), 0, init_act, init.hash64()});
    std::unordered_set<uint64_t> seen_hashes;
    seen_hashes.reserve(1 << 18);
    seen_hashes.insert(beam[0].h);
    long long expanded = 0;

    for (int step = 0; step < max_steps && !beam.empty() && !found; ++step) {
        if (std::chrono::steady_clock::now() > deadline) break;
        std::vector<HuntState> next_beam;
        next_beam.reserve(std::min<std::size_t>(beam.size() * 8, static_cast<std::size_t>(beam_width) * 16));
        for (const auto& st : beam) {
            if ((++expanded & 255) == 0 && std::chrono::steady_clock::now() > deadline) break;
            Options opts(st.g, 2, b, false, true, use_sum, offset, avoid32);
            if (use_sum && clashes_offset(opts.active, offset)) continue;
            int v = -1;
            std::vector<Move> best_moves;
            for (int i = st.g.n - 1; i >= 0; --i) {
                int need = (i == 0 || i == b) ? 2 : 3;
                if (popcount128(st.g.adj[i]) >= need) continue;
                auto moves = opts.enumerate(i, 2000);
                if (moves.empty()) { v = -2; break; }
                if (v < 0 || moves.size() < best_moves.size()) {
                    v = i; best_moves.swap(moves);
                }
            }
            if (v == -2) continue;
            if (v < 0) {
                found = true;
                update_best(st.g, 0, st.depth, opts.active);
                std::cout << "HUNT CANDIDATE FOUND (BEAM)! " << target << " off=" << offset << " b=" << b << " n=" << st.g.n << "\n";
                st.g.dump(std::cout);
                verify_candidate_full(st.g, b, use_sum, offset, false, -1);
                break;
            }
            // Sort moves: chords first, then shortest tripods (x+y+z ascending)
            std::sort(best_moves.begin(), best_moves.end(), [](const Move& a, const Move& c) {
                bool ac = (a.j < 0), cc = (c.j < 0);
                if (ac != cc) return ac;
                if (ac) return a.i < c.i;
                return (a.x + a.y + a.z) < (c.x + c.y + c.z);
            });
            // Keep top 20 + up to 4 random moves for diversity
            std::vector<std::size_t> picks;
            std::size_t take = std::min<std::size_t>(20, best_moves.size());
            for (std::size_t k = 0; k < take; ++k) picks.push_back(k);
            if (best_moves.size() > take) {
                for (int r = 0; r < 4; ++r) {
                    picks.push_back(take + (rng() % (best_moves.size() - take)));
                }
            }
            for (std::size_t idx : picks) {
                const auto& mv = best_moves[idx];
                // Skip tripods that would overflow capacity
                if (mv.j >= 0 && st.g.n + (mv.x - 1) + (mv.y - 1) + (mv.z - 1) + 1 >= capacity - 2) continue;
                Graph ng = OrdinarySearch::apply_move(st.g, v, mv);
                uint64_t hh = ng.hash64();
                if (!seen_hashes.insert(hh).second) continue;
                if (use_sum) {
                    Mask nact = paths_of(ng, b, 0, bit(0));
                    if (clashes_offset(nact, offset)) continue;
                    int nd = def_of(ng);
                    update_best(ng, nd, st.depth + 1, nact);
                    if (nd == 0) {
                        found = true;
                        std::cout << "HUNT CANDIDATE FOUND (BEAM CHILD)! " << target << " off=" << offset << " b=" << b << " n=" << ng.n << "\n";
                        ng.dump(std::cout);
                        verify_candidate_full(ng, b, use_sum, offset, false, -1);
                        break;
                    }
                    next_beam.push_back({ng, nd, st.depth + 1, nact, hh});
                } else {
                    int nd = def_of(ng);
                    update_best(ng, nd, st.depth + 1, Mask{0});
                    if (nd == 0) {
                        found = true;
                        std::cout << "HUNT CANDIDATE FOUND (BEAM CHILD)! " << target << " off=" << offset << " b=" << b << " n=" << ng.n << "\n";
                        ng.dump(std::cout);
                        verify_candidate_full(ng, b, false, 0, false, -1);
                        break;
                    }
                    next_beam.push_back({ng, nd, st.depth + 1, Mask{0}, hh});
                }
            }
            if (found) break;
        }
        if (next_beam.empty()) break;
        std::sort(next_beam.begin(), next_beam.end(), [](const HuntState& a, const HuntState& c) {
            if (a.def != c.def) return a.def < c.def;
            if (a.g.n != c.g.n) return a.g.n < c.g.n;
            return a.depth > c.depth;
        });
        if (static_cast<int>(next_beam.size()) > beam_width) {
            // Keep top 85% best + 15% random from tail for diversity
            int keep_top = beam_width * 85 / 100;
            int keep_rnd = beam_width - keep_top;
            std::vector<HuntState> kept(next_beam.begin(), next_beam.begin() + keep_top);
            std::size_t tail = next_beam.size() - keep_top;
            for (int r = 0; r < keep_rnd; ++r)
                kept.push_back(std::move(next_beam[keep_top + (rng() % tail)]));
            next_beam.swap(kept);
        }
        beam.swap(next_beam);
        if (seen_hashes.size() > 1500000) seen_hashes.clear();
    }

    // Pass 2: Randomized greedy-chord diving (up to 5,000 dives while time remains)
    int dives = 0;
    while (dives < 5000 && !found && std::chrono::steady_clock::now() < deadline) {
        ++dives;
        Graph g = init;
        int dep = 0;
        for (;;) {
            Options opts(g, 2, b, false, true, use_sum, offset, avoid32);
            if (use_sum && clashes_offset(opts.active, offset)) break;
            int d = def_of(g);
            update_best(g, d, dep, opts.active);
            if (d == 0) {
                found = true;
                std::cout << "HUNT CANDIDATE FOUND (DIVE " << dives << ")! " << target << " off=" << offset << " b=" << b << " n=" << g.n << "\n";
                g.dump(std::cout);
                verify_candidate_full(g, b, use_sum, offset, false, -1);
                break;
            }
            int v = -1;
            std::vector<Move> best_moves;
            for (int i = g.n - 1; i >= 0; --i) {
                int need = (i == 0 || i == b) ? 2 : 3;
                if (popcount128(g.adj[i]) >= need) continue;
                auto moves = opts.enumerate(i, 500);
                if (moves.empty()) { v = -2; break; }
                if (v < 0 || moves.size() < best_moves.size()) {
                    v = i; best_moves.swap(moves);
                }
            }
            if (v < 0) break;
            std::vector<Move> chords, tripods;
            for (const auto& mv : best_moves) {
                if (mv.j < 0) chords.push_back(mv);
                else if (g.n + (mv.x - 1) + (mv.y - 1) + (mv.z - 1) + 1 < capacity - 2) tripods.push_back(mv);
            }
            Move chosen;
            if (!chords.empty() && (tripods.empty() || (rng() % 100) < 80)) {
                chosen = chords[rng() % chords.size()];
            } else if (!tripods.empty()) {
                std::sort(tripods.begin(), tripods.end(), [](const Move& a, const Move& c) {
                    return (a.x + a.y + a.z) < (c.x + c.y + c.z);
                });
                std::size_t k = std::min<std::size_t>(5, tripods.size());
                chosen = tripods[rng() % k];
            } else break;
            g = OrdinarySearch::apply_move(g, v, chosen);
            ++dep;
        }
    }

    double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "HUNT " << target << " off=" << offset << " b=" << b << " avoid32=" << avoid32
              << " expanded=" << expanded << " dives=" << dives
              << " FOUND=" << found
              << " minDef=" << best_def << " n=" << best_n << " depth=" << best_depth;
    if (use_sum) { std::cout << " active="; print_mask(std::cout, best_act); }
    std::cout << " (" << secs << "s)" << std::endl;
    if (!found && best_def <= 6) {
        std::cout << "  NEAR-COMPLETE GRAPH (minDef=" << best_def << ", n=" << best_n << "):\n";
        std::cout << "  deficient:";
        for (int i = 0; i < best_g.n; ++i) {
            int need = (i == 0 || i == b) ? 2 : 3;
            if (popcount128(best_g.adj[i]) < need) std::cout << " " << i << "(deg=" << popcount128(best_g.adj[i]) << ")";
        }
        std::cout << "\n";
        best_g.dump(std::cout);
        std::cout << std::flush;
    }
}

int main(int argc, char** argv) {
    if (argc < 4) {
        std::cerr << "Usage: search128_v2 <ordinary|paired|ordinary_sum|hunt> ...\n";
        return 2;
    }
    std::string mode = argv[1];
    if (mode == "ordinary") {
        int b_lo = std::stoi(argv[2]), b_hi = std::stoi(argv[3]);
        int audit_through = argc > 4 ? std::stoi(argv[4]) : 0;
        bool avoid32 = argc > 5 ? (std::stoi(argv[5]) != 0) : false;
        double timeout = argc > 6 ? std::stod(argv[6]) : 180.0;
        int threads = argc > 7 ? std::stoi(argv[7]) : 4;
        for (int b = b_lo; b <= b_hi; ++b)
            OrdinarySearch{2, b, b <= audit_through, false, avoid32, 0, threads, capacity, false}.run(timeout);
    } else if (mode == "ordinary_cap") {
        if (argc < 7) {
            std::cerr << "Usage: search128_M2 ordinary_cap <b> <max_n> <avoid32> <threads> <timeout_sec> [audit=0] [min_edge_M=0]\n";
            return 2;
        }
        int b = std::stoi(argv[2]);
        int max_n = std::stoi(argv[3]);
        bool avoid32 = std::stoi(argv[4]) != 0;
        int threads = std::stoi(argv[5]);
        double timeout = std::stod(argv[6]);
        bool audit = argc > 7 ? (std::stoi(argv[7]) != 0) : false;
        bool min_edge_M = argc > 8 ? (std::stoi(argv[8]) != 0) : false;
        if (min_edge_M) std::cout << "[min_edge_M] ";
        OrdinarySearch{2, b, audit, false, avoid32, 0, threads, max_n, min_edge_M}.run(timeout);
    } else if (mode == "paired") {
        int b_lo = std::stoi(argv[2]), b_hi = std::stoi(argv[3]);
        int audit_through = argc > 4 ? std::stoi(argv[4]) : 0;
        double timeout = argc > 5 ? std::stod(argv[5]) : 240.0;
        int adj_filter = argc > 6 ? std::stoi(argv[6]) : -1;
        bool avoid32 = argc > 7 ? (std::stoi(argv[7]) != 0) : false;
        int threads = argc > 8 ? std::stoi(argv[8]) : 4;
        for (int b = b_lo; b <= b_hi; ++b) {
            for (bool a : {false, true}) {
                if (adj_filter >= 0 && static_cast<int>(a) != adj_filter) continue;
                PairedSearch{b, a, b <= audit_through, avoid32, threads}.run(timeout);
            }
        }
    } else if (mode == "ordinary_sum") {
        int offset = std::stoi(argv[2]);
        int b_lo = std::stoi(argv[3]), b_hi = std::stoi(argv[4]);
        int audit_through = argc > 5 ? std::stoi(argv[5]) : 0;
        double timeout = argc > 6 ? std::stod(argv[6]) : 120.0;
        bool avoid32 = argc > 7 ? (std::stoi(argv[7]) != 0) : false;
        int threads = argc > 8 ? std::stoi(argv[8]) : 4;
        for (int b = b_lo; b <= b_hi; ++b)
            OrdinarySearch{2, b, b <= audit_through, true, avoid32, offset, threads}.run(timeout);
    } else if (mode == "hunt") {
        if (argc < 9) {
            std::cerr << "Usage: search128_v2 hunt <ordinary|ordinary_sum> <offset> <b> <avoid32> <beam_width> <max_steps> <timeout_sec>\n";
            return 2;
        }
        std::string target = argv[2];
        int offset = std::stoi(argv[3]);
        int b = std::stoi(argv[4]);
        bool avoid32 = std::stoi(argv[5]) != 0;
        int beam_width = std::stoi(argv[6]);
        int max_steps = std::stoi(argv[7]);
        double timeout = std::stod(argv[8]);
        run_hunt(target, offset, b, avoid32, beam_width, max_steps, timeout);
    } else {
        std::cerr << "Unknown mode: " << mode << "\n";
        return 2;
    }
    return 0;
}
