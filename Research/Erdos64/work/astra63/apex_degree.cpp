#define CHECK_ROWS
// Adapted from cap_order.cpp. The temporary apex is vertex zero.
// C++20, one thread. Root circumference b+1, order limit includes apex.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <stdexcept>
#include <vector>

namespace {
using W=std::uint64_t;
using Count=unsigned long long;
constexpr int capacity=64;
W bit(int d){return W(1)<<d;}
int first(W& x){int v=std::countr_zero(x);x&=x-1;return v;}
int last(W& x){int v=63-std::countl_zero(x);x^=bit(v);return v;}
bool power(int d){return d>=4&&!(d&(d-1));}
void check(bool ok,const char* msg){if(!ok)throw std::logic_error(msg);}

int b,limit,physical_max,degree;
W valid[2][capacity];

struct Graph{
    W adj[capacity]{};
    int n=0;
    int add(){check(n<capacity,"storage");return n++;}
    void edge(int x,int y){
        check(x!=y&&!(adj[x]&bit(y)),"not simple");
        adj[x]|=bit(y);adj[y]|=bit(x);
    }
    void ear(int x,int y,int d){
        for(;d>1;--d){
            int z=add();edge(x,z);x=z;
        }
        edge(x,y);
    }
};
struct Move{
    int y,z,a,d,e;
};
struct Stats{
    Count nodes=0,leaves=0,chords=0,tripods=0,rows=0,complete=0;
    int depth=0,n=0;
} cnt;
Count report=0;
struct Table{W price[capacity][capacity];};
Table tables[128];

struct Options{
    const Graph& g;
    Table& t;
    W possible;
    W ready=0;
    W start;
    int bound;
    Options(const Graph& a,int depth,W need):g(a),t(tables[depth]),possible(need){
        bound=std::min(b,limit+1-g.n);
        check(1<=bound&&bound<63,"shift");
        start=bit(bound+1)-2;
    }

    // Physical paths never use zero. In a graph on at most limit
    // sites including zero no physical power exceeds physical_max.
    void short_paths(int v,W unused,int len,W* row,W& live) const {
        row[v]&=valid[0][len];
        if(!row[v])live&=~bit(v);
        if(len+1>=physical_max||!(unused&live))return;
        W next=g.adj[v]&unused;
        while(next&&(unused&live)){
            int y=first(next);
            short_paths(y,unused^bit(y),len+1,row,live);
        }
    }

