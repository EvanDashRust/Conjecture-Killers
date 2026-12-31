// Marked leaf test in a finite square, octagon and dyadic-free block.
// Also charge maximal frozen bivalent chains and propagate forbidden high endpoints.
// All storage and diagnostic bounds cause a failure, never a closed row.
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
    Set marks, pure;
    int spare=-1, n=0;
    bool noRimMarks=false;
    void freeze(int x,bool real) {
        require(!pure.has(x) && adj[x].size()==2 && spare!=x && !marks.has(x),"bad freeze");
        if(real) marks.add(x);
        else {require(spare==-1,"two spares"); spare=x;}
    }
    int add(bool hard=false) {
        require(n<cap, "out of vertex storage");
        if(hard)pure.add(n);
        return n++;
    }
    void edge(int i,int j) {
        require(i!=j && !adj[i].has(j),"invalid edge");
        adj[i].add(j);adj[j].add(i);
    }
    void ear(int i,int j,int d,bool hard=false) {
        for(;d>1;--d) {
            int k=add(hard);edge(i,k);i=k;
        }
        edge(i,j);
    }
    void tripod(int x,int y,int z,int a,int b,int d) {
        int v=add(true);
        ear(x,v,a,true);ear(y,v,b,true);ear(z,v,d,true);
    }
    void paid(int x,int y,int a,int b,bool real) {
        int v=add();
        ear(x,v,a);ear(y,v,b);
        freeze(v,real);
    }
    void print()const {
        for (int i=0;i<n;i++) {
            Set s=adj[i];
            while(s.any()) {int j=s.first();if(i<j)std::printf(" %d-%d",i,j);}
        }
        std::printf(" n=%d fixed=%d\n",n,marks.size());
        std::fflush(stdout);
    }
};

struct Move {
    int y,z,a,b,d;
};
int c;
bool audit=false;
thread_local int floorSpan=0;
unsigned int jobs=1;
Prices allow[cap+1], forbidMark[cap+1];
struct Counters {
    unsigned long long calls=0, stop=0, chords=0, tri=0, paid=0, fix=0;
    unsigned long long rows=0,direct=0;
    int order=0, depth=0;
};
thread_local Counters cnt;

struct Table {
    Prices p[cap][cap];
};
thread_local std::vector<Table> table(maxdepth);
struct Task {int start,depth; Graph graph;};
std::deque<Task> todo;
thread_local std::vector<Task> pending;
thread_local unsigned long long budget;



unsigned long long runlimit=0;
bool compatible(const Graph& g,int start, int v, int d, int l,Set seen) {
    if(g.adj[v].has(start)&&v!=start){
        if(d+1+l>c||power(d+1+l))return false;
    }
    Set r=g.adj[v].minus(seen);
    while(r.any()){
        int x=r.first();
        Set t=seen;t.add(x);
        if(!compatible(g,start,x,d+1,l,t))return false;
    }
    return true;
}

