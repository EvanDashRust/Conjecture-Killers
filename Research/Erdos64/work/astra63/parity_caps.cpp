// Parity-aware replacement test for J14. Standard C++20.
#include <algorithm>
#include <bit>
#include <bitset>
#include <cstdio>
#include <vector>
#include <stdexcept>
using W=unsigned;
using Wide=unsigned long long;
using Colors=std::bitset<128>;
constexpr W bit(int i){return 1U<<i;}
int take(W& x){int i=std::countr_zero(x);x&=x-1;return i;}
int count(W x){return std::popcount(x);}
void need(bool ok,const char* msg){if(!ok)throw std::logic_error(msg);}
struct Route {W ends,mask;int cost;};
struct G{
    int n=0,ports=0,free=1;
    W adj[14]{},labels[14]{},skip=0;
    int add(W t){need(n<14,"capacity");labels[n]=t;return n++;}
    void link(int i,int j){
        need((i!=j)&&!(adj[i]&bit(j)),"simple");
        adj[i]|=bit(j);adj[j]|=bit(i);
    }
    int loss(int i)const{return 3-count(labels[i])-count(adj[i])-int(bool(skip&bit(i)));}
};
W singles[256]{},pairs[256][256]{};
bool bad[256][256][28]{};
Colors odd[256][2];
W direct=0;
constexpr int cap=13;
int minimum[128];
Wide hits[128]{};
Wide nodes=0,trials=0,pass=0,done=0;
std::vector<Route> old;
int orig[]={1,8,9,10,11,12,13,14};

template<class Test>bool routes(const G& g,Test&& test){
    if(direct&&!test(Route{direct,0,-1}))return false;
    for(int i=0;i<g.ports;i++){
        if(count(g.labels[i])==2&&!test(Route{g.labels[i],bit(i),0}))return false;
        auto grow=[&](auto&& self,int v,W used,int cost)->bool{
            if(v>i&&v<g.ports){
                for(W x=g.labels[i];x;){
                    int a=take(x);
                    for(W y=g.labels[v];y;){
                        int b=take(y);
                        if(!test(Route{bit(a)|bit(b),used,cost}))return false;
                    }
                }
            }
            for(W x=g.adj[v]&~used;x;){
                int w=take(x);
                if(!self(self,w,used|bit(w),cost+1))return false;
            }
            return true;
        };
        if(!grow(grow,i,bit(i),0))return false;
    }
    return true;
}
void init(){
    G g;g.n=g.ports=14;
    for(int i=0;i<8;i++)g.labels[orig[i]-1]=bit(i);
    int E[][2]={{1,2},{2,3},{6,7},{4,5},{1,7},{3,6},{2,5},{4,7},{3,8},{8,9},
        {9,4},{5,10},{10,11},{11,12},{12,13},{13,14},{14,6}};
    for(auto& e:E)g.link(e[0]-1,e[1]-1);
    routes(g,[](Route p){
        old.push_back(p);singles[p.ends]|=bit(p.cost);return true;
    });
    for(auto p:old)for(auto q:old)if(!(p.mask&q.mask))pairs[p.ends][q.ends]|=bit(p.cost+q.cost);
    unsigned one=0,two=0;
    for(int a=0;a<256;++a){
        one+=count(singles[a]);
        for(int b=a+1;b<256;++b)two+=count(pairs[a][b]);
    }
    std::printf("J14 single prices %u paired totals %u\n",one,two);
    for(W s=0;s<256;s++){
        for(W c=0;c<128;c++)odd[s][1-(count(c&s)%2)].set(c);
        if(count(s)!=2)continue;
        for(W t=0;t<256;t++)if(count(t)==2&&!(s&t)){
            // Against either possible exterior pairing, it suffices to
            // retain the original inside pairing or have two choices.
            W z=s|t;
            W options=0,repeated=0;
            for(W a=0;a<256;a++)if(count(a)==2&&(a&z)==a&&a<(z^a)){
                W cost=pairs[a][a^z];repeated|=cost&options;options|=cost;
            }
            for(int k=-2;k<=25;k++)
                bad[s][t][k+2]=k<0||!(bit(k)&(pairs[s][t]|repeated));
        }
    }
}

