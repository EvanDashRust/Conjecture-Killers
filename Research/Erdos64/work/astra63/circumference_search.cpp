// Finite reduction for Erdos 64. See circumference_search.md.
// Single-threaded ISO C++20. No dynamic graph library.
// Using 128-site storage with an abort on overflow does not bound the order
// of a possible completion. A successful run must exhaust all branches.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <stdexcept>

namespace {
using W = std::uint64_t;
using Prices = std::uint32_t;
constexpr int cap = 128;
constexpr int maxdepth = 256;
W one(int v) { return W(1) << (v&63); }
Prices bit(int d) { return Prices(1) << d; }
bool power(int d) { return d>=4 && (d&(d-1))==0; }
int take(auto& x) {
    int i=std::countr_zero(x);
    x&=x-1;
    return i;
}
void require(bool t, const char* error) {
    if (!t) throw std::runtime_error(error);
}
struct Set {
    W low=0, high=0;
    bool has(int x) const {return (x<64 ? low : high) & one(x);}
    void add(int x) { (x<64 ? low : high)|=one(x); }
    void drop(int x) { (x<64 ? low : high)&=~one(x); }
    int size() const {return std::popcount(low)+std::popcount(high);}
    bool any() const {return low || high;}
    int first() {return low ? take(low) : 64+take(high);}
    int last() {
        int x=high ? 127-std::countl_zero(high) : 63-std::countl_zero(low);
        drop(x); return x;
    }
    Set operator&(Set b) const {return {low&b.low,high&b.high};}
    Set minus(Set b) const {return {low&~b.low,high&~b.high};}
    void include(Set b) {low|=b.low; high|=b.high;}
};

struct Graph {
    Set adj[cap];
    Set possible; // if not outside or fixed, at least one of these must stay bivalent
    int n=0, fixed=-1;
    bool outside=false;
    int add() {
        require(n<cap, "out of vertex storage");
        return n++;
    }
    void edge(int i,int j) {
        require(i!=j && !adj[i].has(j),"invalid edge");
        adj[i].add(j);adj[j].add(i);
    }
    void ear(int i,int j,int d) {
        for(;d>1;--d) {
            int k=add();edge(i,k);i=k;
        }
        edge(i,j);
    }
    void tripod(int x,int y,int z,int a,int b,int d) {
        int v=add();
        ear(x,v,a);ear(y,v,b);ear(z,v,d);
    }
    void print()const {
        for (int i=0;i<n;i++) {
            Set s=adj[i];
            while(s.any()) {int j=s.first();if(i<j)std::printf(" %d-%d",i,j);}
        }
        std::printf(" n=%d fixed=%d\n",n,fixed);
        std::fflush(stdout);
    }
};

struct Move {
    int y,z,a,b,d; // y<0 fixes the exception, z=-2 pays an outside ear
};
int c;
char mode;
bool audit=false;
int floorSpan=0; // lower bound on the cyclic span of any chord
unsigned long long abortAt=0, report=0;
Prices allow[cap+1], twoMax;
struct Counters {
    unsigned long long calls=0, stop=0, chords=0, tri=0, paid=0, fix=0;
    unsigned long long rows=0,direct=0;
    int order=0, depth=0;
} cnt;

// Direct independent comparison with adding the proposed physical ear.
// A violating cycle through a new edge uses the whole new path.
bool new_cycle(const Graph& g, int start, int v, Set seen) {
    int length=seen.size();
    if (g.adj[v].has(start) && (power(length)||length>c))return true;
    Set a=g.adj[v].minus(seen);
    while(a.any()) {
        int j=a.first();
        Set next=seen;next.add(j);
        if(new_cycle(g,start,j,next))return true;
    }
    return false;
}
Prices literal(const Graph& g,int x,int y){
    Prices ans=0;
    for(int d=1;d<=c/2;d++){
        if(d==1&&g.adj[x].has(y))continue;
        Graph t=g;t.ear(x,y,d);
        int v=d==1?y:g.n;
        Set s;s.add(x);s.add(v);
        if(!new_cycle(t,x,v,s))ans|=bit(d);
        ++cnt.direct;
    }
    return ans;
}

struct Table {
    Prices p[cap][cap];
};
Table table[maxdepth];

struct Options {
    const Graph& g;
    Table& tab;
    Set all, ready,need,sat,hi,eligible;
    bool valid=true;
    Options(const Graph& a,int dep):g(a),tab(table[dep]) {
        for(int i=0;i<g.n;i++){
            int d=g.adj[i].size();
            all.add(i);
            if(d==2)need.add(i);
            if(d>=4)hi.add(i);
        }
        if(mode=='c'){
            if(hi.any())valid=false;
            sat=all.minus(need);
        }else {
            Set h=hi;
            while(h.any()){
                int x=h.first();
                if((g.adj[x]&hi).any()){valid=false;return;}
                sat.include(g.adj[x].minus(need));
            }
            if(g.fixed>=0){
                int x=g.fixed;
                if(!need.has(x)||(g.adj[x]&hi).any()){valid=false;return;}
                need.drop(x);sat.add(x);
                sat.include(g.adj[x].minus(need));
            } else {
                eligible=g.possible&need;
                Set h=hi;
                while(h.any())eligible=eligible.minus(g.adj[h.first()]);
                if(!g.outside&&!eligible.any()){valid=false;return;}
            }
        }
    }

