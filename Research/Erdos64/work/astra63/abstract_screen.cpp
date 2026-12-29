// Necessary local conditions for unit / [l,2l+1] avoidance. C++20.
// Reads graph6 lines with n<=31, m<=63. Survivors require further checks.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using Bits = std::uint64_t;
using Dom = std::uint32_t;
constexpr Dom bare = 1U << 16, active = bare-1;
using Domains = std::array<Dom,64>;
Dom good[32][32];
static bool power(int k) { return k >= 4 && !(k & (k-1)); }
static void init() {
    // k is logical length, a active count, S=sum(l-1). A label l=1 can
    // be replaced by bare throughout, so S>=a. The preceding power is
    // S+h with floor(k/2)+1+a <= h <= k-1. Modulo 16, only powers below
    // 16 need a second test. The resulting domains are overestimates.
    for (int k=3; k<32; ++k)
        for (int a=1; a<=k; ++a)
            for (int h=k/2+1+a; h<k; ++h) {
                good[k][a] |= 1U << ((-h)&15);
                for (int p : {2,4,8})
                    if (p-h>=a) good[k][a] |= 1U << (p-h);
            }
}

static Dom plus(Dom x, Dom y) {
    if (!x || !y) return 0;
    if (x==active || y==active) return active;
    Dom z=0;
    while (x) {
        int i=std::countr_zero(x);
        x &= x-1;
        z |= (y<<i | y>>(16-i)) & active;
    }
    return z;
}

static Dom filter(Dom x, Dom other, Dom target) {
    Dom z=0;
    while (x) {
        int i=std::countr_zero(x);
        x &= x-1;
        if (target & (other<<i | other>>(16-i))) z |= 1U<<i;
    }
    return z;
}