bool new_cycle(const G& g,int x,int y){
    auto walk=[&](auto&& self,int v,W used,int depth)->bool{
        if(v==y)return depth==3||depth==7;
        if(depth==7)return false;
        for(W z=g.adj[v]&~used;z;){
            int w=take(z);
            if(self(self,w,used|bit(w),depth+1))return true;
        }
        return false;
    };
    return walk(walk,x,bit(x),0);
}
Colors check_paths(const G& g,Colors mask){
    std::vector<Route> seen;
    seen.reserve(32);
    routes(g,[&](Route r){
        if(r.cost<0||!(singles[r.ends]&bit(r.cost)))mask&=odd[r.ends][r.cost&1];
        if(mask.none())return false;
        for(auto s:seen){
            if((r.mask&s.mask)||(r.ends&s.ends))continue;
            int k=r.cost+s.cost;
            if(bad[s.ends][r.ends][k+2])mask&=odd[r.ends|s.ends][k&1];
            if(mask.none())return false;
        }
        seen.push_back(r);return true;
    });
    return mask;
}
void report(const G& g,Colors mask){
    ++done;
    for(W c=0;c<128;c++)if(mask[c]){
        ++hits[c];minimum[c]=std::min(minimum[c],g.n);
    }
}
// Vertex numbers below g.ports are fixed by the labelled incidences.
// Any unnamed neighbor is introduced in order of first appearance.
// At the pivot add missing neighbors in increasing order until its goal
// is met. Later pivots may add edges to it beyond its current goal.
void solve(const G& g,Colors mask,int focus=-1,int lo=0){
    ++nodes;
    int x=focus;
    if(x<0||g.loss(x)<=0){
        x=-1;lo=0;
        for(int i=0;i<g.n;i++)if(g.loss(i)>0){x=i;break;}
    }
    if(x<0){report(g,mask);return;}
    if(g.free&&!(g.skip&bit(x))){
        G r=g;r.skip|=bit(x);r.free=0;
        solve(r,mask,x,lo);
    }
    for(int y=lo;y<=g.n&&y<cap;y++){
        if(y==x||(g.adj[x]&bit(y)))continue;
        if(y<g.n&&new_cycle(g,x,y))continue;
        G r=g;if(y==g.n)r.add(0);r.link(x,y);++trials;
        Colors m=check_paths(r,mask);if(m.none())continue;
        ++pass;solve(r,m,x,y+1);
    }
}
int main(){
    init();
    std::fill_n(minimum,128,cap+1);
    Colors initial;initial.set();
    // Kind 0 keeps distinct ports, 1 uses one merged pair,
    // 2 joins one exterior pair directly. Each may omit one port.
    for(int kind=0;kind<=2;kind++){
        nodes=trials=pass=done=0;
        for(int omit=-1;omit<8;++omit){
            W active=255^(omit<0?0:bit(omit));
            for(W paired=0;paired<256;++paired){
                if(count(paired)!=(kind?2:0)||(paired&active)!=paired)continue;
                direct=kind==2?paired:0;
                G g;g.free=omit<0;
                if(kind==1)g.add(paired);
                for(W a=active^paired;a;){int i=take(a);g.add(bit(i));}
                g.ports=g.n;
                if(g.n>cap)continue;
                Colors m=check_paths(g,initial);if(m.any())solve(g,m);
            }
        }
        std::printf("kind %d nodes %llu trials %llu valid %llu completed %llu\n",kind,nodes,trials,pass,done);
        std::fflush(stdout);
    }
    int colors=0;
    for(W c=0;c<128;c++)if(hits[c]){
        ++colors;
        std::printf("mask %u minimum %d histories %llu\n",c,minimum[c],hits[c]);
    }
    std::printf("passing masks %d of 128, one- and two-passage tests only\n",colors);
}
