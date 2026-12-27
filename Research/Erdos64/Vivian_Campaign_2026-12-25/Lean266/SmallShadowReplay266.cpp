// Independent exact enumeration: process first unresolved branch pair.
// Physical graph DFS, no use of pair-shadow cycle-label logic.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int n, pidx[8][8], best; uint64_t leaves, accepted, maximizers;
vector<pair<int,int>> pairs;
vector<vector<int>> adj;
vector<int> chosen;
bool dfsCycle(int start,int v,int depth,uint64_t seen,int target){
  if(depth==target) return find(adj[v].begin(),adj[v].end(),start)!=adj[v].end();
  for(int w:adj[v]) if(w>start && !(seen>>w&1))
    if(dfsCycle(start,w,depth+1,seen|(1ull<<w),target)) return true;
  return false;
}
bool hasCycle(int L){
  for(int i=0;i<(int)adj.size();++i) if(dfsCycle(i,i,1,1ull<<i,L)) return true;
  return false;
}
void pick(vector<int> s,uint32_t m,int score);
void go(uint32_t m,int score){
  if(!m){
    ++leaves;
    if(hasCycle(4)||hasCycle(8)) return;
    ++accepted;
    if(score>best) best=score,maximizers=1;
    else if(score==best) ++maximizers;
    return;
  }
  int i=__builtin_ctz(m);auto [a,b]=pairs[i];
  uint32_t rem=m&~(1u<<i);
  go(rem,score); // pair omitted, cannot later belong to a triple
  pick({a,b},rem,score+1);
  for(int c=0;c<n;c++) if(c!=a&&c!=b){
    uint32_t mask=(1u<<pidx[a][c])|(1u<<pidx[b][c]);
    if((rem&mask)==mask) pick({a,b,c},rem&~mask,score+2);
  }
}
void pick(vector<int> s,uint32_t m,int score){
  int v=adj.size();adj.push_back(s);
  for(int x:s) adj[x].push_back(v);
  go(m,score);
  for(int x:s) adj[x].pop_back();
  adj.pop_back();
}
int main(){
  for(n=1;n<=6;n++){
    pairs.clear();adj.assign(n,{});best=-1;leaves=accepted=maximizers=0;
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) pidx[i][j]=pidx[j][i]=pairs.size(),pairs.push_back({i,j});
    go((1u<<pairs.size())-1,0);
    cout<<"n="<<n<<" leaves="<<leaves<<" accepted="<<accepted<<" max="<<best<<" maximizers="<<maximizers<<"\n";
  }
}
