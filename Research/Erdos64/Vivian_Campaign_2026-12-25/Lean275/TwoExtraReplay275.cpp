// Independent exact path/chord/unit-tripod recursion for b=29, max_n=32.
// All 30 initial vertices lie on the s,t path, only two vertices may be added.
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
constexpr int b=29,cap=32;
constexpr U poles=1u|(1u<<b);
int pc(U x){return std::popcount(x);}int first(U x){return std::countr_zero(x);}
struct G { int n=30;std::array<U,cap>g{}; };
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
bool longTerminal(const G&g,Stats&st){
 if(g.n<=b+1)return false;
 for(int x=b+1;x<g.n;x++){
   U near=g.g[x]&((1u<<(b+1))-1);if(near&(near<<1))return true;
 }
 // Reuse the independent old-path endpoint search for forbidden
 // terminal length 30 or 31. This is a direct simple path test.
 U target=1u<<b;
 for(int ell=b+1;ell<g.n && target;ell++)paths(g,0,ell,1u,target,st);
 return target==0;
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
struct Move{int u,v,w,longFoot=-1;}; // chord w=-1, or three feet for new x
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

 return true;
}
std::vector<Move> choose(const G&g,Stats&st,bool&complete){
 std::array<int,cap>d{};U high=0;
 for(int i=0;i<g.n;i++){d[i]=pc(g.g[i]);if(d[i]>=4)high|=1u<<i;}
 std::array<U,cap> known{},allowed{},knownT{},allowedT{},knownT3{},allowedT3{};
 auto chordSet=[&](int v){
  U c=0;for(int j=0;j<g.n;j++)if(localChord(g,v,j,d,high))c|=1u<<j;
  U todo=c&~known[v],good=c&known[v]&allowed[v],ok=todo;
  if(ok){st.tests+=pc(ok);for(int len:{3,7,15,31})if(len<g.n)paths(g,v,len,1u<<v,ok,st);}
  known[v]|=todo;allowed[v]|=ok;
  for(U q=todo;q;q&=q-1){int j=first(q);known[j]|=1u<<v;if(ok>>j&1)allowed[j]|=1u<<v;}
  return good|ok;
 };
 auto pairSet=[&](int v,int cost){
  auto &kn=cost==2?knownT:knownT3;auto &al=cost==2?allowedT:allowedT3;
  U c=full(g.n)&~(1u<<v),todo=c&~kn[v],ok=todo;
  if(ok){st.tests+=pc(ok);for(int D:{4,8,16,32}){int len=D-cost;if(len>0&&len<g.n)paths(g,v,len,1u<<v,ok,st);}}
  kn[v]|=todo;al[v]|=ok;
  for(U q=todo;q;q&=q-1){int j=first(q);kn[j]|=1u<<v;if(ok>>j&1)al[j]|=1u<<v;}
  return al[v];
 };
 std::vector<Move> best;bool firstSite=true;complete=true;
 for(int i=g.n-1;i>=0;i--){
  if(stop)return {};
  int need=(poles>>i&1)?2:3;
  if(d[i]>=need)continue;
  complete=false;std::vector<Move>m;
  U c=chordSet(i);for(;c;c&=c-1)m.push_back({i,first(c),-1});
  if(!firstSite&&m.size()>=best.size())continue;
  if(g.n<cap){
   U p=pairSet(i,2);
   for(U q=p;q;q&=q-1){
    int j=first(q);U r=(q&(q-1))&pairSet(j,2);
    for(;r;r&=r-1){int k=first(r);if(tripodLocal(g,i,j,k,d,high))m.push_back({i,j,k,-1});
     if(!firstSite&&m.size()>=best.size())break;}
    if(!firstSite&&m.size()>=best.size())break;
   }
   if(g.n+2<=cap&&(firstSite||m.size()<best.size())){
    // Exactly one arm has length two; the others have length one.
    // long foot i (v attaches to y which leads to x): this option is
    // included even though a genuine full comparison can take x
    // immediately adjacent to any chosen deficient old site.
    U p3=pairSet(i,3);
    for(U q=p3;q;q&=q-1){
      int j=first(q);U rr=(q&(q-1))&pairSet(j,2);
      for(;rr;rr&=rr-1){int k=first(rr);if(tripodLocal(g,i,j,k,d,high))m.push_back({i,j,k,i});
       if(!firstSite&&m.size()>=best.size())break;}
      if(!firstSite&&m.size()>=best.size())break;
    }
    // Long foot j or k: choose the other unit foot j then the long foot k.
    if(firstSite||m.size()<best.size())for(U q=p;q;q&=q-1){
      int j=first(q);U rr=p3&pairSet(j,3)&~(1u<<j);
      for(;rr;rr&=rr-1){int k=first(rr);if(tripodLocal(g,i,j,k,d,high))m.push_back({i,j,k,k});
       if(!firstSite&&m.size()>=best.size())break;}
      if(!firstSite&&m.size()>=best.size())break;
    }
   }
  }
  if(m.empty())return {};
  if(firstSite||m.size()<best.size()){best.swap(m);firstSite=false;}
 }
 return best;
}
G apply(G g,Move m){if(m.w<0)edge(g,m.u,m.v);else{int x=g.n++;int y=-1;if(m.longFoot>=0){y=g.n++;edge(g,x,y);}for(int a:{m.u,m.v,m.w})edge(g,a,a==m.longFoot?y:x);}return g;}
void search(const G&g,int depth,Stats&st){
 if(stop||found)return;
 ++st.nodes;st.depth=std::max(st.depth,depth);
 if((st.nodes&1023)==0&&std::chrono::steady_clock::now()>deadline){stop=true;return;}
 if(g.n>b+1&&longTerminal(g,st)){++st.hamCuts;++st.leaves;return;}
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
 std::cout<<"b=29 max_n=32 root_moves="<<moves.size()<<" nodes="<<root.nodes<<" leaves="<<root.leaves<<" chords="<<root.chords<<" tripods="<<root.tripods<<" long_terminal_prunes="<<root.hamCuts<<" max_depth="<<root.depth<<" pair_tests="<<root.tests<<" path_states="<<root.pathStates<<" Hamilton_states="<<root.hamStates<<" result="<<(stop?"TIMEOUT":found?"CANDIDATE":"CLOSED")<<std::endl;
}