    void paths64(int v,W left,int d, Prices *row,W& live) const{
        row[v]&=allow[d];
        if(!row[v])live&=~one(v);
        if(!(live&left))return;
        W next=g.adj[v].low&left;
        while(next) {
            int x=take(next);
            paths64(x,left^one(x),d+1,row,live);
        }
    }
    void paths128(int v,Set left,int d, Prices *row,Set&live) const{
        row[v]&=allow[d];
        if(!row[v])live.drop(v);
        if(!(live&left).any())return;
        Set next=g.adj[v]&left;
        while(next.any()){
            int x=next.first();
            Set sub=left;sub.drop(x);
            paths128(x,sub,d+1,row,live);
        }
    }
    Prices price(int i,int j) {
        if(ready.has(i))return tab.p[i][j];
        if(ready.has(j))return tab.p[j][i];
        ++cnt.rows;
        Prices *row=tab.p[i];
        std::fill_n(row,g.n,allow[0]);
        Set unvisited=all;unvisited.drop(i);
        Set live=unvisited.minus(sat);
        if(g.n<=64)paths64(i,unvisited.low,0,row,live.low);
        else paths128(i,unvisited,0,row,live);
        for(int z=0;z<g.n;z++)if(z!=i&&!sat.has(z)){
            if(g.adj[i].has(z))row[z]&=~bit(1);
            if(audit){
                Prices check=literal(g,i,z);
                require(row[z]==check, "direct ear discrepancy");
            }
            if(z<c&&i<c&&std::min(std::abs(i-z),c-std::abs(i-z))<floorSpan)
                row[z]&=~bit(1);
        }
        ready.add(i);
        return row[j];
    }

