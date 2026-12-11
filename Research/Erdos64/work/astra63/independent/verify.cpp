// Independent enumeration of actual unmarked label groups, G[A] and B contacts.
// See README.md for coverage. All cycle tests use actual vertices of G minus rw.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <string>

using namespace std;
using Mask = uint32_t;
constexpr Mask bit(int x) {return Mask(1)<<x;}
constexpr Mask below(int n) {return bit(n)-1;}
int pop(Mask &a) {int v=countr_zero(a);a &= a-1;return v;}

struct Graph {
    Mask adj[31]{};
    void toggle(int u,int v) {adj[u] ^= bit(v); adj[v] ^= bit(u);}
    // Add all endpoints of simple paths of length 2, 3, or 7 from the start.
    template<int depth> void walk(int v,Mask used,Mask &out) const {
        Mask next=adj[v] & ~used;
        if constexpr(depth==1 || depth==2 || depth==6) out |= next;
        if constexpr(depth<6) while(next) {
            int x=pop(next);
            walk<depth+1>(x,used|bit(x),out);
        }
    }
    Mask legal(int v,Mask candidates) const {
        if (!candidates) return 0;
        Mask bad=bit(v)|adj[v];
        walk<0>(v,bit(v),bad);
        return candidates & ~bad;
    }
    bool insert(int u,int v) {
        if (!legal(u,bit(v))) return false;
        toggle(u,v);
        return true;
    }
};

struct Search {
    int m=0,e=0,maxB=0,req=3;
    int A=0,B=0,cap=0;  // index of first host, first B, first forbidden index
    int p=0,q=0;        // labels with >=2 active hosts, labels with one active host
    int size[6]{},active[6]{},start[6]{};
    vector<int> configurations[7];
    Graph g;
    uint64_t shapes=0,used=0,partial=0,bases=0,nodes=0;
    // Witness output uses indices 0=root, 1..m unmarked labels, then A and B.
    void witness(int n,int mark) const {
        cout<<"OPEN n="<<n<<" m="<<m<<" e="<<e<<" B="<<B<<" w="<<(mark<0?B:mark)<<"\n";
        for(int v=0;v<n;v++) {
            Mask a=g.adj[v];
            cout<<v<<":";
            while(a) cout<<" "<<pop(a);
            cout<<"\n";
        }
    }

    // Choose a batch of unseen neighbors of v from old, then fresh B vertices.
    template<bool fillingA>
    bool batch(int v, int needed, Mask old, int n, int mark) {
        if(!needed) {
            if constexpr(fillingA) return fillA(v+1,n);
            else return fillB(n,mark);
        }
        if (popcount(old)+cap-n<needed) return false;
        while(old) {
            int x=pop(old);
            g.toggle(v,x);
            bool ok=batch<fillingA>(v,needed-1,needed==1?0:g.legal(v,old),n,mark);
            g.toggle(v,x);
            if(ok) return true;
        }
        // An arbitrary number of the required neighbors could still be fresh.
        if (n+needed>cap) return false;
        for(int i=n;i<n+needed;i++) g.toggle(v,i);
        bool ok=batch<fillingA>(v,0,0,n+needed,mark);
        for(int i=n;i<n+needed;i++) g.toggle(v,i);
        return ok;
    }

    bool fillA(int i,int n) {
        partial++;
        while(i<B && popcount(g.adj[i])>=3) i++;
        if (i==B) {
            bases++;
            return fillB(n,-1);
        }
        int need=3-popcount(g.adj[i]);
        auto old=g.legal(i,below(n)^below(B));
        return batch<true>(i,need,old,n,-1);
    }
    bool fillB(int n,int mark) {
        nodes++;
        int best=9999,v=-1,need=-1;
        Mask targets=0;
        for(int i=B;i<n;i++) {
            int k=req-(i==mark)-popcount(g.adj[i]);
            if(k<=0) continue;
            Mask old=g.legal(i,below(n)^below(A));
            int score=popcount(old)+cap-n-k;
            if(score<-(mark<0)) return false;
            if(score<best) {
                best=score; v=i; need=k; targets=old;
            }
        }
        if(v<0) {
            if (n==B) return false; // every nonempty acyclic A has a deficient site
            witness(n,mark);
            return true;
        }
        if(mark<0 && batch<false>(v,need-1,targets,n,v)) return true;
        return batch<false>(v,need,targets,n,mark);
    }

