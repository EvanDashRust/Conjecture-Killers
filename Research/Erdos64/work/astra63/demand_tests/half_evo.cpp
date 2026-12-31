#include <algorithm>
#include <utility>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <numeric>
#include <cassert>
using namespace std;
using V=unsigned long long;
#ifdef _WIN32
extern "C" __declspec(dllimport) int __stdcall SetPriorityClass(void*,unsigned long);
#endif
static mt19937_64 gen;
constexpr int M=46;
int cap=4;
struct Base {
 int n,m,deg[M];V g[M];
 Base(int n_):n(n_),m(0) {fill(deg,deg+M,0);fill(g,g+M,0);}
 void edge(int a,int b){assert(a!=b&&!(g[a]>>b&1)&&deg[a]<cap&&deg[b]<cap);g[a]|=1ULL<<b;g[b]|=1ULL<<a;deg[a]++;deg[b]++;m++;}
 void omit(int a,int b){g[a]^=1ULL<<b;g[b]^=1ULL<<a;deg[a]--;deg[b]--;m--;}
 bool forbid(int a,int b,int j,V seen) const {
     if(a==b)return j>=3&&!((j+1)&j);
     V y=g[a]&~seen;
     if(!y)return false;
     if((y>>b&1)&&!((j+2)&(j+1))&&j>=2)return true;
     for(;y;y&=y-1){
        int x=__builtin_ctzll(y);
        if(forbid(x,b,j+1,seen|(1ULL<<x)))return true;
     }
     return false;
 }
 void grow(){
     vector<pair<int,int>> c;
     for(int x=0;x<n;x++)if(deg[x]<cap)for(int y=0;y<x;y++)if(deg[y]<cap&&!(g[x]>>y&1))c.push_back({x,y});
     shuffle(c.begin(),c.end(),gen);
     for(auto [x,y]:c)if(deg[x]<cap&&deg[y]<cap&&!forbid(x,y,0,1ULL<<x))edge(x,y);
 }
 void show(FILE* fo){
    fprintf(fo,"n=%d m=%d",n,m);
    for(int i=0;i<n;i++)for(V v=g[i]&((1ULL<<i)-1);v;v&=v-1)fprintf(fo," %d-%d",i,__builtin_ctzll(v));
    fprintf(fo,"\n");fflush(fo);
 }
};

int credit(const Base& g){
 int x=2*g.n;for(int i=0;i<g.n;i++)x-=(g.deg[i]+1)/2;return x;
}
int penalty(const Base& g){
 int val=credit(g)*64;int n=g.n;
 for(int i=0;i<n;i++){
   if(g.deg[i]==1)val+=31;
   if(g.deg[i]>=5)val-=1;
   if(g.deg[i]%2==0)for(V t=g.g[i];t;t&=t-1)if(g.deg[__builtin_ctzll(t)]%2==0)val+=1;
 }
 return val;
}
bool connected(const Base& g){
 V temp=1,all=1;
 while(temp){int v=__builtin_ctzll(temp);temp^=1ULL<<v;V w=g.g[v]&~all;temp|=w;all|=w;}
 return __builtin_popcountll(all)==g.n;
}
void tweak(Base& g){
 int k=1+gen()%4;
 while(k--){
    int v=gen()%g.n;
    if(g.deg[v]==0)continue;
    V nei=g.g[v];int i=gen()%g.deg[v];while(i--)nei&=nei-1;
    g.omit(v,__builtin_ctzll(nei));
 }
 vector<pair<int,int>> c;
 for(int x=0;x<g.n;x++)if(g.deg[x]<cap)for(int y=0;y<x;y++)if(g.deg[y]<cap&&!(g.g[x]>>y&1))c.push_back({x,y});
 shuffle(c.begin(),c.end(),gen);
 if(gen()&1)stable_sort(c.begin(),c.end(),[&](auto a,auto b){
    auto f=[&](auto t){return (g.deg[t.first]%2)+(g.deg[t.second]%2);};
    return f(a)<f(b);
 });
 for(auto [x,y]:c)if(g.deg[x]<cap&&g.deg[y]<cap&&!g.forbid(x,y,0,1ULL<<x))g.edge(x,y);
}
int main(int argc,char**argv){
#ifdef _WIN32
 SetPriorityClass((void*)-1,64);
#endif
 FILE *o=fopen("half_evo.out","w");
 gen.seed(210766);int runs=atoi(argv[1]),steps=atoi(argv[2]);
 for(int n=7;n<=atoi(argv[3])&&n<=M;n++){
  Base best(n);int bestval=10000,tight=0;
  for(int j=0;j<runs;j++){
    cap=(j%4==0?5:n);
    Base g(n);
    for(int i=1;i<n;i++){
        int k=i-1;
        if(j%3){do{k=gen()%i;}while(g.deg[k]>=cap);}
        g.edge(i,k);
    }
    g.grow();int val=penalty(g);
    for(int t=0;t<steps;t++){
        Base h=g;
        tweak(h);
        if(!connected(h))continue;
        int v=penalty(h),b=credit(h);
        if(v<bestval){bestval=v;best=h;}
        if(b<=2&&h.m>=n){fprintf(o,"failure credit=%d ",b);h.show(o);fclose(o);return 0;}
        if(b==3)tight++;
        int delta=v-val;
        if(delta<=0||int(gen()%8192)<(delta<10?4600:(delta<=55?850:(delta<=72?290:35)))){
            g=h;val=v;
        }
    }
  }
  fprintf(o,"done n=%d min=%d tight=%d best=%d ",n,credit(best),tight,bestval);
  best.show(o);
 }
 fclose(o);
}
