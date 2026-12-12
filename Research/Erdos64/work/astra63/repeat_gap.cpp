// The two-spare gap test of repeat_gap.md. See repeat_gap_replay.sh
// for the added forbidden lengths in both implementations of the ear test.
#include "gap_ear.hpp"

struct GapSearch {
    int b;
    bool adjacent, audit;
    long long nodes=0, dead=0, designated=0, ears=0, chords=0, tripods=0;
    int order=0;
    void visit(const Graph& g, Mask spare) {
        ++nodes;
        order=std::max(order,g.n);
        Options options(g, b>=14 ? b-10 : (adjacent ? 1 : 2), b, audit);
        int v=-1;
        std::vector<Move> best;
        for(int i=0;i<g.n;++i) {
            int need=(i==0 || i==b || (spare&bit(i))) ? 2:3;
            if(std::popcount(g.adj[i])>=need) continue;
            if(v>=0 && best.empty()) break;
            auto trial=options.enumerate(i,v<0 ? best.max_size() : best.size());
            if(v<0 || trial.size()<best.size()) {
                v=i;
                best.swap(trial);
            }
        }
        if(v<0) throw std::runtime_error("all degrees sufficient");
        auto before=nodes;
        if(std::popcount(spare)<2) {
            if(v!=0 && v!=b && !(spare&bit(v))) {
                ++designated;
                visit(g,spare|bit(v));
            }
            for(int u=0;u<g.n;++u) if(u!=v) {
                Mask ls=options.lengths(u,v)&~bit(1);
                while(ls) {
                    Graph h=g;
                    h.ear(v,u,pop(ls));
                    for(int z=g.n;z<h.n;++z) {
                        ++ears;
                        visit(h,spare|bit(z));
                    }
                }
            }
        }
        for(auto [i,j,x,y,z]:best) {
            Graph h=g;
            if(j<0) {
                h.edge(v,i);
                ++chords;
            } else {
                int center=h.add();
                h.ear(center,v,x);
                h.ear(center,i,y);
                h.ear(center,j,z);
                ++tripods;
            }
            visit(h,spare);
        }
        if(nodes==before) ++dead;
    }
    void run() {
        if(b<2 || b>16 || 2*b>=capacity) throw std::logic_error("length");
        if(adjacent && (b<=3 || b==7 || b>=14)) return;
        Graph g;
        g.add();
        for(int i=1;i<=b;++i) { g.add(); g.edge(i-1,i); }
        if(adjacent) g.edge(0,b);
        visit(g,0);
        if(1+designated+ears+chords+tripods!=nodes) throw std::logic_error("count");
        std::cout<<b<<" "<<adjacent<<" "<<nodes<<" "<<dead<<" "<<designated<<" "
                 <<ears<<" "<<chords<<" "<<tripods<<" "<<order<<" CLOSED"<<std::endl;
    }
};
int main(int argc,char** argv) {
    int auditThrough=argc>1 ? std::stoi(argv[1]):10;
    std::cout<<"b adjacent nodes dead designations ears chords tripods max_order result\n";
    for(int b=2;b<=16;++b) for(bool a:{false,true})
        GapSearch{b,a,b<=auditThrough}.run();
}