    // The q singly-active labels have a single active site each. Generate
    // their entire positive-degree graph, up to permutations of these labels.
    void prepare(int r) {
        int width=r*(r-1)/2;
        for (int edges=0; edges<(1<<width); edges++) {
            int deg[6]{},k=0,links[6][6]{};
            Graph t;
            for(int i=0;i<r;i++) {
                t.toggle(0,i+1); t.toggle(i+1,r+i+1);
            }
            bool ok=true;
            for(int i=0;i<r;i++) for(int j=0;j<i;j++)
                if(edges&(1<<k++)) {
                    deg[i]++;deg[j]++;links[i][j]=links[j][i]=1;
                    ok &= t.insert(r+i+1,r+j+1);
                }
            if (!ok || find(deg,deg+r,0)!=deg+r) continue;
            // Multiplicities are assigned in all orders after this quotient.
            array<int,6> z{0,1,2,3,4,5};
            do {
                int image=0,shift=0;
                for(int i=0;i<r;i++) for(int j=0;j<i;j++)
                    image|=links[z[i]][z[j]]<<shift++;
                if(image<edges) {ok=false;break;}
            } while(next_permutation(z.begin(),z.begin()+r));
            if(ok) configurations[r].push_back(edges);
        }
    }
    bool singles() {
        for(int edges:configurations[q]) {
            shapes++;
            g=Graph{};
            bool ok=true;
            for(int i=0;i<m;i++) {
                g.toggle(0,i+1);
                for(int j=0;j<size[i];j++) g.toggle(i+1,start[i]+j);
            }
            for(int i=0;i<p;i+=2) for(int j=0;j<active[i];j++)
                ok &= g.insert(start[i]+j,start[i+1]+j);
            int shift=0;
            for(int i=0;i<q;i++) for(int j=0;j<i;j++)
                if(edges&(1<<shift++)) ok &= g.insert(start[p+i],start[p+j]);
            if(!ok) continue;
            used++;
            if(fillA(A,B)) return true;
        }
        return false;
    }
    bool pairs(int i) {
        if(p>6 || m>6 || i>p || (i%2)) throw logic_error("pair index");
        if (i==p) {
            for(int j=p;j<m;j++) active[j]=(j<p+q);
            return singles();
        }
        for(int t=2;t<=min(size[i],size[i+1]);t++) {
            active[i]=active[i+1]=t;
            if (pairs(i+2)) return true;
        }
        return false;
    }
    bool sizes(int i,int remaining,int v) {
        if(i==m) return remaining==0 && pairs(0);
        if(i>=6) throw logic_error("label index");
        start[i]=v;
        for(int extra=0;extra<=remaining;extra++) {
            size[i]=extra+2;
            if(sizes(i+1,remaining-extra,v+size[i])) return true;
        }
        return false;
    }
    bool run() {
        A=1+m;
        B=A+2*m+e;
        cap=B+maxB;
        if (m<2 || m>6 || e<0 || maxB<1 || cap>30 || req<1 || req>3)
            throw runtime_error("arguments out of range");
        for(int r=0;r<=m;r++) prepare(r);
        for (p=0;p<=m;p+=2) for(q=0;q<=m-p;q++)
            if(sizes(0,e,A)) return true;
        return false;
    }
};

int main(int argc,char**argv) {
    if(argc<3||argc>5) {
        cerr<<"usage: verify m excess [maxB [minimum-B-degree]]\n";
        return 2;
    }
    Search s;
    s.m=stoi(argv[1]); s.e=stoi(argv[2]);
    s.maxB=argc>3?stoi(argv[3]):11-s.e;
    if(argc>4) s.req=stoi(argv[4]);
    bool found=s.run();
    cout<<"m="<<s.m<<" e="<<s.e<<" maxB="<<s.maxB<<" req="<<s.req
        <<" shapes="<<s.shapes<<" seeds="<<s.used<<" A_nodes="<<s.partial
        <<" B_starts="<<s.bases<<" B_nodes="<<s.nodes
        <<" result="<<(found?"OPEN":"EXCLUDED")<<"\n";
    return found?1:0;
}
