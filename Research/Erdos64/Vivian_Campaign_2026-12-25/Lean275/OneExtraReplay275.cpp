// Independent exact path/chord/unit-tripod recursion for b=30, max_n=32.
// All 31 initial vertices lie on the s,t path, only one vertex may be added.
// No collaborator implementation is used.
#include <array>
#include <atomic>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>
#include <algorithm>
using U=uint32_t;
constexpr int b=30,cap=32;
constexpr U poles=1u|(1u<<b);
int pc(U x){return std::popcount(x);}int first(U x){return std::countr_zero(x);}
struct G { int n=31;std::array<U,cap>g{}; };
struct Stats {long long nodes=0,leaves=0,chords=0,tripods=0,hamCuts=0,tests=0,pathStates=0,hamStates=0;int depth=0;};
std::atomic<bool> stop{false},found{false};
std::chrono::steady_clock::time_point deadline;
std::mutex outmu;
U full(int n){return n==32?~U(0):(1u<<n)-1;}
void edge(G&g,int a,int b){g.g[a]|=1u<<b;g.g[b]|=1u<<a;}
void paths(const G&g,int v,int rem,U used,U&c,Stats&st){
 if(!c)return;
 ++st.pathStates;
 if((st.pathStates&65535)==0&&std::chrono::steady_clock::now()>deadline){stop=true;return;}
 if(stop)return;
 if(rem==g.n-pc(used)&&rem>1){
  U avail=(full(g.n)&~used)|(1u<<v);
  int leaves=0;
  for(U t=avail&~(1u<<v);t;t&=t-1){
   int w=first(t),d=pc(g.g[w]&avail);
   if(!d)return;
   if(d==1){if(++leaves>1||!(c>>w&1))return;}
  }
 }
 if(!rem){c&=~(1u<<v);return;}
 U nb=g.g[v]&~used;
 if(rem==1){c&=~nb;return;}
 while(nb&&c&&!stop){int w=first(nb);nb&=nb-1;paths(g,w,rem-1,used|(1u<<w),c,st);}
}
bool hamilton(const G&g,Stats&st){
 if(g.n<32)return false;
 // Exact s-t Hamilton path test. Direct use of a consecutive pair of
 // old path vertices joined to x yields a 31-edge path immediately.
 if(g.g[31]&(g.g[31]<<1))return true;
 auto dfs=[&](auto&&self,int v,U used)->bool{
  ++st.hamStates;
  if((st.hamStates&65535)==0&&std::chrono::steady_clock::now()>deadline){stop=true;return false;}
  if(stop)return false;
  if(v==b)return used==~U(0);
  U avail=(~used)|(1u<<v);
  for(U q=avail&~(1u<<v);q;q&=q-1){int w=first(q);int d=pc(g.g[w]&avail);
   if(!d||((w!=b)&&d<2))return false;
  }
  U nb=g.g[v]&~used;
  if(pc(used)!=31)nb&=~(1u<<b);
  while(nb){int w=first(nb);nb&=nb-1;if(self(self,w,used|(1u<<w)))return true;}
  return false;
 };
 return dfs(dfs,0,1u);
}
bool localChord(const G&g,int u,int v,const std::array<int,cap>&degree,U high){
 if(u==v||(g.g[u]>>v&1))return false;
 if(((1u<<u)|(1u<<v))==poles)return false;
 int du=degree[u]+1,dv=degree[v]+1;
 if(((poles>>u&1)&&du>2)||((poles>>v&1)&&dv>2))return false;
 if(du>=4&&((g.g[u]|(1u<<v))&(high|poles)))return false;
 if(dv>=4&&((g.g[v]|(1u<<u))&(high|poles)))return false;
 if(du>=4&&dv>=4)return false;
 return true;
}
struct Move{int u,v,w;}; // chord w=-1, or three feet for new x
bool tripodLocal(const G&g,int u,int v,int w,const std::array<int,cap>&degree,U high){
 U feet=(1u<<u)|(1u<<v)|(1u<<w),newHigh=high;
 for(int a:{u,v,w}){
  if((poles>>a&1)&&degree[a]>=2)return false;
  if(degree[a]+1>=4)newHigh|=1u<<a;
 }
 for(int a:{u,v,w}){
  if((newHigh>>a&1)&&(g.g[a]&(newHigh|poles)))return false;
  if((poles>>a&1)&&(g.g[a]&newHigh))return false;
 }
 // Consecutive x-neighbors immediately create a terminal Hamilton path.
 if(feet&(feet<<1))return false;
 return true;
}
std::vector<Move> choose(const G&g,Stats&st,bool&complete){
 std::array<int,cap>d{};U high=0;
 for(int i=0;i<g.n;i++){d[i]=pc(g.g[i]);if(d[i]>=4)high|=1u<<i;}
 std::array<U,cap> known{},allowed{},knownT{},allowedT{};
 auto chordSet=[&](int v){
  U c=0;for(int j=0;j<g.n;j++)if(localChord(g,v,j,d,high))c|=1u<<j;
  U todo=c&~known[v],good=c&known[v]&allowed[v],ok=todo;
  if(ok){st.tests+=pc(ok);for(int len:{3,7,15,31})if(len<g.n)paths(g,v,len,1u<<v,ok,st);}
  known[v]|=todo;allowed[v]|=ok;
  for(U q=todo;q;q&=q-1){int j=first(q);known[j]|=1u<<v;if(ok>>j&1)allowed[j]|=1u<<v;}
  return good|ok;
 };
 auto pairSet=[&](int v){
  U c=full(g.n)&~(1u<<v),todo=c&~knownT[v],ok=todo;
  // Each pair of tripod feet is joined to x by an actual length-2 path.
  if(ok){st.tests+=pc(ok);for(int len:{2,6,14,30})if(len<g.n)paths(g,v,len,1u<<v,ok,st);}
  knownT[v]|=todo;allowedT[v]|=ok;
  for(U q=todo;q;q&=q-1){int j=first(q);knownT[j]|=1u<<v;if(ok>>j&1)allowedT[j]|=1u<<v;}
  return allowedT[v];
 };
 std::vector<Move> best;bool firstSite=true;complete=true;
 for(int i=g.n-1;i>=0;i--){
  if(stop)return {};
  int need=(poles>>i&1)?2:3;
  if(d[i]>=need)continue;
  complete=false;std::vector<Move>m;
  U c=chordSet(i);for(;c;c&=c-1)m.push_back({i,first(c),-1});
  if(!firstSite&&m.size()>=best.size())continue;
  if(g.n==31){
   U p=pairSet(i);
   for(U q=p;q;q&=q-1){
    int j=first(q);U r=(q&(q-1))&pairSet(j);
    for(;r;r&=r-1){int k=first(r);if(tripodLocal(g,i,j,k,d,high))m.push_back({i,j,k});
     if(!firstSite&&m.size()>=best.size())break;}
    if(!firstSite&&m.size()>=best.size())break;
   }
  }
  if(m.empty())return {};
  if(firstSite||m.size()<best.size()){best.swap(m);firstSite=false;}
 }
 return best;
}
G apply(G g,Move m){if(m.w<0)edge(g,m.u,m.v);else{g.n++;edge(g,m.u,31);edge(g,m.v,31);edge(g,m.w,31);}return g;}
void search(const G&g,int depth,Stats&st){
 if(stop||found)return;
 ++st.nodes;st.depth=std::max(st.depth,depth);
 if((st.nodes&1023)==0&&std::chrono::steady_clock::now()>deadline){stop=true;return;}
 if(g.n==32&&hamilton(g,st)){++st.hamCuts;++st.leaves;return;}
 bool complete=false;auto moves=choose(g,st,complete);if(stop)return;
 if(complete){found=true;std::lock_guard<std::mutex>l(outmu);std::cout<<"CANDIDATE n="<<g.n<<std::endl;for(int i=0;i<g.n;i++)std::cout<<i<<" "<<g.g[i]<<std::endl;return;}
 if(moves.empty()){++st.leaves;return;}
 for(auto m:moves){if(stop||found)return;if(m.w<0)++st.chords;else ++st.tripods;search(apply(g,m),depth+1,st);}
}
int main(){
 G g;for(int i=0;i<b;i++)edge(g,i,i+1);
 deadline=std::chrono::steady_clock::now()+std::chrono::seconds(600);
 Stats root;bool complete=false;auto moves=choose(g,root,complete);root.nodes++;
 std::atomic<size_t>next{0};std::array<Stats,4>res;std::vector<std::thread>threads;
 for(int t=0;t<4;t++)threads.emplace_back([&,t]{while(!stop&&!found){size_t i=next++;if(i>=moves.size())break;auto m=moves[i];if(m.w<0)res[t].chords++;else res[t].tripods++;search(apply(g,m),1,res[t]);}});
 for(auto&t:threads)t.join();
 for(auto&s:res){root.nodes+=s.nodes;root.leaves+=s.leaves;root.chords+=s.chords;root.tripods+=s.tripods;root.hamCuts+=s.hamCuts;root.tests+=s.tests;root.pathStates+=s.pathStates;root.hamStates+=s.hamStates;root.depth=std::max(root.depth,s.depth);}
 std::cout<<"b=30 max_n=32 root_moves="<<moves.size()<<" nodes="<<root.nodes<<" leaves="<<root.leaves<<" chords="<<root.chords<<" tripods="<<root.tripods<<" Hamilton_prunes="<<root.hamCuts<<" max_depth="<<root.depth<<" pair_tests="<<root.tests<<" path_states="<<root.pathStates<<" Hamilton_states="<<root.hamStates<<" result="<<(stop?"TIMEOUT":found?"CANDIDATE":"CLOSED")<<std::endl;
}