static long long nodes=0, graphs=0, passed=0, tested=0;
static bool full=false;
static int permitted_defects=2;
struct Instance {
    int n=0,m=0;
    Dom adj[32]{};
    int eid[32][32];
    std::array<std::vector<Bits>,32> cycles;
    Bits support=0;
    int labels[64]{};
    void load(const char *g) {
        n=g[0]-63;
        assert(n>=3 && n<=31);
        for (int j=1,k=0; j<n; ++j)
            for (int i=0; i<j; ++i,++k)
                if (((g[1+k/6]-63)>>(5-k%6))&1) {
                    assert(m<63);
                    eid[i][j]=eid[j][i]=m++;
                    adj[i]|=1U<<j;
                    adj[j]|=1U<<i;
                }
    }
    bool bounds(bool minimal) const {
        int def=0;
        for (int v=0;v<n;++v) {
            int d=std::popcount(adj[v]);
            if (d<2) return false;
            def += d==2;
            if (minimal && d>=4)
                for (Dom a=adj[v];a;a&=a-1)
                    if (std::popcount(adj[std::countr_zero(a)])>=4) return false;
        }
        return def<=permitted_defects;
    }
    void dfs(int root,int first,int v,Dom visited,Bits edges,int len,int cutoff) {
        if (len>=2 && v>first && ((adj[v]>>root)&1))
            cycles[len+1].push_back(edges | (1ULL<<eid[root][v]));
        if (len+1>=cutoff) return;
        Dom rest=adj[v] & ~visited & ~((1U<<(root+1))-1);
        for (;rest;rest&=rest-1) {
            int w=std::countr_zero(rest);
            dfs(root,first,w,visited|(1U<<w),edges|(1ULL<<eid[v][w]),len+1,cutoff);
        }
    }
    void list(int cutoff) {
        for (int i=0;i<n;++i)
            for (Dom x=adj[i] & ~((1U<<(i+1))-1);x;x&=x-1) {
                int j=std::countr_zero(x);
                dfs(i,j,j,(1U<<i)|(1U<<j),1ULL<<eid[i][j],1,cutoff);
            }
    }
    // Generalized arc consistency for cycles of at most eight slots.
    static bool local(Bits c,int k,Domains &dom,bool &changed) {
        int id[8], z=0;
        Dom force=0, out[8]{};
        for (;c;c&=c-1) {
            int i=std::countr_zero(c);
            if (dom[i]==bare) continue;
            id[z]=i;
            if (!(dom[i]&bare)) force |= 1U<<z;
            ++z;
        }
        int cap=(k-3)/2;
        if (std::popcount(force)>cap) return false;
        Dom no_bare=(!power(k) && force==0) ? 0 : ((1U<<z)-1);
        bool any=!power(k) && force==0;
        if (cap>=1) for (int i=0;i<z;++i) {
            Dom u=1U<<i;
            if (!(force & ~u)) {
                Dom v=dom[id[i]] & good[k][1];
                if (v) {
                    out[i]|=v;
                    no_bare &= u;
                    any=true;
                }
            }
            if (cap<2) continue;
            for (int j=0;j<i;++j) {
                Dom pair=u|(1U<<j);
                if (force & ~pair) continue;
                Dom a=dom[id[i]]&active, b=dom[id[j]]&active;
                Dom aa=filter(a,b,good[k][2]);
                if (!aa) continue;
                out[i]|=aa;
                out[j]|=filter(b,a,good[k][2]);
                no_bare &= pair;
                any=true;
            }
        }
        if (!any) return false;
        for (int i=0;i<z;++i) {
            if (!(no_bare & (1U<<i))) out[i]|=bare;
            Dom next=out[i]&dom[id[i]];
            if (!next) return false;
            if (next!=dom[id[i]]) {
                dom[id[i]]=next;
                changed=true;
            }
        }
        return true;
    }
    bool search(Domains dom,int cutoff) {
        ++nodes;
        bool change;
        do {
            change=false;
            for (int k=3;k<=std::min(8,cutoff);++k)
                for (Bits edges:cycles[k])
                    if (!local(edges,k,dom,change)) return false;
        } while(change);

        Bits fixed=0,optional=0;
        for (int i=0;i<m;++i) {
            if (!(dom[i]&bare)) fixed|=1ULL<<i;
            else if (dom[i]&active) optional|=1ULL<<i;
        }
        Bits branch=~0ULL;
        for (int k=3;k<=cutoff;++k) for (Bits edges:cycles[k]) {
            Bits hit=edges&fixed;
            int a=std::popcount(hit);
            if (2*a>k-3) return false;
            if (!a && !power(k)) continue;
            if (a) {
                Dom sums=1;
                for (Bits w=hit; w; w&=w-1)
                    sums=plus(sums, dom[std::countr_zero(w)]);
                if (sums&good[k][a]) continue;
            }
            Bits need=edges&optional;
            if (!need) return false;
            if (std::popcount(need)<std::popcount(branch)) branch=need;
        }
        if (branch==~0ULL) {
            if (full && cutoff>8) {
                // Try one positive representative (1..16) for each chosen
                // edge. Every true solution satisfies the reduced test.
                for (int i=0;i<m;++i) {
                    labels[i]=0;
                    if ((fixed>>i)&1)
                        labels[i]=dom[i]==1U ? 16 : std::countr_zero(dom[i]&~1U);
                }
                for(int k=3;k<=cutoff;++k) for(Bits edges:cycles[k]) {
                    Bits hit=edges&fixed;
                    if (!hit) continue;
                    int a=std::popcount(hit),T=0;
                    for(Bits w=hit;w;w&=w-1) T+=labels[std::countr_zero(w)];
                    int lo=T+k/2+1+a, hi=T+k-1;
                    int next=lo<=16 ? (int)std::bit_ceil((unsigned)lo) : ((lo+15)/16)*16;
                    if (next<=hi) continue;
                    int best=-1, size=18;
                    for(Bits w=edges;w;w&=w-1) {
                        int j=std::countr_zero(w);
                        int choices=std::popcount(dom[j]);
                        if (choices>1 && choices<size) {
                            best=j;
                            size=choices;
                        }
                    }
                    if (best<0) return false;
                    Dom value=labels[best] ? 1U<<(labels[best]&15) : bare;
                    Domains trial=dom;
                    trial[best]=value;
                    if (search(trial,cutoff)) return true;
                    dom[best]&=~value;
                    return search(dom,cutoff);
                }
            }
            support=fixed;
            return true;
        }
        // First chosen member of a necessary nonempty set.
        for (;branch;branch&=branch-1) {
            int i=std::countr_zero(branch);
            dom[i]&=active;
            if (search(dom,cutoff)) return true;
            dom[i]=bare;
        }
        return false;
    }
};

int main(int argc,char**argv) {
    init();
    int cutoff=argc>1?std::atoi(argv[1]):16;
    bool minimal=argc>2 && !std::strcmp(argv[2],"minimal");
    full=argc>3 && !std::strcmp(argv[3],"full");
    if (argc>4) permitted_defects=std::atoi(argv[4]);
    assert(3<=cutoff && cutoff<32);
    char g6[256];
    while (std::fgets(g6,sizeof g6,stdin)) {
        g6[std::strcspn(g6,"\r\n")]=0;
        if (g6[0]<'B') continue;
        ++graphs;
        Instance G;
        G.load(g6);
        if (!G.bounds(minimal)) continue;
        ++tested;
        G.list(std::min(8,cutoff));
        Domains start;
        start.fill(active|bare);
        if (!G.search(start,std::min(8,cutoff))) continue;
        if (cutoff>8) {
            for (auto& row:G.cycles) row.clear();
            G.list(cutoff);
            if (!G.search(start,cutoff)) continue;
        }
        ++passed;
        std::printf("%s %llu", g6,(unsigned long long)G.support);
        if (full && cutoff>8) for(int i=0;i<G.m;++i)
            if(G.labels[i]) std::printf(" %d:%d",i,G.labels[i]);
        std::printf("\n");
    }
    std::fprintf(stderr,"input %lld tested %lld possible %lld nodes %lld\n",
                 graphs,tested,passed,nodes);
}
