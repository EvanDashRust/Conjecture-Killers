// Check the bare version of the armed leaf lemma on graph6 input.
// Use e.g. geng -qCfd2 14 | check_leaf_gcd.  No cycle tests above 8.
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <cassert>
#include <numeric>
using Mask = std::uint32_t;
static int first(Mask x){ return std::countr_zero(x); }
static Mask bit(int v){ return 1U<<v; }
struct Graph {
    int n;
    Mask adj[32]{}, biv=0;
    int base[32],gcd[32];
    Graph(const char* row):n(row[0]-63) {
        assert(3<=n && n<=31);
        for(int j=1,k=0;j<n;++j)
            for(int i=0;i<j;++i,++k)
                if(((row[k/6+1]-63)>>(5-k%6))&1){
                    adj[i]|=bit(j);
                    adj[j]|=bit(i);
                }
        for(int i=0;i<n;++i){
            assert(std::popcount(adj[i])>=2);
            if(std::popcount(adj[i])==2) biv|=bit(i);
        }
    }
    // The end set may already occur in a shorter prefix. Only the final
    // step is counted, with the same visited-vertex exclusion throughout.
    bool path(int v,Mask ends,int distance,Mask blocked) const{
        Mask options=adj[v]&~blocked;
        if(distance==1) return options & ends;
        for(;options;options&=options-1){
            int u=first(options);
            if(path(u,ends,distance-1,blocked|bit(u))) return true;
        }
        return false;
    }
    bool octagon() const{
        for(int i=0;i<n;++i)
            if(path(i,adj[i],7,bit(i+1)-1)) return true;
        return false;
    }
    bool separated(Mask armed) const{
        Mask seen=0;
        for(Mask x=armed;x;x&=x-1){
            int v=first(x);
            if(adj[v]&seen) return false;
            seen|=adj[v];
        }
        return true;
    }
    bool six(Mask armed) const{
        Mask paired=0;
        for(Mask x=armed;x;x&=x-1){
            int v=first(x);
            if(adj[v]&armed) paired|=bit(v);
        }
        for(;paired;paired&=paired-1){
            int v=first(paired);
            if(path(v,paired&(paired-1),6,bit(v))) return false;
        }
        return true;
    }
    void visit(int u,int distance,Mask visited){
        if(!base[u]) base[u]=distance;
        else gcd[u]=std::gcd(gcd[u],distance-base[u]);
        for(Mask q=adj[u]&~visited;q;q&=q-1){
            int v=first(q);
            visit(v,distance+1,visited|bit(v));
        }
    }
    bool bad(const char* row){
        for(int u=0;u<n;++u){
            std::memset(base,0,sizeof base);
            std::memset(gcd,0,sizeof gcd);
            visit(u,0,bit(u));
            for(int v=u+1;v<n;++v){
                assert(base[v]);
                if(gcd[v]!=1 && gcd[v]!=2){
                    std::printf("%s poles %d %d gcd %d\n",row,u,v,gcd[v]);
                    return true;
                }
            }
        }
        return false;
    }
};
int main(){
    char row[256];
    std::uint64_t count=0,two=0,eight=0,six=0,bad=0;
    while(std::fgets(row,sizeof row,stdin)){
        row[std::strcspn(row,"\r\n")]=0;
        if(row[0]<'B') continue;
        Graph g(row);
        ++count;
        bool good_two=false, good_six=false,checked=false;
        // Exempting one armed bivalent weakens each test. If none exists
        // there is a single test on the empty set, encoded by bit 31.
        for(Mask e=g.biv?g.biv:bit(31);e;e&=e-1){
            Mask armed=g.biv&~bit(first(e));
            if(!g.separated(armed)) continue;
            if(!checked){
                ++two;
                good_two=!g.octagon();
                checked=true;
            }
            if(!good_two) break;
            if(g.six(armed)){
                good_six=true;
                break;
            }
        }
        if(!good_two) continue;
        ++eight;
        if(!good_six) continue;
        ++six;
        bad+=g.bad(row);
    }
    std::fprintf(stderr,
                 "input %llu distance2 %llu noC8 %llu paired6 %llu bad %llu\n",
                 (unsigned long long)count,(unsigned long long)two,
                 (unsigned long long)eight,(unsigned long long)six,
                 (unsigned long long)bad);
    return bad>0;
}
