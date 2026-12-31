#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <random>
#include <numeric>
#include <vector>
using U=unsigned long long;
using namespace std;
static mt19937 gen(641237);
struct G {
 int n,e=0,deg[48]={},iL[48][3]={},ne[48][3]={},vA[64]={},vB[64]={};
 U inc[48]={};
 bool add(int a,int b) {
   if(a==b || (inc[a]&inc[b]))return false;
   if(deg[a]>=3||deg[b]>=3)abort();
   inc[a]|=1ULL<<e; inc[b]|=1ULL<<e;
   vA[e]=a; vB[e]=b;
   iL[a][deg[a]]=iL[b][deg[b]]=e;
   ne[a][deg[a]++]=b; ne[b][deg[b]++]=a; e++;return true;
 }
 U cyc[48]={}; int r=0;
 bool basis(){
   int q[48]={},tail=1; U visit=1,path[48]={},tree=0;
   for(int i=0;i<tail;i++){
     int a=q[i];
     for(int j=0;j<deg[a];j++){
       int b=ne[a][j]; if((visit>>b)&1)continue;
       tree|=1ULL<<iL[a][j];path[b]=path[a]|(1ULL<<iL[a][j]);
       visit|=1ULL<<b;q[tail++]=b;
     }
   }
   if(tail<n)return false;
   for(int i=0;i<e;i++)if(!((tree>>i)&1))cyc[r++]=path[vA[i]]^path[vB[i]]^(1ULL<<i);
   return true;
 }
 int score(U S){
    int tot=0;
    while(S){
      int e0=__builtin_ctzll(S),u=vA[e0],v=vB[e0],cnt=1;
      S^=1ULL<<e0;
      while(v!=u){
        int j=__builtin_ctzll(S&inc[v]);
        S^=1ULL<<j; v=vA[j]^vB[j]^v; cnt++;
      }
      tot+=cnt&-cnt;
    }
    return tot;
 }
 int maxval(int stop){
    int hi=0;U S=0;
    for(int i=1;i<(1<<r);i++){
      S^=cyc[__builtin_ctz(i)];
      hi=max(hi,score(S));
      if(hi>stop)break;
    }
    return hi;
 }
 void print(){
    for(int i=0;i<e;i++)printf(" %d-%d",vA[i],vB[i]);printf("\n");fflush(stdout);
 }
};
// Search using pair switches for cubic graphs with low packed valuation.
// Scoring visits every cycle subgraph, with early cut for larger scores.
#include <array>
#include <cmath>
#include <tuple>
using P=pair<int,int>;
struct Sol {
 array<P,64> es{};
 int n,d,k;
 G graph(){
  G g;g.n=n;
  for(int i=0;i<k;i++)if(!g.add(es[i].first,es[i].second)){g.n=0;break;}
  return g;
 }
 static Sol start(int n,int d){
   Sol x;x.n=n;x.d=d;x.k=(3*n-d)/2;
   vector<int>s;
   for(int i=0;i<n;i++)for(int j=(i<d);j<3;j++)s.push_back(i);
   for(;;){
    shuffle(s.begin(),s.end(),gen);
    for(int i=0;i<x.k;i++)x.es[i]={s[2*i],s[2*i+1]};
    G g=x.graph();
    if(g.n&&g.basis())return x;
   }
 }
 int switch2(){
   int i=gen()%k,j=gen()%k;
   if(es[i].first==es[j].first||es[i].first==es[j].second||es[i].second==es[j].first||es[i].second==es[j].second)return 0;
   if(gen()&1)swap(es[i].first,es[i].second);
   swap(es[i].first,es[j].second);
   return 1;
 }
 pair<int,double> eval(int cut){
   G g=graph();
   if(!g.n||!g.basis())return {100,1.e12};
   int hi=0;double sum=0;U S=0;
   for(int i=1;i<(1<<g.r);i++){
       S^=g.cyc[__builtin_ctz(i)];
       int val=g.score(S);
       hi=max(hi,val);
       if(hi>cut)return {hi,1.e12};
       sum+=ldexp(1.,val*3);
   }
   return {hi,log2(sum)/3.0};
 }
};
int main(int argc,char**argv){
 if(argc!=6)return 2;
 int minN=atoi(argv[1]),maxN=atoi(argv[2]),runs=atoi(argv[3]),d=atoi(argv[4]),iters=atoi(argv[5]);
 if(d<0||d>3||minN<4||minN>maxN||maxN>30||runs<=0||iters<=0)return 2;
 for(int n=minN;n<=maxN;n++){
   if(n<4||n>30||((3*n-d)%2))continue;
   Sol best;pair<int,double> be={100,1.e12};
   for(int r=0;r<runs;r++){
    Sol x=Sol::start(n,d);
    auto v=x.eval(90);
    if(be.first==100){be=v;best=x;}
    for(int i=0;i<iters;i++){
       Sol y=x;
       if(!y.switch2())continue;
       if(!(gen()%8))y.switch2();
       double t=.01+1.5*pow(.001,double(i)/iters);
       double z=v.second-t*log((1.0+gen())/4294967296.);
       auto w=y.eval(int(z));
       if(w.second<1.e9&&w<be){be=w;best=y;}
       if(w.second<=z){x=y;v=w;}
    }
    if(3*be.first<=n)break;
   }
   printf("n %d d %d min %d val %.2f",n,d,be.first,be.second);G g=best.graph();if(!g.n||!g.basis()||g.maxval(100)!=be.first)abort();g.print();
 }
}
