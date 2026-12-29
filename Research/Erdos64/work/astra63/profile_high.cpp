// Extended turn masks when both outer poles already have two physical incidences.
// Derived from priced_ear_profiles.cpp. End restrictions use the actual order minimum.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = unsigned __int128;
constexpr int capacity = 128;
static int ones(Mask x) {
    return std::popcount(static_cast<std::uint64_t>(x)) +
           std::popcount(static_cast<std::uint64_t>(x >> 64));
}
static Mask bit(int i) { return Mask{1} << i; }
static int pop(Mask& m) {
    auto low=static_cast<std::uint64_t>(m);
    int i = low ? std::countr_zero(low) :
        64+std::countr_zero(static_cast<std::uint64_t>(m >> 64));
    m &= m - 1;
    return i;
}

struct Graph {
    int n = 0, frozen=-1;
    bool paid=false;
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
                int outside = ones(seen) - 2;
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
            if(distance<8)ok &= ~bit(8 - distance);
            ok &= ~bit(16 - distance);
            return;
        }
        if (distance == 15) return;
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
        int length = ones(seen) - 1;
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
    int order = ones(seen);
    if ((order == 4 || order == 8 || order==16) && (g.adj[at] & bit(root))) return true;
    if (order == 16) return false;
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

struct Cache { Mask table[capacity][capacity]; };
static Cache caches[capacity*2];
struct Options {
    const Graph& g;
    int lo, b;
    bool audit;
    std::array<Mask, capacity> known{};
    Cache& cache;
    Mask blocked=0,cannot_freeze=0;
    bool valid=true;
    Options(const Graph& g_, int lo_, int b_, bool audit_, int depth)
        : g(g_), lo(lo_), b(b_), audit(audit_), cache(caches[depth]) {
        Mask high=0, need=0;
        for(int v=0;v<g.n;v++) {
            int d=ones(g.adj[v])+(v==0||v==b ? 2:0);
            if((v==0||v==b) && d>4)valid=false;
            if((v==0||v==b) && d>=4)blocked|=bit(v);
            if(d>=4)high|=bit(v);
            if(d==2)need|=bit(v);
        }
        for(Mask h=high;h;){
            int v=pop(h);
            if(g.adj[v]&high)valid=false;
            blocked |= g.adj[v]&~need;
            cannot_freeze |= g.adj[v];
        }
        if(g.frozen>=0){
            if((high&g.adj[g.frozen]) || !(need&bit(g.frozen)))valid=false;
            blocked|=bit(g.frozen)|(g.adj[g.frozen]&~need);
        }
    }

    Mask lengths(int i, int j) {
        if (!(known[i] & bit(j))) {
            Mask ok = EarTest{g, i, j, lo, b}.allowed();
            if (audit && ok != direct(g, i, j, lo, b))
                throw std::logic_error("ear mask disagreement");
            known[i] |= bit(j);
            known[j] |= bit(i);
            cache.table[i][j] = cache.table[j][i] = ok;
        }
        return cache.table[i][j];
    }

    // Stop counting only once this vertex cannot improve on a previous
    // choice. A vector truncated at 'limit' is never used for branching.
    std::vector<Move> enumerate(int v, std::size_t limit) {
        std::vector<Move> moves;
        for (int j = 0; j < g.n; ++j) if (j != v && !(blocked&bit(j))) {
            Mask vj = lengths(v, j);
            if (vj & bit(1)) {
                moves.push_back({j,-1,0,0,0});
                if (moves.size() == limit) return moves;
            }
            vj &= ~bit(1);
            if (!vj) continue;
            if(!g.paid && g.frozen<0 && j!=0 && j!=b && ones(g.adj[j])==2) for (Mask m=vj;m;) {
                int len=pop(m);
                moves.push_back({j,-2,len,0,0});
                if(moves.size()>=limit)return moves;
            }
            for (int i = 0; i < j; ++i) if (i != v && !(blocked&bit(i))) {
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


std::vector<Mask> rows;
static bool covered(Mask m) {
    for(auto g:rows) if((m&g)==g)return true;
    return false;
}
struct Search {
    int lo,b;
    bool audit;
    long long nodes=0, leaves=0, frozen=0, chords=0, paid=0, tripods=0;
    int order=0,height=0;
    void paths(const Graph& g,int v,Mask seen,Mask& m) {
        if(v==b){
            m|=bit(ones(seen)-1);
            return;
        }
        Mask r=g.adj[v]&~seen;
        while(r){
            int w=pop(r);
            paths(g,w,seen|bit(w),m);
        }
    }
    void visit(const Graph& g,int depth){
        ++nodes;
        order=std::max(order,g.n);
        height=std::max(height,depth);
        if(depth>=capacity*2)throw std::runtime_error("out of stack");
        Options opts(g,lo,b,audit,depth);
        if(!opts.valid)return;
        Mask m=0;
        paths(g,0,1ULL,m);
        if(!(m&bit(b))||(m>>(b+1)))throw std::logic_error("path error");
        if(covered(m)){++leaves;return;}
        int count=0,v=-1;
        std::vector<Move> best;
        for(int i=g.n-1;i>=1;--i){
            if(i==b || ones(g.adj[i])>=3)continue;
            ++count;
            if(i==g.frozen)continue;
            auto moves=opts.enumerate(i,v<0?best.max_size():best.size());
            if(v<0 || moves.size()<best.size()){
                best.swap(moves);v=i;
            }
        }
        if(count<=1){
            std::erase_if(rows,[m](Mask a){return (a&m)==m;});
            rows.push_back(m);
            ++leaves;
            return;
        }
        if(v<0)throw std::logic_error("deficit error");
        if(g.frozen<0 && !(opts.cannot_freeze&bit(v))){
            Graph next=g; next.frozen=v;
            ++frozen;visit(next,depth+1);
        }
        for(auto [i,j,x,y,z]:best){
            Graph next=g;
            if(j==-2){next.ear(v,i,x);next.paid=true;++paid;}
            else if(j==-1){next.edge(v,i);++chords;}
            else{
                int h=next.add();
                next.ear(h,v,x);next.ear(h,i,y);next.ear(h,j,z);
                ++tripods;
            }
            visit(next,depth+1);
        }
    }
    void run(){
        if(b<2||b>25)throw std::logic_error("bad b");
        Graph g;g.add();
        for(int i=1;i<=b;i++){g.add();g.edge(i-1,i);}
        visit(g,0);
        if(nodes!=1+chords+paid+tripods+frozen)throw std::logic_error("ledger");
        std::cout<<b<<" "<<nodes<<" "<<leaves<<" "<<chords<<" "<<paid<<" "<<tripods<<" "<<frozen<<" "<<order<<" "<<height<<" "<<rows.size()<<"\n";
        for(auto a:rows){
            if((a>>b)&1ULL){
                std::cout<<"  through";
                for(int i=2;i<=b;i++)if((a>>i)&1ULL)std::cout<<" "<<i;
                std::cout<<"\n";
            }
        }
        std::cout.flush();
    }
};
int main(int argc,char **argv){
    if(argc!=3)return 2;
    for(int b=2;b<=std::atoi(argv[1]);b++)Search{2,b,b<=std::atoi(argv[2])}.run();
}
