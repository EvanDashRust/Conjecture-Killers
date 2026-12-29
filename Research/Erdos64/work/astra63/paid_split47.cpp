// Paid-side projection for the two-defect circumference comparison.
// See paid_side_search.md, two_defect_circumference.cpp and profile_high.md.
// A paid component of maximum b >= 20 keeps just b. For b <= 19 see profile_high.md.
// The optional parallel mode assigns complete subtrees at depth one and may split them further.
// Using 128-site storage with an abort on overflow does not bound the order
// of a possible completion. A successful run must exhaust all branches.
#include <algorithm>
#include <atomic>
#include <thread>
#include <mutex>
#include <memory>
#include <random>
#include <condition_variable>
#include <deque>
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
    Set fixed; // exactly these bivalents frozen so far
    Set dummy, closed;
    unsigned char extra[cap]{}, width[cap]{};
    // A dummy stands for the ENTIRE off-graph component. Its degree
    // is never tested. Each of its endpoints is already finished.
    int n=0;
    int unallocated() const { return 2-fixed.size()-dummy.size(); }
    void freeze(int x) {
        require(!fixed.has(x) && adj[x].size()==2,"bad freeze");
        fixed.add(x);
        require(unallocated()>=0,"defect budget");
    }
    void seal(int x,int y,int lo,int hi) {
        require(unallocated()>0&&adj[x].size()==2&&adj[y].size()==2,"seal budget");
        require(lo>=2 && lo<=hi && hi<=23, "bad profile");
        int u=add();
        dummy.add(u);closed.add(x);closed.add(y);
        extra[u]=lo-2;width[u]=hi-lo;
        edge(x,u);edge(u,y);
    }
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
        std::printf(" n=%d fixed=%d\n",n,fixed.size());
        std::fflush(stdout);
    }
};

struct Move {
    int y,z,a,b,d; // y<0 fixes the exception, z=-2 pays an outside ear
};
int c;

bool audit=false;
thread_local int floorSpan=0; // lower bound on the cyclic span of any chord
unsigned int jobs=1;
Prices allow[cap+1][20];
constexpr int bands[10][2]={{2,2},{3,4},{4,7},{5,8},{6,15},{7,16},{20,20},{21,21},{22,22},{23,23}};
Prices bandMask(int a,int b) {return (bit(b+1)-bit(a));}
struct Counters {
    unsigned long long calls=0, stop=0, chords=0, tri=0, paid=0, fix=0;
    unsigned long long rows=0,direct=0;
    int order=0, depth=0;
};
thread_local Counters cnt;