    // Track the degrees zero, one and two in {v} plus the unused
    // vertices. A nonempty continuation can use no isolate and at
    // most one unused leaf, its last vertex.
    void paths(int v,W unused,int len,bool marked,W* row,W& live,W low0,W low1,W low2) const {
        row[v]&=valid[marked][len];
        if(!row[v])live&=~bit(v);
        if(!(unused&live))return;
        W next=g.adj[v]&unused;
        if(!next)return;
        int cost=std::popcount(low0)+std::max(0,std::popcount(low1&unused)-1);
        if(g.n-1-cost+bound<=b+1 ||
           (!marked&&((low0&1)||((low1&1)&&!(live&1))))){
            if(marked||len+1>=physical_max)return;
            next&=~W(1);
            while(next&&(unused&live)){
                int y=first(next);
                short_paths(y,unused&~(bit(y)|W(1)),len+1,row,live);
            }
            return;
        }
        W z0=(low0|(low1&next))&unused;
        W z1=((low1&~next)|(low2&next))&unused;
        W z2=((low2&~next)|(next&~(low1|low2)))&unused;
        // Only the apex may have old residual degree above three.
        if((next&1) && std::popcount(g.adj[0]&unused)>2)z2&=~W(1);
        while(next&&(unused&live)){
            int y=first(next);
            paths(y,unused^bit(y),len+1,marked||!y,row,live,z0,z1,z2);
        }
    }
#ifdef CHECK_ROWS
    void reference(int v,W unused,int len,bool marked,W* row,W& live) const {
        row[v]&=valid[marked][len];
        if(!row[v])live&=~bit(v);
        if(!(unused&live))return;
        W next=g.adj[v]&unused;
        while(next&&(unused&live)){
            int y=first(next);
            reference(y,unused^bit(y),len+1,marked||!y,row,live);
        }
    }
#endif
    W get(int x,int y){
        if(ready&bit(x))return t.price[x][y];
        if(ready&bit(y))return t.price[y][x];
        ++cnt.rows;
        W* row=t.price[x];
        std::fill_n(row,g.n,start);
        W nbr=g.adj[x];
        while(nbr)row[first(nbr)]&=~bit(1);
        W live=possible&~bit(x);
        W unused=(bit(g.n)-1)^bit(x);
#ifdef CHECK_ROWS
        W test[capacity];
        std::copy_n(row,g.n,test);
        W live2=live;
#endif
        W initial=(possible&~W(1))|W(std::popcount(g.adj[0])==2);
        paths(x,unused,0,!x,row,live,0,0,initial);
#ifdef CHECK_ROWS
        if(cnt.rows%65537==1 || b<11){
            reference(x,unused,0,!x,test,live2);
            for(W p=possible^bit(x);p;){
                int y=first(p);
                check(test[y]==row[y],"mask discrepancy");
            }
        }
#endif
        ready|=bit(x);
        return row[y];
    }
    void moves(int x,std::vector<Move>& out,std::size_t cap){
        W later=possible^bit(x);
        while(later){
            int y=first(later);
            W a=get(x,y);
            if(a&2){
                out.push_back({y,-1,1,0,0});
                if(out.size()>=cap)return;
                a&=~W(2);
            }
            if(!a)continue;
            W third=later;
            while(third){
                int z=first(third);
                W d=get(x,z)&~W(2);
                if(!d)continue;
                W e=get(y,z)&~W(2);
                if(!e)continue;
                for(W f=a;f;){
                    int A=first(f);
                    for(W h=d;h;){
                        int B=first(h);
                        // Three positive arms of lengths i,A-i,B-i use
                        // A+B-i-2 sites. No larger graph is in this test.
                        for(int i=std::max(1,g.n+A+B-2-limit);i<std::min(A,B);++i){
                            int p=A+B-2*i;
                            if(p<=bound&&(e&bit(p))){
                                out.push_back({y,z,i,A-i,B-i});
                                if(out.size()>=cap)return;
                            }
                        }
                    }
                }
            }
        }
    }
};

void solve(const Graph& g,int depth){
    ++cnt.nodes;
    if(report&&cnt.nodes%report==0){
        std::fprintf(stderr,"%d %llu %d\n",b,cnt.nodes,cnt.n);
        std::fflush(stderr);
    }
    check(g.n<=limit&&depth<128,"state bound");
    cnt.depth=std::max(cnt.depth,depth);cnt.n=std::max(cnt.n,g.n);
    W need=0;
    for(int i=0;i<g.n;i++){
        int d=std::popcount(g.adj[i]);
        int goal=i?3:degree;
        check(d>=2&&d<=goal,"degree");
        if(d<goal)need|=bit(i);
    }
    if(!need){
        ++cnt.complete;
        std::printf("G %d %d",b+1,g.n);
        for(int i=0;i<g.n;++i)
            std::printf(" %llu",(Count)g.adj[i]);
        std::printf("\n");
        std::fflush(stdout);
        return;
    }
    Options opt(g,depth,need);
    std::vector<Move> best,out;
    W test=need;
    int x=-1;
    while(test){
        int i=last(test);
        out.clear();
        opt.moves(i,out,x<0?out.max_size():best.size());
        if(out.empty()){++cnt.leaves;return;}
        if(x<0||out.size()<best.size()){best.swap(out);x=i;}
    }
    for(auto [y,z,a,d,e]:best){
        Graph r=g;
        if(z<0){
            ++cnt.chords;r.edge(x,y);
        }else{
            ++cnt.tripods;
            int v=r.add();
            r.ear(v,x,a);r.ear(v,y,d);r.ear(v,z,e);
        }
        solve(r,depth+1);
    }
}

void run(int len){
    b=len-1;cnt={};
    Graph g{};
    for(int i=0;i<=b;++i)g.add();
    for(int i=0;i<=b;++i)g.edge(i,(i+1)%(b+1));

    for(int i=0;i<capacity;++i){
        valid[0][i]=valid[1][i]=0;
        for(int j=1;j<=b;++j){
            if(!i||!power(i+j))valid[0][i]|=bit(j);
            if(i+j<=b+1)valid[1][i]|=bit(j);
        }
    }
    solve(g,0);
    check(cnt.nodes==1+cnt.chords+cnt.tripods,"tree");
    std::printf("T %d %d %d %llu %llu %llu %llu %llu %llu %d %d CLOSED\n",degree,limit,b+1,cnt.nodes,cnt.leaves,cnt.chords,cnt.tripods,cnt.rows,cnt.complete,cnt.depth,cnt.n);
    std::fflush(stdout);
}
}

int main(int argc,char** argv){
    try{
        check(argc==5||argc==6,"usage: first last order degree [report]");
        int lo=std::atoi(argv[1]),hi=std::atoi(argv[2]);
        limit=std::atoi(argv[3]);
        physical_max=std::bit_floor(unsigned(limit-1));
        degree=std::atoi(argv[4]);
        check(3<=degree&&degree<=8,"apex degree");
        if(argc==6)report=std::strtoull(argv[5],nullptr,10);
        check(4<=lo&&lo<=hi&&hi<=limit&&limit<=62,"arguments");
        for(int i=lo;i<=hi;++i)run(i);
    }catch(const std::exception& e){
        std::fprintf(stderr,"INCOMPLETE %s at %d after %llu calls\n",e.what(),b,cnt.nodes);
        return 1;
    }
}
