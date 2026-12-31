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
struct Base {
 int n,m,deg[M];V g[M];
 Base(int n_):n(n_),m(0) {fill(deg,deg+M,0);fill(g,g+M,0);}
 void edge(int a,int b){assert(a!=b&&!(g[a]>>b&1)&&deg[a]<3&&deg[b]<3);g[a]|=1ULL<<b;g[b]|=1ULL<<a;deg[a]++;deg[b]++;m++;}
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
     for(int x=0;x<n;x++)if(deg[x]<3)for(int y=0;y<x;y++)if(deg[y]<3&&!(g[x]>>y&1))c.push_back({x,y});
     shuffle(c.begin(),c.end(),gen);
     for(auto [x,y]:c)if(deg[x]<3&&deg[y]<3&&!forbid(x,y,0,1ULL<<x))edge(x,y);
 }
 void show(FILE* fo){
    fprintf(fo,"n=%d m=%d",n,m);
    for(int i=0;i<n;i++)for(V v=g[i]&((1ULL<<i)-1);v;v&=v-1)fprintf(fo," %d-%d",i,__builtin_ctzll(v));
    fprintf(fo,"\n");fflush(fo);
 }
};
using Ed=pair<int,int>;
struct DS{
 int a[M];DS(){iota(a,a+M,0);}
 int f(int u){return a[u]==u?u:a[u]=f(a[u]);}
 bool link(int x,int y){int p=f(x),q=f(y);if(p==q)return false; a[p]=q;return true;}
};
long long calls=0;
bool sol(Base&g, V dead){
    calls++;
    DS d;vector<Ed> rest;
    for(int x=0;x<g.n;x++){
        for(V p=g.g[x]&((1ULL<<x)-1);p;p&=p-1){
            int y=__builtin_ctzll(p);
            if((dead>>x&1)||(dead>>y&1)){
                if(!d.link(x,y))return false;
            }else rest.push_back({x,y});
        }
    }
    int lo=-1;
    for(int i=0;i<(int)rest.size();i++){
        auto [x,y]=rest[i];
        if(d.f(x)==d.f(y)){lo=i;break;}
    }
    if(lo>=0){
        auto [x,y]=rest[lo];g.omit(x,y);
        bool ok=sol(g,dead|(1ULL<<x)|(1ULL<<y));g.edge(x,y);return ok;
    }
    int cnt=0;
    for(auto [x,y]:rest)if(!d.link(x,y))cnt++;
    if(!cnt)return true;
    // Choose a vertex incident with a residual cycle, first pruning degree-one sites.
    V active=(1ULL<<g.n)-1;
    bool changed=true;
    while(changed){
        changed=false;
        for(V p=active;p;p&=p-1){
            int x=__builtin_ctzll(p);V q=g.g[x]&active;
            if(!(q&(q-1))){changed=true;active^=1ULL<<x;}
        }
    }
    int v=-1,best=5;
    for(V p=active&~dead;p;p&=p-1){
        int u=__builtin_ctzll(p);
        int b=__builtin_popcountll(g.g[u]&active&~dead);
        if(b>0&&b<best){best=b;v=u;}
    }
    if(v<0)return false;
    for(V p=g.g[v]&active&~dead;p;p&=p-1){
        int y=__builtin_ctzll(p);g.omit(v,y);
        bool ok=sol(g,dead|(1ULL<<v)|(1ULL<<y));g.edge(v,y);if(ok)return true;
    }
    return sol(g,dead|(1ULL<<v));
}
int main(int argc,char**argv){
#ifdef _WIN32
 SetPriorityClass((void*)-1,64);
#endif
 FILE *o=fopen("forest.out","w");
 gen.seed(2576129);
 int trials=atoi(argv[1]);
 for(int n=6;n<=atoi(argv[2])&&n<=M;n++){
   long long start=calls,high=0;int density=0;
   Base hard(n);
   for(int j=0;j<trials;j++){
       Base g(n);
       for(int i=1;i<n;i++){
           int k=i-1;
           if(j%3){do{k=gen()%i;}while(g.deg[k]==3);}
           g.edge(i,k);
       }
       g.grow();
       auto prev=calls;bool win=sol(g,0);
       if(calls-prev>high){high=calls-prev;hard=g;}
       density=max(density,g.m);
       if(!win){fprintf(o,"NO FEEDBACK MATCHING trial=%d ",j);g.show(o);fclose(o);return 0;}
   }
   fprintf(o,"done %d, maxm=%d calls=%lld worst=%lld ",n,density,calls-start,high);hard.show(o);
 }
 fclose(o);
}
