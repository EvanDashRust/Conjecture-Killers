// Independent admissibility by inserting the path and searching vertex sequences.
#include<cstdint>
#include<algorithm>
#include<cassert>
using namespace std;
namespace {
struct Graph{
 int n;
 struct Neighbors{int k=0;int to[80];} G[80];
 bool used[80]={};
 int maxx, maxall, low[2][2],bound;
 void link(int i,int j){G[i].to[G[i].k++]=j;G[j].to[G[j].k++]=i;}
 bool bad(int v,int t,int x,int y,int z){
  if(v==t)return x==0||y==0||z==0;
  if(max({x,y,z})<=0)return false;
  used[v]=true;
  for(int a=0;a<G[v].k;a++){int k=G[v].to[a];if(!used[k]&&bad(k,t,x-1,y-1,z-1))return true;}
  used[v]=false;
  return false;
 }
 bool fail(int root,int v,int len){
  if(v==2||v==3){
   maxall=max(maxall,len);
   if(!used[5-v]){
    if(len<low[root][v-2])return true;
    if(v==2)maxx=max(maxx,len);
   }
   if(maxall+maxx>bound)return true;
   if(used[5-v])return false;
  }
  used[v]=true;
  for(int a=0;a<G[v].k;a++){int k=G[v].to[a];if(!used[k]&&fail(root,k,len+1))return true;}
  used[v]=false;
  return false;
 }
};
}
extern "C" uint64_t admissible(int n,int* edges,int i,int j,int c,int d,int x,int w,int visits){
 int A=x+w-c-d, bound=2*A+3;
 assert(n+bound<=80&&bound<63&&i<j);
 uint64_t answer=0;
 Graph base;
 for(int a=0;a<n;a++){for(int b=a+1;b<n;b++)if(edges[a*n+b])base.link(a,b);}
 base.low[0][0]=x-c;base.low[0][1]=w-c;base.low[1][0]=x-d;base.low[1][1]=w-d;
 base.maxx=max(1,x-min(c,d))+(visits?(c==2&&d==2?2:3):0);
 base.maxall=max(1,w-c)+max(1,x-c)+max(1,x-d);base.bound=bound;
 for(int r=1;r<bound;r++){
  if(r==1&&(edges[i*n+j]||(i==0&&j==1)||(i==2&&j==3)))continue;
  Graph g=base;
  if(r<8&&g.bad(i,j,4-r,8-r,-1))continue;
  int prev=i;
  for(int a=0;a<r-1;a++){g.link(prev,n+a);prev=n+a;}
  g.link(prev,j);
  if(g.fail(0,0,0)||g.fail(1,1,0))continue;
  if(c==2&&d==2?g.bad(0,1,4,5,-1):g.bad(0,1,2,6,c==d?-1:5))continue;
  answer|=uint64_t(1)<<r;
 }
 return answer;
}
