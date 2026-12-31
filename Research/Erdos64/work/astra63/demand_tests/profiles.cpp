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

#include <map>
struct Info{
 Base graph;
 int x,y;
 V mask;
 Info(Base g,int a,int b,V w):graph(g),x(a),y(b),mask(w){}
};
map<V,Info> reps;
V ways(Base&g,int a,int b,V seen){
 if(a==b)return 1ULL<<(__builtin_popcountll(seen)-1);
 V m=0;
 for(V p=g.g[a]&~seen;p;p&=p-1){
    int t=__builtin_ctzll(p);m|=ways(g,t,b,seen|(1ULL<<t));
 }
 return m;
}
bool test(Base&h, FILE*o){
  for(int i=0;i<h.n;i++)for(int j=0;j<i;j++){
    int x=i,y=j;
    if(h.deg[x]%2>h.deg[y]%2)swap(x,y);
    int k=(h.deg[x]%2)+(h.deg[y]%2);
    V m=ways(h,x,y,1ULL<<x);
    V tag=m+((V)k<<48);
    if(reps.count(tag))continue;
    reps.emplace(tag,Info(h,x,y,m));
    fprintf(o,"%d %d %d %llu ",x,y,k,m);h.show(o);
    for(auto&it:reps){
       if(k+(it.first>>48)>2)continue;
       V t=it.second.mask;
       if((m&t)&2)continue;
       bool safe=true;
       for(V a=m;a;a&=a-1)for(V b=t;b;b&=b-1){
          int j=__builtin_ctzll(a)+__builtin_ctzll(b);
          if(!(j&(j-1)))safe=false;
       }
       if(safe){
          fprintf(o,"PARALLEL %llu %llu\n",tag,it.first);fflush(o);return true;
       }
    }
    bool two=false,one=false;
    for(V p=m;p;p&=p-1){
       int j=__builtin_ctzll(p);
       if(((j+2)&(j+1))==0)two=true;
       if(j>=3&&((j+1)&j)==0)one=true;
    }
    if(k==0&&!two){fprintf(o,"TWO %llu\n",tag);fflush(o);return true;}
    if(k<=1&&!(m&2)&&!one){fprintf(o,"ONE %llu\n",tag);fflush(o);return true;}
  }
  return false;
}
bool subsets(Base&g,int off,FILE*o){
   if(test(g,o))return true;
   for(int i=0;i<g.n;i++)if(!(g.deg[i]&1))
     for(V p=g.g[i]&((1ULL<<i)-1);p;p&=p-1){
         int j=__builtin_ctzll(p);
         int k=i*g.n+j;
         if(k<off || (g.deg[j]&1))continue;
         g.omit(i,j);
         if(connected(g)&&subsets(g,k+1,o))return true;
         g.edge(i,j);
     }
   return false;
}
int main(int argc,char**argv){
#ifdef _WIN32
 SetPriorityClass((void*)-1,64);
#endif
 FILE *o=fopen("profiles.out","w");
 gen.seed(35244);int runs=atoi(argv[1]),steps=atoi(argv[2]);
 for(int n=3;n<=atoi(argv[3])&&n<=M;n++){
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
        if(b==3){tight++; if((t%17==0||t==steps-1)&&subsets(h,0,o)){fclose(o);return 0;}}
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
