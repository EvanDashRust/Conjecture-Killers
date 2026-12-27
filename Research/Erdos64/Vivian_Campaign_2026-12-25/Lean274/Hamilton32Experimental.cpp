// Independently authored direct chord-only replay for b=30,max_n=31.
// No input code from collaborators is executed. All vertices lie on
// the prescribed Hamiltonian s-t path; every extension is a chord.
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
using U=uint32_t;
#ifndef CAP_ORDER
#define CAP_ORDER 31
#endif
constexpr int n=CAP_ORDER,b=n-1;constexpr U poles=1u|(1u<<b);
using G=std::array<U,n>;
int pc(U x){return std::popcount(x);}
int first(U x){return std::countr_zero(x);}
long long nodes=0,leaves=0,chords=0,checks=0,dfsNodes=0;int height=0;
bool found=false,stop=false;
std::chrono::steady_clock::time_point deadline;
// Exact simple path endpoints at one prescribed length. Endpoints count
// as visited, unlike a walk or parity reachability relaxation.
void paths(const G&g,int v,int rem,U used,U& candidates){
    if(!candidates)return;
    ++dfsNodes;
    if(rem==n-pc(used)&&rem>1){
        U available=~used | (1u<<v);
        // CAP_ORDER=32 here makes the full bitmask exact.
        if constexpr(n<32)available&=(1u<<n)-1;
        int leaves=0;
        for(U t=available&~(1u<<v);t;t&=t-1){
            int w=first(t),d=pc(g[w]&available);
            if(!d)return;
            if(d==1){if(++leaves>1)return;if(!(candidates>>w&1))return;}
        }
    }
    if(!rem){candidates&=~(1u<<v);return;}
    U nb=g[v]&~used;
    if(rem==1){candidates&=~nb;return;}
    while(nb&&candidates){int w=first(nb);nb&=nb-1;paths(g,w,rem-1,used|(1u<<w),candidates);}
}
// Local monotone necessary conditions for an edge-minimal arbitrary-degree
// two-defect minimum: two nonadjacent poles, their neighbors at most cubic,
// and no edge between vertices of degree>=4.
bool local(const G&g,int u,int v,const std::array<int,n>&degree,U high){
    if(u==v||(g[u]>>v&1))return false;
    if(((1u<<u)|(1u<<v))==poles)return false;
    int du=degree[u]+1,dv=degree[v]+1;
    if(((poles>>u&1)&&du>2)||((poles>>v&1)&&dv>2))return false;
    if(du>=4&&((g[u]|(1u<<v))&(high|poles)))return false;
    if(dv>=4&&((g[v]|(1u<<u))&(high|poles)))return false;
    if(du>=4&&dv>=4)return false;
    return true;
}
void search(G&g,int depth){
    if(stop||found)return;
    ++nodes;if(depth>height)height=depth;
    if((nodes&1023)==0&&std::chrono::steady_clock::now()>deadline){stop=true;return;}
    std::array<int,n>degree{};U high=0;
    for(int i=0;i<n;i++){degree[i]=pc(g[i]);if(degree[i]>=4)high|=1u<<i;}
    int u=-1;U best=0;
    // Check every deficient site; any with zero possible chords closes branch.
    // Symmetric cache of already evaluated pair restrictions per node.
    std::array<U,n>known{},allowed{};
    for(int i=n-1;i>=0;i--){
        int need=(poles>>i&1)?2:3;
        if(degree[i]>=need)continue;
        U c=0;
        for(int j=0;j<n;j++)if(local(g,i,j,degree,high))c|=1u<<j;
        U todo=c&~known[i],good=c&known[i]&allowed[i];
        // Test all as-yet-unknown endpoints by three independent DFSs.
        // An edge to an endpoint of a simple old path of length 3,7,15
        // creates exactly a new forbidden cycle of length 4,8,16.
        U ok=todo;
        if(ok){checks+=pc(ok);for(int ell:{3,7,15,31})if(ell<n)paths(g,i,ell,1u<<i,ok);}
        known[i]|=todo;allowed[i]|=ok;
        for(U t=todo;t;t&=t-1){int j=first(t);known[j]|=1u<<i;if(ok>>j&1)allowed[j]|=1u<<i;}
        good|=ok;
        if(!good){++leaves;return;}
        if(u<0||pc(good)<pc(best)){u=i;best=good;}
    }
    if(u<0){found=true;std::cout<<"CANDIDATE\n";for(int i=0;i<n;i++)std::cout<<i<<" "<<g[i]<<"\n";return;}
    while(best&&!stop&&!found){int v=first(best);best&=best-1;++chords;
        g[u]|=1u<<v;g[v]|=1u<<u;search(g,depth+1);g[u]&=~(1u<<v);g[v]&=~(1u<<u);
    }
}
int main(){
    G g{};for(int i=0;i<b;i++){g[i]|=1u<<(i+1);g[i+1]|=1u<<i;}
    deadline=std::chrono::steady_clock::now()+std::chrono::seconds(125);
    search(g,0);
    std::cout<<"b="<<b<<" max_n="<<n<<" nodes="<<nodes<<" leaves="<<leaves<<" chords="<<chords<<" max_depth="<<height<<" chord_tests="<<checks<<" path_states="<<dfsNodes<<" result="<<(stop?"TIMEOUT":found?"CANDIDATE":"CLOSED")<<std::endl;
}
