// Check the chart search by inserting a physical ear of each length.
#include <cassert>
#include <cstdint>
#include <vector>

namespace {
struct Graph {
    std::vector<std::vector<int>> adj;
    std::vector<unsigned char> seen;
    int a,b,k,cap;
    Graph(int n,int a_,int b_,int k_) :
      adj(n),seen(n),a(a_),b(b_),k(k_),cap(a+2*b-k) {}
    void link(int u,int v) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    int add() {
        adj.emplace_back();
        seen.push_back(0);
        return int(adj.size())-1;
    }
    bool paths(int v,int length,int offset) {
        if(v==2 || v==3) {
            if(length>cap) return false;
            if(seen[5-v]) return true;
            if(v==2 && (length+offset<a || length+2>a+k)) return false;
            if(v==3 && length+offset<b) return false;
        }
        seen[v]=1;
        for(int w:adj[v])
            if(!seen[w] && !paths(w,length+1,offset)) return false;
        seen[v]=0;
        return true;
    }
    bool cycles(int root,int v,int length) {
        seen[v]=1;
        for(int w:adj[v]) {
            if(w==root && (length==3 || length==7)) return false;
            if(!seen[w] && length<7 && !cycles(root,w,length+1)) return false;
        }
        seen[v]=0;
        return true;
    }
};
}

extern "C" uint64_t allowed(int n, int* adj,int i,int j,int a,int b,int k,int md) {
    Graph initial(n,a,b,k);
    for(int u=0;u<n;++u)
        for(int v=u+1;v<n;++v)
            if(adj[u*n+v]) initial.link(u,v);
    assert(initial.cap<64 && i<j);
    uint64_t mask=0;
    for(int l=1;l<=initial.cap;++l) {
        if(l==1 && (adj[i*n+j] || (i==0&&j==1) || (i==2&&j==3))) continue;
        Graph g=initial;
        int prev=i;
        for(int r=1;r<l;++r) {
            int w=g.add();
            g.link(prev,w);
            prev=w;
        }
        g.link(prev,j);
        if(!g.paths(0,0,3-md) || !g.paths(1,0,md)) continue;
        // Restore the triangle and the move to detect lengths two, five and six
        // between the input marks by the cycles through the added root.
        int s=g.add();
        g.link(0,s);
        g.link(1,s);
        int t=g.add();
        g.link(s,t);
        g.link(t,md==1 ? 1 : 0);
        if(g.cycles(i,i,0) && g.cycles(s,s,0)) mask|=uint64_t(1)<<l;
    }
    return mask;
}