    void generate(int x,std::vector<Move>& moves,std::size_t limit){
        if(eligible.has(x)) {
            moves.push_back({-1,0,0,0,0});if(moves.size()>=limit)return;
        }
        Set rest=all.minus(sat);rest.drop(x);
        while(rest.any()){
            int y=rest.first();
            Prices xy=price(x,y);
            if(xy&bit(1)) {
                moves.push_back({y,-1,1,0,0});if(moves.size()>=limit)return;
                xy&=~bit(1);
            }
            if(!xy)continue;
            if(g.outside){
                for(Prices temp=xy&twoMax;temp;){
                    int len=take(temp);
                    moves.push_back({y,-2,len,0,0});if(moves.size()>=limit)return;
                }
            }
            Set more=rest;
            while(more.any()){
                int z=more.first();
                Prices xz=price(x,z)&~bit(1);
                if(!xz)continue;
                Prices yz=price(y,z)&~bit(1);
                if(!yz)continue;
                for(Prices a=xy;a;){
                    int A=take(a);
                    for(Prices b=xz;b;){
                        int B=take(b);
                        for(int i=1;i<std::min(A,B);++i){
                            int len=A+B-2*i;
                            if(len<=c/2 && (yz&bit(len))){
                                moves.push_back({y,z,i,A-i,B-i});
                                if(moves.size()>=limit)return;
                            }
                        }
                    }
                }
            }
        }
    }
};

void visit(const Graph& g,int depth){
    require(depth<maxdepth,"depth storage");
    ++cnt.calls;
    if(abortAt&&cnt.calls>abortAt)throw std::runtime_error("probe limit");
    if(report&&cnt.calls%report==0){
        std::fprintf(stderr,"c %d %c calls %llu order %d\n",c,mode,cnt.calls,cnt.order);
        std::fflush(stderr);
    }
    cnt.depth=std::max(cnt.depth,depth);cnt.order=std::max(cnt.order,g.n);
    Options opt(g,depth);
    if(!opt.valid){++cnt.stop;return;}
    if(!opt.need.any()){
        g.print(); throw std::runtime_error("candidate with all degrees met");
    }
    Set u=opt.need;
    std::vector<Move> best,moves;
    int x=-1;
    while(u.any()){
        int i=u.last();
        moves.clear();
        opt.generate(i,moves,x==-1 ? moves.max_size():best.size());
        if(moves.empty()){++cnt.stop;return;}
        if(x<0||moves.size()<best.size()){best.swap(moves);x=i;}
        if(depth==0||best.size()==1)break;
    }
    for(auto move:best){
        Graph n=g;
        if(move.y<0){
            n.fixed=x;n.outside=false;
            ++cnt.fix;
        }else if(move.z==-1){
            n.edge(x,move.y); ++cnt.chords;
        }else if(move.z==-2){
            n.ear(x,move.y,move.a);n.outside=false;
            n.possible={};
            for(int j=g.n;j<n.n;j++)n.possible.add(j);
            ++cnt.paid;
        }else{
            n.tripod(x,move.y,move.z,move.a,move.b,move.d);
            if(g.outside)for(int j=g.n;j<n.n;j++)n.possible.add(j);
            ++cnt.tri;
        }
        visit(n,depth+1);
    }
}
void row(int len,char kind) {
    require(3<=len&&len<=39 && !power(len),"bad length");
    require(kind=='a'||kind=='b'||kind=='c',"bad kind");
    c=len;mode=kind;cnt={};
    for(int d=0;d<=cap;d++){
        allow[d]=0;
        for(int l=1;l<=c/2;l++)if(!d || (d+l<=c&&!power(d+l)))allow[d]|=bit(l);
    }
    twoMax=0;
    for(int l=2;l<=c-20;l++)twoMax|=bit(l);
    floorSpan=0;
    Graph g{};
    for(int i=0;i<c;i++)g.add();
    for(int i=0;i<c;i++)g.edge(i,(i+1)%c);
    if(kind=='a'){
        g.fixed=0;visit(g,0);
    }else{
        g.outside=(kind=='b');
        // No original cycle site will be the sole exception.
        Options opt(g,0);
        std::vector<Move> list;
        opt.generate(0,list,list.max_size());
        ++cnt.calls;
        cnt.order=c;
        for(auto move:list) {
            int y=move.y,z=move.z;
            Graph h=g;
            if(z==-1){
                if(2*y>c)continue;
                floorSpan=y;h.edge(0,y);++cnt.chords;
            } else if(z>=0){
                if(!(y<=z-y && z-y<=c-z))continue;
                floorSpan=c+1;
                h.tripod(0,y,z,move.a,move.b,move.d);
                if(h.outside)for(int i=c;i<h.n;i++)h.possible.add(i);
                ++cnt.tri;
            } else continue;
            visit(h,1);
        }
    }
    require(cnt.calls==1+cnt.chords+cnt.tri+cnt.paid+cnt.fix,"bad counts");
    std::printf("%d %c %llu %llu %llu %llu %llu %llu %d %d %llu %llu CLOSED\n",c,mode,cnt.calls,cnt.stop,cnt.chords,cnt.tri,cnt.paid,cnt.fix,cnt.order,cnt.depth,cnt.rows,cnt.direct);
    std::fflush(stdout);
}
}
int main(int argc,char**argv){
    try{
        if(argc!=4&&argc!=5&&argc!=7)
            throw std::runtime_error("arguments: first last kind [audit_min_through [limit report]]");
        int lo=std::atoi(argv[1]),hi=std::atoi(argv[2]);
        require(lo>=3&&hi>=lo&&hi<=39,"bad range");
        if(argc==7){abortAt=std::strtoull(argv[5],nullptr,10);report=std::strtoull(argv[6],nullptr,10);}
        for(int n=lo;n<=hi;n++)if(!power(n)){
            audit=argc>=5 && n<=std::atoi(argv[4]);
            row(n,argv[3][0]);
        }
    }catch(const std::exception&e){
        std::fprintf(stderr,"INCOMPLETE. %s c=%d mode=%c calls=%llu\n",e.what(),c,mode,cnt.calls);
        return 1;
    }
    return 0;
}
