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
int main(int argc,char**argv){
 if(argc!=5)return 2;
 int minN=atoi(argv[1]),maxN=atoi(argv[2]),tests=atoi(argv[3]),d=atoi(argv[4]);
 if(d<0||d>3||minN<4||minN>maxN||maxN>40||tests<=0)return 2;
 for(int n=minN;n<=maxN;n++){
   if(n<4||n>40||((3*n-d)%2))continue;
   int hi=n,bad=0,weak=0,third=0,eq=0;
   vector<int> sockets;
   for(int i=0;i<n;i++)for(int j=0;j<3-(i<d);j++)sockets.push_back(i);
   G save;
   for(int t=0;t<tests;){
     shuffle(sockets.begin(),sockets.end(),gen);
     G g;g.n=n;
     bool ok=true;
     for(int j=0;j<int(sockets.size());j+=2){
       if(!g.add(sockets[j],sockets[j+1])){ok=false;break;}
     }
     if(!ok||!g.basis())continue;
     t++;
     int h=g.maxval(max(g.r,hi));
     if(h<g.r)bad++;
     if(h==g.r)eq++;
     if(2*h<n)weak++;
     if(3*h<=n)third++;
     if(t==1||h<hi){hi=h;save=g;}
   }
   printf("n %d d %d r %d tests %d min %d belowrank %d equalrank %d belowhalf %d notabovethird %d",n,d,save.r,tests,hi,bad,eq,weak,third);
   save.print();
 }
}
