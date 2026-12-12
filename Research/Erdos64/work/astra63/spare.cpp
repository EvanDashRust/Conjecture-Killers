// Short terminal paths with one additional bivalent vertex.
#include "ear64.hpp"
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
            if(std::popcount(g.adj[i])>=need) continue;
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
            for(int i=0;i<g.n;++i) std::cout<<" "<<g.adj[i];
            std::cout<<"\n";
            if(spare<0) throw std::logic_error("missing spare");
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
                while(ls) {
                    Graph h=g;
                    h.ear(v,u,pop(ls));
                    for(int z=g.n;z<h.n;++z) {
                        ++ears;
                        visit(h,z);
                    }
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
        if(b<2 || b>13 || 2*b>=capacity) throw std::logic_error("length");
        Graph g;
        g.add();
        for(int i=1;i<=b;++i) { g.add();g.edge(i-1,i); }
        if(adjacent) g.edge(0,b);
        if(adjacent && (b==3 || b==7)) return;
        visit(g,-1);
        if(1+mark+ears+chords+trees!=nodes) throw std::logic_error("count");
        std::cerr<<b<<" "<<adjacent<<" "<<nodes<<" "<<complete<<" "<<leaves<<" "<<mark<<" "<<ears<<" "<<chords<<" "<<trees<<" "<<order<<std::endl;
    }
};
int main(int argc,char** argv) {
    int top=argc>1? std::stoi(argv[1]):13;
    int auditThrough=argc>2 ? std::stoi(argv[2]):10;
    for(int b=2;b<=top;++b) for(bool a:{false,true})
        Spare{b,a,b<=auditThrough}.run();
}
