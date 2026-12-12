// Seek a simple graph with minimum degree 3 and two nonincident marked
// edges on a common cycle. See two_marks_search.md. C++20.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

using Mask = uint32_t;
static Mask bit(int x) { return Mask(1) << x; }
static int pop_first(Mask &m) {
    int x = std::countr_zero(m);
    m &= m-1;
    return x;
}
struct Search {
    Mask adj[31]{}, marked[31]{}, rail[2]{};
    int cap, length;
    uint64_t nodes=0, probes=0;

    void toggle(int x,int y) {
        adj[x]^=bit(y);
        adj[y]^=bit(x);
    }

    // Enumerate all old simple paths from x to t. An added edge closes
    // each to a cycle. Counter k records prefix length, z counts marks.
    bool probe(int x,int t,Mask seen,int k,int z,Mask &menu) const {
        Mask avail=adj[x]&~seen;
        if (avail&bit(t)) {
            int l=k+2, count=z+bool(marked[x]&bit(t));
            if (count==0 && (l==4 || l==8)) return false;
            if (count==2) {
                Mask d=bit(l);
                if (l<length || ((d<<1 | d<<2 | d>>1 | d>>2)&menu))
                    return false;
                menu|=d;
            }
            avail^=bit(t);
        }
        while (avail) {
            int y=pop_first(avail);
            if (!probe(y,t,seen|bit(y),k+1,z+bool(marked[x]&bit(y)),menu))
                return false;
        }
        return true;
    }

    // Old endpoints of simple unmarked paths with length 3 or 7.
    template<int d> Mask banned(int x,Mask seen) const {
        Mask avail=adj[x]&~seen&~marked[x];
        if constexpr (d==6) return avail;
        else {
            Mask bad=d==2?avail:0;
            while (avail) {
                int y=pop_first(avail);
                bad|=banned<d+1>(y,seen|bit(y));
            }
            return bad;
        }
    }

    Mask candidates(int x,int n) const {
        Mask ok=(bit(n)-1)&~adj[x]&~bit(x);
        if (x<length) ok&=~rail[bool(bit(x)&rail[1])];
        else for (Mask r:rail) if (adj[x]&r) ok&=~r;
        return ok&~banned<0>(x,bit(x));
    }

    // A degree-one site gets two new neighbors in increasing order.
    // pending is the site after choosing its first new neighbor.
    void search(int n,Mask menu,int pending=-1,int lower=0) {
        ++nodes;
        int x=-1,best=100;
        Mask target=0;
        for (int i=0;i<n;i++) {
            int need=3-std::popcount(adj[i]);
            if (need<=0) continue;
            Mask ok=candidates(i,n);
            if (i==pending) ok&=~(bit(lower)-1);
            int slack=std::popcount(ok)+cap-n-need;
            if (slack<0) return;
            if ((pending<0 || pending==i) && slack<best) {
                x=i;
                best=slack;
                target=ok;
            }
        }
        if (x<0) {
            std::printf("UNRESOLVED n=%d menu=%u\n",n,menu);
            for (int i=0;i<n;i++) {
                std::printf("%d",i);
                Mask a=adj[i];
                while (a) std::printf(" %d",pop_first(a));
                std::puts("");
            }
            std::exit(1);
        }
        int next=std::popcount(adj[x])==1?x:-1;
        while (target) {
            int y=pop_first(target);
            Mask update=menu;
            ++probes;
            if (!probe(x,y,bit(x),0,0,update)) continue;
            toggle(x,y);
            search(n,update,next,y+1);
            toggle(x,y);
        }
        if (n<cap) {
            toggle(x,n);
            search(n+1,menu,next,n+1);
            toggle(x,n);
        }
    }

    void run(int bound,int l,int a) {
        cap=bound;
        length=l;
        rail[0]=bit(a+1)-1;
        rail[1]=(bit(l)-1)^rail[0];
        for (int i=0;i<l-1;i++) if (i!=a) toggle(i,i+1);
        toggle(0,a+1);
        marked[0]=bit(a+1);
        marked[a+1]=bit(0);
        toggle(a,l-1);
        marked[a]=bit(l-1);
        marked[l-1]=bit(a);
        search(l,bit(l));
    }
};

int main(int argc,char **argv) {
    if (argc!=2) return 2;
    int n=std::atoi(argv[1]);
    if (n<4 || n>30) return 2;
    uint64_t calls=0, probes=0;
    for (int l=4;l<=n;l++) for (int a=1;2*a<=l-2;a++) {
        Search s;
        s.run(n,l,a);
        calls+=s.nodes;
        probes+=s.probes;
        std::printf("L=%d a=%d nodes=%llu probes=%llu\n",l,a,
          (unsigned long long)s.nodes,(unsigned long long)s.probes);
        std::fflush(stdout);
    }
    std::printf("closed through %d with %llu nodes and %llu probes\n",
          n,(unsigned long long)calls,(unsigned long long)probes);
}
