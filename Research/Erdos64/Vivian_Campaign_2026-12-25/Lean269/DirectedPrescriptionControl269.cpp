// Independent directed max-flow check of two mixed prescribed arcs.
// Exhaust all labelled graphs through six sites, restricting to min-degree
// three, two-edge-cut lower bound and the actual CW-1 incidence condition.
// These are controls, not dyadic-free counterexamples.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
#include <queue>
using namespace std;
struct Edge{int u,v;};
using U=unsigned;
int n;
U adj[12];
vector<Edge> arcs;
bool capacity(){
 U full=(1u<<n)-1;
 for(U S=1;S<=full;S++){
   int c=0,bound=2*(popcount(S)-1);
   for(int v=0;v<n;v++)if(!(S>>v&1)){
      int d=popcount(adj[v]&S);
      c+=min(2,max(0,d-1));
   }
   if(c>bound)return false;
 }
 return true;
}
bool cut2(){
 U full=(1u<<n)-1;
 for(U A=1;A<full;A++){
  int c=0;for(int v=0;v<n;v++)if(A>>v&1)c+=popcount(adj[v]&(full^A));
  if(c<2)return false;
 }
 return true;
}
int test(vector<int> P,vector<int> F){
 int qo[12],qi[12],fo[12]={},fi[12]={};
 fill(qo,qo+n,2);fill(qi,qi+n,2);
 for(int i:P)qo[arcs[i].u]--,qi[arcs[i].v]--;
 for(int i:F)fo[arcs[i].u]++,fi[arcs[i].v]++;
 for(int v=0;v<n;v++)if(qo[v]<0||qi[v]<0||2+fo[v]>popcount(adj[v])||2+fi[v]>popcount(adj[v]))return -1;
 int mat[26][26]={},src=2*n,sink=src+1,need=0;
 for(int v=0;v<n;v++)mat[src][v]=qo[v],mat[n+v][sink]=qi[v],need+=qo[v];
 for(int i=0;i<(int)arcs.size();i++)if(find(P.begin(),P.end(),i)==P.end()&&find(F.begin(),F.end(),i)==F.end())mat[arcs[i].u][n+arcs[i].v]=1;
 int got=0;
 while(true){
  int par[26];fill(par,par+26,-1);par[src]=src;queue<int> q;q.push(src);
  while(!q.empty()&&par[sink]<0){int u=q.front();q.pop();for(int v=0;v<=sink;v++)if(mat[u][v]>0&&par[v]<0)par[v]=u,q.push(v);}
  if(par[sink]<0)break;
  int d=100;for(int v=sink;v!=src;v=par[v])d=min(d,mat[par[v]][v]);
  for(int v=sink;v!=src;v=par[v])mat[par[v]][v]-=d,mat[v][par[v]]+=d;
  got+=d;
 }
 return got==need;
}
void make_arcs(){arcs.clear();for(int u=0;u<n;u++)for(int v=0;v<n;v++)if(adj[u]>>v&1)arcs.push_back({u,v});}
void controls(){
 n=10;fill(adj,adj+n,0u);
 auto add=[](int a,int b){adj[a]|=1u<<b;adj[b]|=1u<<a;};
 for(int off:{0,5}){for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(i!=0||j!=1)add(off+i,off+j);add(off,off+4);add(off+1,off+4);}
 add(4,9);make_arcs();int a=-1,b=-1;for(int i=0;i<(int)arcs.size();i++){if(arcs[i].u==4&&arcs[i].v==9)a=i;if(arcs[i].u==9&&arcs[i].v==4)b=i;}
 cout<<"bridge control min3=1 CW1="<<capacity()<<" cut2="<<cut2()<<" require 4->9 forbid 9->4 result="<<test({a},{b})<<" (0 means impossible despite local degree capacity)"<<endl;
}
int main(){
 for(n=4;n<=6;n++){
  vector<pair<int,int>> pairs;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)pairs.push_back({a,b});
  uint64_t carriers=0,attempts=0,invalid=0,fail=0, mixed=0;
  for(U g=0;g<(1u<<pairs.size());g++){
   fill(adj,adj+n,0u);for(int i=0;i<(int)pairs.size();i++)if(g>>i&1){auto[a,b]=pairs[i];adj[a]|=1u<<b;adj[b]|=1u<<a;}
   bool ok=true;for(int v=0;v<n;v++)if(popcount(adj[v])<3){ok=false;break;}
   if(!ok||!capacity()||!cut2())continue;
   ++carriers;make_arcs();
   auto check=[&](vector<int>P,vector<int>F){int h=test(P,F);if(h<0)++invalid;else {++attempts;if(!P.empty()&&!F.empty())++mixed;if(!h)++fail;}};
   check({},{});
   for(int i=0;i<(int)arcs.size();i++){
    check({i},{});check({},{i});
    for(int j=i+1;j<(int)arcs.size();j++){
      check({i,j},{});check({},{i,j});check({i},{j});check({j},{i});
    }
   }
  }
  cout<<"n="<<n<<" carriers="<<carriers<<" feasible_local_tests="<<attempts<<" mixed="<<mixed<<" invalid_local="<<invalid<<" failures="<<fail<<endl;
 }
 controls();
}