struct Options {
    const Graph& g;
    Table& tab;
    Set all,ready,need,sat,hi,eligible;
    // A bivalent chain missing the spare cannot join two high sites.
    // One through the spare cannot touch even one high site.
    // Both implications hold before endpoints are classified.
    bool valid=true;
    Prices possible[cap];
    template<class V> bool markWalk(int u,V unseen,V target,int lev){
        if constexpr(std::is_same_v<V,W>){
            if((target&one(u))&&(forbidMark[lev]&1))return false;
        }else if(target.has(u)&&(forbidMark[lev]&1))return false;
        possible[u]&=~forbidMark[lev];
        if constexpr(std::is_same_v<V,W>){
            W near=g.adj[u].low&unseen;
            while(near){
                int j=take(near);
                if(!markWalk(j,unseen^one(j),target,lev+1))return false;
            }
        }else{
            Set near=g.adj[u]&unseen;
            while(near.any()){
                int j=near.first();Set z=unseen;z.drop(j);
                if(!markWalk(j,z,target,lev+1))return false;
            }
        }
        return true;
    }
    Options(const Graph& a,int dep):g(a),tab(table[dep]){
        for(int i=0;i<g.n;i++){
            int d=g.adj[i].size();
            all.add(i);
            if(d==2 && !g.marks.has(i) && g.spare!=i)need.add(i);
            if(d>=4)hi.add(i);
            possible[i]=~Prices(0);
        }
        Set h=hi;
        while(h.any()) {
            int v=h.first();
            if((g.adj[v]&hi).any() || (g.spare>=0&&g.adj[v].has(g.spare))){valid=false;return;}
            sat.include(g.adj[v].minus(need));
        }
        sat.include(g.marks);
        if(g.spare>=0){sat.add(g.spare);sat.include(g.adj[g.spare].minus(need));}
        Set frozen=g.marks;
        if (g.spare>=0) frozen.add(g.spare);
        Set unseen=frozen;
        while(unseen.any()){
            int v=unseen.first();
            Set ends=g.adj[v];
            int a=ends.first(),b=ends.first();
            bool sp=(v==g.spare);
            auto walk=[&](int cur){
                int prev=v;
                while(frozen.has(cur)){
                    if(cur==v)return -1; // the whole cycle is frozen
                    sp|=cur==g.spare;
                    unseen.drop(cur);
                    Set nx=g.adj[cur]; nx.drop(prev);
                    prev=cur;cur=nx.first();
                }
                return cur;
            };
            a=walk(a);if(a<0)break;
            b=walk(b);
            require(b>=0,"unmatched frozen chain");
            if(a==b)continue; // leave a lone residual cycle vertex to the ordinary test
            if(sp || hi.has(a)){
                if(hi.has(b)){valid=false;return;}
                if(g.adj[b].size()>=3)sat.add(b);
            }
            if(sp || hi.has(b)){
                if(hi.has(a)){valid=false;return;}
                if(g.adj[a].size()>=3)sat.add(a);
            }
        }
        eligible=need.minus(g.pure);
        Set f=g.marks;
        while(f.any()){
            int x=f.first();
            Set r=all;r.drop(x);
            if((g.adj[x]&hi).size()==2){valid=false;return;}
            if(!(g.n<=64 ? markWalk(x,r.low,f.low,0) : markWalk(x,r,f,0))){valid=false;return;}
        }
    }
    void paths64(int v,W left,int d,Prices* row,W& live) const{
        row[v]&=allow[d];
        if(!row[v])live&=~one(v);
        if(!(live&left))return;
        W next=g.adj[v].low&left;
        while(next){
            int x=take(next);
            paths64(x,left^one(x),d+1,row,live);
        }
    }
    void paths128(int v,Set left,int d,Prices* row,Set&live) const{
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
    Prices price(int i,int j){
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
                Prices expected=0;
                for(int d=1;d<=c/2;d++){
                    if(d==1&&g.adj[i].has(z))continue;
                    Set st;st.add(i);st.add(z);
                    if(compatible(g,i,z,0,d,st))expected|=bit(d);
                    ++cnt.direct;
                }
                require(row[z]==expected,"audit mismatch");
            }
            if(z<c&&i<c&&std::min(std::abs(i-z),c-std::abs(i-z))<floorSpan)
                row[z]&=~bit(1);
        }
        ready.add(i);
        return row[j];
    }
    void generate(int x,std::vector<Move>& moves,std::size_t limit){
        if(g.spare<0&&eligible.has(x)&&!(g.adj[x]&hi).any()){
            moves.push_back({-2,0,0,0,0});if(moves.size()>=limit)return;
        }
        if(eligible.has(x) && (possible[x]&1) && (!g.noRimMarks||x>=c) && (g.adj[x]&hi).size()<2){
            moves.push_back({-1,0,0,0,0});if(moves.size()>=limit)return;
        }
        Set rest=all.minus(sat);rest.drop(x);
        while(rest.any()){
            int y=rest.first();
            Prices xy=price(x,y);
            if(xy&bit(1)){
                moves.push_back({y,-1,1,0,0});if(moves.size()>=limit)return;
                xy&=~bit(1);
            }
            if(!xy)continue;
            if(!g.pure.has(x) && !g.pure.has(y)) {
                for(Prices l=xy;l;) {
                    int len=take(l);
                    for(int i=1;i<len;i++) {
                        if((possible[x]&bit(i))&&(possible[y]&bit(len-i))) {
                            moves.push_back({y,-2,i,len-i,0});
                            if(moves.size()>=limit)return;
                        }
                        if(g.spare<0 && (i>1||g.adj[x].size()==2) && (len-i>1||g.adj[y].size()==2)) {
                            moves.push_back({y,-3,i,len-i,0});
                            if(moves.size()>=limit)return;
                        }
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
    if(runlimit && cnt.calls>runlimit)throw std::runtime_error("node limit");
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
            n.freeze(x,move.y==-1);
            ++cnt.fix;
        }else if(move.z==-1){
            n.edge(x,move.y); ++cnt.chords;
        }else if(move.z<=-2){
            n.paid(x,move.y,move.a,move.b,move.z==-2);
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
    for(int d=0;d<=cap;d++){
        allow[d]=forbidMark[d]=0;
        for(int l=0;l<=c/2;l++) {
            if(l && (!d || (d+l<=c&&!power(d+l))))allow[d]|=bit(l);
            if(power(d+l+2))forbidMark[d]|=bit(l);
        }
    }
    floorSpan=0;
    Graph g{};
    for(int i=0;i<c;i++)g.add();
    for(int i=0;i<c;i++)g.edge(i,(i+1)%c);
    Options first(g,0);
    ++cnt.calls;
    cnt.order=c;
    auto submit=[](const Graph& h){
        if(jobs>1)todo.push_back({floorSpan,1,h});
        else visit(h,1);
    };
    {
        Graph h=g;
        h.freeze(0,true);
        ++cnt.fix;
        submit(h);
    }
    for(int v=1;2*v<=c;v++) {
        Prices a=first.price(0,v)&~bit(1);
        while(a) {
            int len=take(a);
            for(int d=1;d<=len/2;d++) {
                Graph h=g;
                h.noRimMarks=true;h.paid(0,v,d,len-d,true);++cnt.paid;
                submit(h);
            }
        }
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
        if(argc<3||argc>6)
            throw std::runtime_error("arguments: first last [audit_through [threads [node_limit_per_worker]]]");
        int lo=std::atoi(argv[1]),hi=std::atoi(argv[2]);
        require(lo>=3&&hi>=lo&&hi<=47,"bad range");
        if(argc==6)runlimit=std::strtoull(argv[5],nullptr,10);
        if(argc>=5){jobs=std::atoi(argv[4]);require(jobs>0&&jobs<=32,"bad threads");}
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
