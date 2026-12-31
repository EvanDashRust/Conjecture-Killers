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
using Ed=pair<int,int>;
struct DS{
 int a[M];DS(){iota(a,a+M,0);}
 int f(int u){return a[u]==u?u:a[u]=f(a[u]);}
 bool link(int x,int y){int p=f(x),q=f(y);if(p==q)return false; a[p]=q;return true;}
};
long long calls=0;

int budget[M]; int e1=-1,e2=-1;
bool sol(Base&g){
    calls++;
    DS d;vector<Ed> rest;
    for(int x=0;x<g.n;x++){
        for(V p=g.g[x]&((1ULL<<x)-1);p;p&=p-1){
            int y=__builtin_ctzll(p);
            if(!budget[x]||!budget[y]||(x==e1&&y==e2)){
                if(!d.link(x,y))return false;
            }else rest.push_back({x,y});
        }
    }
    auto use=[&](int x,int y){
        --budget[x];--budget[y];g.omit(x,y);bool ok=sol(g);
        g.edge(x,y);++budget[x];++budget[y];return ok;
    };
    for(auto [x,y]:rest)if(d.f(x)==d.f(y))return use(x,y);
    int cnt=0;
    for(auto [x,y]:rest)if(!d.link(x,y))cnt++;
    if(!cnt)return true;
    V active=(1ULL<<g.n)-1;
    bool changed=true;
    while(changed){
        changed=false;
        for(V p=active;p;p&=p-1){
            int x=__builtin_ctzll(p);V q=g.g[x]&active;
            if(!(q&(q-1))){changed=true;active^=1ULL<<x;}
        }
    }
    int v=-1,best=100;
    V viable[M]={};
    for(auto [x,y]:rest)if((active>>x&1)&&(active>>y&1)){
         viable[x]|=1ULL<<y;viable[y]|=1ULL<<x;
    }
    for(V p=active;p;p&=p-1){
        int u=__builtin_ctzll(p);
        int b=__builtin_popcountll(viable[u]);
        if(b>0&&b<best){best=b;v=u;}
    }
    if(v<0)return false;
    for(V p=viable[v];p;p&=p-1)if(use(v,__builtin_ctzll(p)))return true;
    int old=budget[v];budget[v]=0;
    bool ok=sol(g);budget[v]=old;return ok;
}
V cycles(Base& g,int x,int y,V seen) {
 if(x==y)return 1ULL<<(__builtin_popcountll(seen));
 V m=0;for(V s=g.g[x]&~seen;s;s&=s-1){int v=__builtin_ctzll(s);m|=cycles(g,v,y,seen|(1ULL<<v));}
 return m;
}
bool checks(Base& g){
 for(int x=0;x<g.n;x++)budget[x]=g.deg[x]/2;
 return sol(g);
}
int main(int argc,char**argv){
#ifdef _WIN32
 SetPriorityClass((void*)-1,64);
#endif
 FILE *o=fopen("bforest.out","w");
 gen.seed(96889471);
 int trials=atoi(argv[1]);int printed=0;
 for(int n=5;n<=atoi(argv[2])&&n<=M;n++){
   long long start=calls,high=0,forced=0;int density=0;
   Base hard(n);
   for(int j=0;j<trials;j++){
       cap=j%4==0?3:(j%4==1?4:(j%4==2?6:n));
       Base g(n);
       for(int i=1;i<n;i++){
           int k=i-1;
           if(j%3){do{k=gen()%i;}while(g.deg[k]==cap);}
           g.edge(i,k);
       }
       g.grow();e1=e2=-1;
       auto prev=calls;bool win=checks(g);
       if(calls-prev>high){high=calls-prev;hard=g;}
       density=max(density,g.m);
       if(!win){fprintf(o,"NO HALF-FOREST trial=%d ",j);g.show(o);fclose(o);return 0;}
       for(int x=0;x<n;x++)for(V p=g.g[x]&((1ULL<<x)-1);p;p&=p-1){
            int y=__builtin_ctzll(p);e1=x;e2=y;
            if(checks(g))continue;
            forced++;
            g.omit(x,y);V m=cycles(g,x,y,1ULL<<x);g.edge(x,y);
            bool repeat=m!=0;
            for(V a=m;a;a&=a-1)for(V b=m;b;b&=b-1){
                int j=__builtin_ctzll(a)+__builtin_ctzll(b);
                if(!(j&(j-1)))repeat=false;
            }
            if(repeat||printed<3){fprintf(o,"forced %d %d %d mask=%llu ",x,y,repeat,m);g.show(o);printed++;}
            if(repeat){fclose(o);return 0;}
       }
   }
   fprintf(o,"done %d, maxm=%d calls=%lld worst=%lld forced=%lld ",n,density,calls-start,high,forced);hard.show(o);
 }
 fclose(o);
}