// Direct independent comparison with adding the proposed physical ear.
// A violating cycle through a new edge uses the whole new path.
bool new_cycle(const Graph& g, int start, int v, Set seen) {
    if(g.adj[v].has(start)){
        int length=seen.size(), gap=0;
        Set d=g.dummy & seen;
        while(d.any()) {
            int j=d.first();length+=g.extra[j];gap+=g.width[j];
        }
        for(int i=0;i<=gap;i++)if(power(length+i)||length+i>c)return true;
    }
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
thread_local std::vector<Table> table(maxdepth);
struct Task {int start,depth; Graph graph;};
std::deque<Task> todo;
thread_local std::vector<Task> pending;
thread_local unsigned long long budget;


struct Options {
    const Graph& g;
    Table& tab;
    Set all, ready,need,sat,hi,eligible;
    bool valid=true;
    Options(const Graph& a,int dep):g(a),tab(table[dep]) {
        for(int i=0;i<g.n;i++){
            int d=g.adj[i].size();
            all.add(i);
            if(d==2&&!g.dummy.has(i))need.add(i);
            if(d>=4)hi.add(i);
        }
        Set unused=need.minus(g.fixed);
        Set h=hi;
        while(h.any()){
            int x=h.first();
            if((g.adj[x]&hi).any()){valid=false;return;}
            sat.include(g.adj[x].minus(need));
            unused=unused.minus(g.adj[x]);
        }
        Set f=g.fixed;
        while(f.any()){
            int x=f.first();
            if(!need.has(x)||(g.adj[x]&hi).any()||
               (g.adj[x]&g.fixed).any()){valid=false;return;}
            need.drop(x);
            sat.include(g.adj[x].minus(need));
            unused=unused.minus(g.adj[x]);
        }
        sat.include(g.fixed);
        sat.include(g.dummy);
        sat.include(g.closed);
        eligible={};
        if(g.unallocated()>0)eligible=unused;
    }

    void paths64(int v,W left,int d, int w, Prices *row,W& live) const{
        d=std::min(c,d+g.extra[v]);w+=g.width[v];
        row[v]&=allow[d][w];
        if(!row[v])live&=~one(v);
        if(!(live&left))return;
        W next=g.adj[v].low&left;
        while(next) {
            int x=take(next);
            paths64(x,left^one(x),d+1,w,row,live);
        }
    }
    void paths128(int v,Set left,int d, int w, Prices *row,Set&live) const{
        d=std::min(c,d+g.extra[v]);w+=g.width[v];
        row[v]&=allow[d][w];
        if(!row[v])live.drop(v);
        if(!(live&left).any())return;
        Set next=g.adj[v]&left;
        while(next.any()){
            int x=next.first();
            Set sub=left;sub.drop(x);
            paths128(x,sub,d+1,w,row,live);
        }
    }
    Prices price(int i,int j) {
        if(ready.has(i))return tab.p[i][j];
        if(ready.has(j))return tab.p[j][i];
        ++cnt.rows;
        Prices *row=tab.p[i];
        std::fill_n(row,g.n,allow[0][0]);
        Set unvisited=all;unvisited.drop(i);
        Set live=unvisited.minus(sat);
        if(g.n<=64)paths64(i,unvisited.low,0,0,row,live.low);
        else paths128(i,unvisited,0,0,row,live);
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
            if(g.unallocated()>0 && g.adj[y].size()==2){
                for(auto const& r:bands){
                    int lo=r[0],hi=r[1];
                    auto mask=bandMask(lo,hi);
                    if((xy&mask)==mask){
                        moves.push_back({y,-2,lo,hi,0});if(moves.size()>=limit)return;
                    }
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
            n.freeze(x);
            ++cnt.fix;
        }else if(move.z==-1){
            n.edge(x,move.y); ++cnt.chords;
        }else if(move.z==-2){
            n.seal(x,move.y,move.a,move.b);
            ++cnt.paid;
        }else{
            n.tripod(x,move.y,move.z,move.a,move.b,move.d);
            ++cnt.tri;
        }
        if(jobs>1 && cnt.calls>=budget)pending.push_back({floorSpan,depth+1,n});
        else visit(n,depth+1);
    }
}
void row(int len) {
    require(3<=len&&len<=47 && !power(len),"bad length");
    c=len;cnt={};todo.clear();
    for(int d=0;d<=c;d++){
        for(int w=0;w<20;w++) {
            allow[d][w]=0;
            for(int l=1;l<=c/2;l++){
                bool ok=true;
                if(d){
                    for(int j=0;j<=w;j++)
                        if(d+j+l>c||power(d+j+l))ok=false;
                }
                if(ok)allow[d][w]|=bit(l);
            }
        }
    }
    floorSpan=0;
    Graph g{};
    for(int i=0;i<c;i++)g.add();
    for(int i=0;i<c;i++)g.edge(i,(i+1)%c);
    // Start with a shortest-span chord, or sort the gaps of one
    // tripod when there are no chords. This does not fix the two poles.
    Options opt(g,0);
    std::vector<Move> list;
    opt.generate(0,list,list.max_size());
    ++cnt.calls;
    cnt.order=c;
    for(auto move:list) {
        int y=move.y,z=move.z;
        if(y<0)continue;
        Graph h=g;
        if(z==-1){
            if(2*y>c)continue;
            floorSpan=y;h.edge(0,y);++cnt.chords;
        } else if(z>=0){
            if(!(y<=z-y && z-y<=c-z))continue;
            floorSpan=c+1;
            h.tripod(0,y,z,move.a,move.b,move.d);
            ++cnt.tri;
        } else continue;
        if(jobs>1)todo.push_back({floorSpan,1,h});
        else visit(h,1);
    }

    if(!todo.empty()){
        std::mt19937 rng(123);
        std::shuffle(todo.begin(),todo.end(),rng);
        std::vector<std::thread> threads;
        std::vector<Counters> totals(jobs);
        std::size_t issued=todo.size(),done=0;
        unsigned active=0;
        bool fail=false;
        std::mutex io;
        std::condition_variable change;
        unsigned long long calls=0,last=0;
        std::fprintf(stderr, "c=%d initial=%zu workers=%u\n",c,todo.size(),jobs);
        for(unsigned rank=0;rank<jobs;rank++)threads.emplace_back([&,rank]() {
            try {
                for(;;) {
                    Task cur;
                    {
                        std::unique_lock<std::mutex> lock(io);
                        change.wait(lock,[&]{return fail||!todo.empty()||!active;});
                        if (fail||todo.empty())break;
                        cur=todo.back();todo.pop_back();
                        ++active;
                    }
                    floorSpan=cur.start;
                    auto start=cnt.calls;
                    // Once 1500 nodes have been visited, leave every unvisited
                    // sibling on the current DFS stack to a fresh task.
                    budget=start+1500;
                    pending.clear();
                    visit(cur.graph,cur.depth);
                    {
                        std::lock_guard<std::mutex> lock(io);
                        for(const Task& t:pending)todo.push_back(t);
                        issued+=pending.size();
                        --active;
                        ++done;
                        calls+=cnt.calls-start;
                        if(calls-last>=5000000||(!active&&todo.empty())){
                            std::fprintf(stderr,"c=%d completed=%zu/%zu nodes=%llu\n",c,done,issued,calls);
                            std::fflush(stderr);
                            last=calls;
                        }
                    }
                    change.notify_all();
                }
            } catch(const std::exception& e) {
                std::lock_guard<std::mutex> lock(io);
                fail=true;change.notify_all();
                std::fprintf(stderr,"Worker incomplete %s\n",e.what());
            }
            totals[rank]=cnt;
        });
        for(auto& th:threads)th.join();
        require(!fail && !active && todo.empty() && issued==done,"frontier not covered");
        for(const auto& a:totals){
            cnt.calls+=a.calls;cnt.stop+=a.stop;cnt.chords+=a.chords;
            cnt.tri+=a.tri;cnt.paid+=a.paid;cnt.fix+=a.fix;
            cnt.order=std::max(cnt.order,a.order);cnt.depth=std::max(cnt.depth,a.depth);
            cnt.rows+=a.rows;cnt.direct+=a.direct;
        }
    }
    require(cnt.calls==1+cnt.chords+cnt.tri+cnt.paid+cnt.fix,"bad counts");
    std::printf("%d %llu %llu %llu %llu %llu %llu %d %d %llu %llu CLOSED\n",c,cnt.calls,cnt.stop,cnt.chords,cnt.tri,cnt.paid,cnt.fix,cnt.order,cnt.depth,cnt.rows,cnt.direct);
    std::fflush(stdout);
}
}
int main(int argc,char**argv){
    try{
        if(argc!=3&&argc!=4&&argc!=5)
            throw std::runtime_error("arguments: first last [audit_through [threads]]");
        int lo=std::atoi(argv[1]),hi=std::atoi(argv[2]);
        require(lo>=3&&hi>=lo&&hi<=47,"bad range");
        if(argc==5){jobs=std::atoi(argv[4]);require(jobs>0&&jobs<=32,"bad threads");}
        for(int n=lo;n<=hi;n++)if(!power(n)){
            audit=argc>=4&&n<=std::atoi(argv[3]);
            row(n);
        }
    }catch(const std::exception&e){
        std::fprintf(stderr,"INCOMPLETE. %s c=%d calls=%llu\n",e.what(),c,cnt.calls);
        return 1;
    }
    return 0;
}
