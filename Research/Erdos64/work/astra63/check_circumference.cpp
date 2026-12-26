// Cross-check the masks against literal paths, including across the
// 64-site boundary, and compare capped list generation to a direct loop.
#define main circumference_driver
#include "circumference_search.cpp"
#undef main
#include <set>
#include <tuple>
#include <random>

using Token=std::tuple<int,int,int,int,int>;
using Menu=std::set<Token>;

static void init_masks(int k) {
    c=k; mode='b'; audit=true; floorSpan=0; cnt={};
    twoMax=0;
    for(int d=0;d<=cap;++d) {
        allow[d]=0;
        for(int i=1;i<=c/2;++i)
            if(!d || (i+d<=c && !power(i+d)))allow[d]|=bit(i);
    }
    for(int i=2;i<=c-20;++i)twoMax|=bit(i);
}
static Graph ring(int c){
    Graph g{};
    g.outside=true;
    for(int x=0;x<c;++x)g.add();
    for(int x=0;x<c;++x)g.edge(x,(x+1)%c);
    return g;
}
static void check_options(const Graph& g,int v,Options&o) {
    std::vector<Move> moves;
    o.generate(v,moves,moves.max_size());
    Menu fast,ref;
    for(auto [y,z,a,b,d]:moves)fast.emplace(y,z,a,b,d);
    if(o.eligible.has(v))ref.emplace(-1,0,0,0,0);
    auto ok=[&](int x,int y,int r){
        return r<=c/2 && !!(o.price(x,y)&bit(r));
    };
    for(int y=0;y<g.n;++y)if(y!=v&&!o.sat.has(y)){
        if(ok(v,y,1))ref.emplace(y,-1,1,0,0);
        if(g.outside)
            for(int a=2;a<=c-20;++a)if(ok(v,y,a))ref.emplace(y,-2,a,0,0);
        for(int z=y+1;z<g.n;++z)if(z!=v&&!o.sat.has(z))
            for(int a=1;a<c/2;++a)
                for(int b=1;a+b<=c/2;++b)if(ok(v,y,a+b))
                    for(int d=1;std::max(a,b)+d<=c/2;++d)
                        if(ok(v,z,a+d)&&ok(y,z,b+d))ref.emplace(y,z,a,b,d);
    }
    require(fast==ref && fast.size()==moves.size(),"direct move list mismatch");
    for(std::size_t threshold:{1,2,7,55,500}){
        moves.clear();o.generate(v,moves,threshold);
        require(moves.size()==std::min(threshold,ref.size()),"wrong truncation");
        for(auto [y,z,a,b,d]:moves)require(ref.count({y,z,a,b,d})==1,"invalid prefix");
    }
}
int main(){
    try {
        // Several equal, internally disjoint 13-edge paths between
        // the two sites, plus the other arc of the ring. All cycles
        // have length 26 or c. These controls have real bivalents.
        for(int n:{27,29,30,31,33,35,37,39}){
            init_masks(n);
            unsigned long long options=0;
            for(int reps=0;reps<=5;++reps){
                Graph g=ring(c);
                for(int i=0;i<reps;++i)g.ear(0,13,13);
                Options o(g,0);
                require(o.valid,"bad control");
                Set tests=o.need;
                while(tests.any()){
                    int x=tests.first();
                    if(x%11==0||x==1||x==63||x==64||x==65||x==g.n-1){
                        check_options(g,x,o);++options;
                    }
                }
            }
            std::printf("c=%d option lists=%llu row tests=%llu literal additions=%llu\n",
                        c,options,cnt.rows,cnt.direct);
        }
        // The root ordering restriction is independent of the path
        // masks. Normalize all triples of feet in small cycles.
        int triples=0;
        for(int k=3;k<=39;k++)for(int i=0;i<k;i++)
            for(int j=i+1;j<k;j++)for(int l=j+1;l<k;l++){
                int a[3]={j-i,l-j,k+i-l};
                bool good=false;
                for(int r=0;r<3;r++)for(int d:{1,2})
                    good|=a[r]<=a[(r+d)%3] && a[(r+d)%3]<=a[(r+2*d)%3];
                require(good,"triple orientation");
                ++triples;
            }
        std::printf("root triple checks=%d\nPASS. Finite controls only.\n",triples);
    }catch(const std::exception& e) {
        std::fprintf(stderr,"%s\n",e.what());return 1;
    }
}
