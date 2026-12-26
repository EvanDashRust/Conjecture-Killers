#include <set>
struct Tile {
    int mask,len,loc;
    auto operator<=>(const Tile&) const = default;
};
std::set<Tile> current{{4,2,1}}, discovered{{4,2,1}};
void find_paths(const Graph&g,int b,int q,int x, Mask used, int at, int &mask,int &len,int &loc){
    int d=ones(used)-1;
    if(x==q)at=d;
    if(x==b){
        if(d>b)throw std::runtime_error("too long");
        mask|=1<<d;
        if(at>0 && (len>d || (len==d && loc>at))){len=d;loc=at;}
        return;
    }
    Mask nxt=g.adj[x]&~used;
    while(nxt){
        int j=pop(nxt);
        find_paths(g,b,q,j,used|bit(j),at,mask,len,loc);
    }
}
void record(const Graph&g,int b,int q){
    int mask=0,len=100,loc=0;
    find_paths(g,b,q,0,bit(0),0,mask,len,loc);
    if(!loc || !(mask&(1<<b)))throw std::runtime_error("terminal profile");
    for(int i=0;i<=1;++i)for(int j=0;j<=1;++j){
        int m=mask<<(i+j);
        if(!(m&2))discovered.insert({m,len+i+j,loc+i});
    }
}

struct Spare {
    int b;
    bool adjacent, audit;
    long long nodes=0, complete=0, leaves=0, mark=0, ears=0, chords=0, trees=0;
    int order=0;
    void visit(const Graph &g, int spare) {
        ++nodes;
        order=std::max(order,g.n);
        Options opt(g,adjacent ? 1 : 2,b,audit);
        int v=-1;
        std::vector<Move> best;
        for(int i=0;i<g.n;++i) {
            int need=(i==0 || i==b || i==spare) ? 2:3;
            if(ones(g.adj[i])>=need) continue;
            if(v>=0 && best.empty()) break;
            auto trial=opt.enumerate(i,v<0 ? best.max_size() : best.size());
            if(v<0 || trial.size()<best.size()) {
                v=i;
                best.swap(trial);
            }
        }
        if(v<0) {
            ++complete;
            std::cout<<"G "<<b<<" "<<adjacent<<" "<<spare;
            for(int i=0;i<g.n;++i) std::cout<<" "<<(std::uint64_t)g.adj[i]<<"-"<<(std::uint64_t)(g.adj[i]>>64);
            std::cout<<"\n";
            if(spare<0) throw std::logic_error("missing spare");
            record(g,b,spare);
            for(int i=0;i<g.n;++i)
                for(auto m: opt.enumerate(i,best.max_size()))
                    if(i<m.i) extend(g,spare,i,m);
            return;
        }
        auto before=nodes;
        if(spare<0) {
            if(v!=0 && v!=b) {
                ++mark;
                visit(g,v);
            }
            for(int u=0;u<g.n;++u) if(u!=v) {
                Mask ls=opt.lengths(u,v)&~bit(1);
                Mask paid[24]={};
                for(auto [mask,len,loc]:current){
                    if((ls&mask)!=(Mask)mask || (paid[len]&bit(loc)))continue;
                    paid[len]|=bit(loc);
                    Graph h=g;
                    h.ear(v,u,len);
                    ++ears;
                    visit(h,g.n+loc-1);
                }
            }
        }
        for(auto m: best) extend(g,spare,v,m);
        if(nodes==before) ++leaves;
    }
    void extend(const Graph &g, int spare, int v, Move m) {
        auto [i,j,x,y,z]=m;
        Graph h=g;
        if(j<0) {
            h.edge(v,i);
            ++chords;
        } else {
            int center=h.add();
            h.ear(center,v,x);
            h.ear(center,i,y);
            h.ear(center,j,z);
            ++trees;
        }
        visit(h,spare);
    }
    void run() {
        if(b<2 || b>19 || 2*b>=capacity) throw std::logic_error("length");
        Graph g;
        g.add();
        for(int i=1;i<=b;++i) { g.add();g.edge(i-1,i); }
        if(adjacent) g.edge(0,b);
        if(adjacent && (b==3 || b==7 || b==15)) return;
        visit(g,-1);
        if(1+mark+ears+chords+trees!=nodes) throw std::logic_error("count");
        std::cerr<<b<<" "<<adjacent<<" "<<nodes<<" "<<complete<<" "<<leaves<<" "<<mark<<" "<<ears<<" "<<chords<<" "<<trees<<" "<<order<<std::endl;
    }
};
int main(int argc,char** argv) {
    static_assert(capacity==128);
    int top=argc>1? std::stoi(argv[1]):13;
    int auditThrough=argc>2 ? std::stoi(argv[2]):10;
    for(int b=2;b<=top;++b){
        for(bool a:{false,true})Spare{b,a,b<=auditThrough}.run();
        current=discovered;
        std::cerr<<"T "<<b<<" "<<current.size()<<std::endl;
    }
    for(auto [m,l,x]:current)std::cerr<<"M "<<m<<" "<<l<<" "<<x<<"\n";
}
