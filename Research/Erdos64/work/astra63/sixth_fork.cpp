// Adaptation of Vivian 691 (c25c5771) for deterministic independent seed attempts.
#include <algorithm>
#include <bitset>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <iostream>
#include <map>
#include <mutex>
#include <string>
#include <thread>
#include <unordered_set>
#include <vector>
using namespace std;
static constexpr int CAP=260;
static constexpr int DYS[5]={4,8,16,32,64};
static uint16_t dm[64];
struct G {
 vector<vector<int>> a;
 vector<int> h, leaf;
 int add(int x){int i=a.size(); a.emplace_back();h.push_back(x);return i;}
 void edge(int u,int v){a[u].push_back(v);a[v].push_back(u);}
 void unedge(int u,int v){if(a[u].back()!=v||a[v].back()!=u)abort();a[u].pop_back();a[v].pop_back();}
 void pop(){a.pop_back();h.pop_back();}
};
string partitionKey(const vector<vector<int>>&paths,bool reverseOrder){
 int p=paths.size(); string s;
 for(int h=1;h<=6;h++){map<int,int> id;for(int j=0;j<p;j++){int v=paths[reverseOrder?p-1-j:j][h];auto it=id.find(v);if(it==id.end())it=id.emplace(v,id.size()).first;s.push_back(char('0'+it->second));}}
 return s;
}
string seedKey(const G&g){
 vector<vector<int>> paths;
 for(int v:g.leaf){vector<int>P={v};while(g.h[v]<6){int w=-1;for(int u:g.a[v])if(g.h[u]==g.h[v]+1){if(w!=-1)abort();w=u;}if(w<0)abort();v=w;P.push_back(v);}paths.push_back(P);}
 return min(partitionKey(paths,false),partitionKey(paths,true));
}
struct Gen{
 G g;vector<G> seeds[7];unordered_set<string> keys[7];uint64_t count[7]={};int limit=6;
 bool seen[CAP];uint8_t valid[CAP];int remain;
 void paths(int u,int l){if(valid[u])for(int D:DYS)if(l+g.h[u]+1==D){valid[u]=0;--remain;break;}if(!remain||l>=62)return;for(int v:g.a[u])if(!seen[v]){seen[v]=1;paths(v,l+1);seen[v]=0;if(!remain)break;}}
 void rec(int prev,int p){
  ++count[p];string k=seedKey(g);if(keys[p].insert(k).second)seeds[p].push_back(g);
  if(p==limit)return;
  int n=g.a.size();memset(valid,0,sizeof(valid));remain=0;for(int u=0;u<n;u++)if(g.h[u]>0){valid[u]=1;remain++;}
  memset(seen,0,sizeof(seen));seen[prev]=1;paths(prev,0);
  vector<int> good;for(int u=0;u<n;u++)if(valid[u])good.push_back(u);
  for(int u:good){int v=u;for(int h=g.h[u]-1;h>=0;h--){int w=g.add(h);g.edge(v,w);v=w;}g.edge(prev,v);g.leaf.push_back(v);rec(v,p+1);g.leaf.pop_back();g.unedge(prev,v);while((int)g.a.size()>n){int w=g.a.size()-1,v0=g.a[w][0];g.unedge(v0,w);g.pop();}}
 }
 void run(){int v=g.add(6);for(int h=5;h>=0;h--){int u=g.add(h);g.edge(v,u);v=u;}g.leaf.push_back(v);rec(v,1);}
};
struct Stats{uint64_t nodes=0,children=0,visits=0,options=0,cycle=0,longer=0,rank=0;int depth=0,order=0;string fail;};
static vector<string> allowedFive;
struct Solver{
 G g;int p;string target;Stats s; uint64_t maxNodes=100000;int maxDepth=100;bool useRank=true,useExact=false;int variant=0; uint64_t budget=0; uint64_t ticks=0; bool timed=false; bool expire(){if((++ticks&2047)==0 && ticks>budget){timed=true;s.fail="time";}return timed;}
 bool seen[CAP];uint16_t allowed[CAP];int remain;
 vector<int> path; bool zseen[CAP];
 Solver(const G&seed,int q):g(seed),p(q),target("011020110201102011020000000000"){}
 bool zeroWalk(int u,int d,int need){if(d==need)return true;for(int v:g.a[u])if(g.h[v]==0&&!zseen[v]){zseen[v]=1;bool z=zeroWalk(v,d+1,need);zseen[v]=0;if(z)return true;}return false;}
 bool longFrom(int u,int need){memset(zseen,0,sizeof(zseen));zseen[u]=1;return zeroWalk(u,1,need);}
 bool anyLong(int need){for(int u=0;u<(int)g.a.size();u++)if(g.h[u]==0&&longFrom(u,need))return true;return false;}
 bool longer(int x,int y,int l,vector<int>&memo){
  int A=g.h[x],B=g.h[y];
  if(A==0&&B==0&&l==1){g.edge(x,y);bool b=anyLong(p+1);g.unedge(x,y);return b;}
  if(A==0&&B>0&&l==B+1){if(memo[x]<0)memo[x]=longFrom(x,p);return memo[x];}
  if(B==0&&A>0&&l==A+1){if(memo[y]<0)memo[y]=longFrom(y,p);return memo[y];}
  return p==1&&A>0&&B>0&&l==A+B+1;
 }
 uint64_t limitDFS=0;
 void dfs(int u,int L){
  if(s.visits>=limitDFS)return;
  ++s.visits;if(expire())return;uint16_t hit=allowed[u]&dm[L];if(hit){remain-=__builtin_popcount((unsigned)hit);s.cycle+=__builtin_popcount((unsigned)hit);allowed[u]^=hit;}
  if(!remain||L>=63)return;
  for(int v:g.a[u])if(!seen[v]){seen[v]=1;dfs(v,L+1);seen[v]=0;if(!remain||timed||s.visits>=limitDFS)break;}
 }
 vector<pair<int,int>> site(int x,vector<int>&memo){
  ++s.options; // query count; refusal counters count actual individual options
  memset(allowed,0,sizeof(allowed));remain=0;
  for(int y=5;y<(int)g.a.size();y++)if(y!=x){int A=g.h[x],B=g.h[y];for(int l=max(1,abs(A-B));l<=A+B+1;l++){
   if(l==1&&find(g.a[x].begin(),g.a[x].end(),y)!=g.a[x].end())continue;
   if(longer(x,y,l,memo)){s.longer++;continue;}allowed[y]|=1u<<l;remain++;
  }}
  if(remain){memset(seen,0,sizeof(seen));seen[x]=1;dfs(x,0);}if(timed)return {};
  vector<pair<int,int>>opts;for(int y=0;y<(int)g.a.size();y++)for(int l=1;l<=13;l++)if(allowed[y]&(1u<<l))opts.emplace_back(y,l);
  if((int)opts.size()!=remain)abort();return opts;
 }
 // Exact lexicographic rank check for a coherent parent assignment of this actual zero path.
 bool assignHeight(const vector<int>& cur,int h){
  if(expire()||h>6)return false;
  vector<int> U,idx;for(int v:cur){auto it=find(U.begin(),U.end(),v);if(it==U.end()){idx.push_back(U.size());U.push_back(v);}else idx.push_back(it-U.begin());}
  vector<vector<int>> opts(U.size());for(int j=0;j<(int)U.size();j++)for(int w:g.a[U[j]])if(g.h[w]==h)opts[j].push_back(w);
  for(auto &a:opts)if(a.empty())abort();
  vector<int> pick(U.size(),-1);
  function<bool(int)> rec=[&](int j){if(expire())return false;
   vector<int> used;int cmp=0;
   for(int i=0;i<p;i++){int v=pick[idx[i]];if(v<0)break;auto it=find(used.begin(),used.end(),v);int k;if(it==used.end()){k=used.size();used.push_back(v);}else k=it-used.begin();
    int t=target[(h-1)*p+i]-'0';if(k!=t){cmp=k<t?-1:1;break;}}
   if(cmp<0)return true;if(cmp>0)return false;
   if(j==(int)U.size()){vector<int>next;for(int k:idx)next.push_back(pick[k]);return assignHeight(next,h+1);}
   vector<int> order=opts[j];stable_sort(order.begin(),order.end(),[&](int v,int w){auto a=find(used.begin(),used.end(),v),b=find(used.begin(),used.end(),w);return (a-used.begin())<(b-used.begin());});
   for(int v:order){pick[j]=v;if(rec(j+1))return true;pick[j]=-1;}return false;
  };
  return rec(0);
 }
 bool greedyLess(const vector<int>&path){
 for(int mode=0;mode<3;mode++){vector<int>cur=path;string key;
  for(int h=1;h<=6;h++){vector<int> U,idx;for(int v:cur){auto it=find(U.begin(),U.end(),v);if(it==U.end()){idx.push_back(U.size());U.push_back(v);}else idx.push_back(it-U.begin());}
   vector<vector<int>>opt(U.size());for(int j=0;j<(int)U.size();j++)for(int v:g.a[U[j]])if(g.h[v]==h)opt[j].push_back(v);
   vector<int>used,pick;for(int j=0;j<(int)U.size();j++){int z=-1;for(int v:used)if(find(opt[j].begin(),opt[j].end(),v)!=opt[j].end()){z=v;break;}if(z<0){if(opt[j].empty())abort();if(mode==0)z=opt[j].front();else if(mode==1)z=opt[j].back();else{int best=-1;for(int v:opt[j]){int score=0;for(int k=j+1;k<(int)U.size();k++)score+=find(opt[k].begin(),opt[k].end(),v)!=opt[k].end();if(score>best||(score==best&&v<z)){best=score;z=v;}}}used.push_back(z);}pick.push_back(z);}
   vector<int>next,names;for(int j:idx){int v=pick[j];next.push_back(v);auto it=find(names.begin(),names.end(),v);if(it==names.end()){key.push_back('0'+names.size());names.push_back(v);}else key.push_back('0'+(it-names.begin()));}cur=move(next);
   int cmp=key.compare(target.substr(0,key.size()));if(cmp<0)return true;if(cmp>0)break;
  }
 }return false;
 }
 // Enumerate coherent assignments, normalizing only at complete depth.
 bool rejectKey(const string& key) {
  string rev;
  for(int h=0;h<6;h++){
   int id[6]={};int next=0;
   for(int j=4;j>=0;--j){int k=key[5*h+j]-'0';
    if(!id[k])id[k]=++next;
    rev.push_back('0'+id[k]-1);
   }
  }
  string a=min(key,rev);
  if(a<target)return true;
  for(const string& open:allowedFive)if(a==open)return false;
  return true;
 }
 bool bankForm(const vector<int>& cur, int h, string prefix){
  if(expire())return false;
  if(h==7)return rejectKey(prefix);
  vector<int> U,idx;
  for(int i:cur){
   auto it=find(U.begin(),U.end(),i);
   idx.push_back((int)(it-U.begin()));
   if(it==U.end())U.push_back(i);
  }
  vector<int> parent(U.size());
  function<bool(int)> choose=[&](int k){
   if(k==(int)U.size()){
    vector<int> vals,done; string next=prefix;
    for(int j:idx){
     int v=parent[j];
     auto it=find(done.begin(),done.end(),v);
     next.push_back('0'+(it-done.begin()));
     if(it==done.end())done.push_back(v);
     vals.push_back(v);
    }
    return bankForm(vals,h+1,next);
   }
   bool any=false;
   for(int v:g.a[U[k]])if(g.h[v]==h){
    any=true;parent[k]=v;
    if(choose(k+1))return true;
    if(timed)return false;
   }
   if(!any)abort();
   return false;
  };
  return choose(0);
 }
 bool rankWalk(int u,int d){if(expire())return false;if(d==5&&p==5&&!allowedFive.empty())return bankForm(path,1,"");if(d==p)return greedyLess(path)||(useExact&&assignHeight(path,1));for(int v:g.a[u])if(g.h[v]==0&&!zseen[v]){zseen[v]=1;path.push_back(v);bool b=rankWalk(v,d+1);path.pop_back();zseen[v]=0;if(b)return true;}return false;}
 bool rankLower(){if(!useRank||p<=1)return false;memset(zseen,0,sizeof(zseen));for(int u=0;u<(int)g.a.size();u++)if(g.h[u]==0){zseen[u]=1;path={u};bool b=rankWalk(u,1);zseen[u]=0;if(b)return true;}return false;}
 // The 25-site support is fixed before the four final ascents.
 unsigned possible[CAP];
 int lower[25]={};
 bool validSource(int x,bool sole=true) {
  unsigned bit=1u<<x;
  lower[x]=3;
  bool terminal[CAP]={};
  for(int i=25;i<(int)g.a.size();i++)if(possible[i]&bit){
   if(possible[i]!=bit)return false;
   int parents=0;
   for(int j:g.a[i])if(possible[j]&bit){if(g.h[j]==g.h[i])lower[x]=4; if(g.h[j]>g.h[i])++parents;}
   if(parents>1)lower[x]=4;
   for(int j:g.a[i]){
    if(j==x || (possible[j]&bit))continue;
    if(g.h[i]!=0 || g.h[j]!=0 || (possible[j]&~((1u<<17)|(sole?0u:(1u<<(x+1)))))!=0)return false;
    terminal[i]=true;
   }
  }
  bool used[CAP]={};used[x]=true;
  int cap=30000;
  auto longOne=[&](auto&& go,int u,int depth)->bool{
   if(--cap<0)return false;
   if(terminal[u]){lower[x]=max(lower[x],depth);if(depth>5)return true;}
   for(int v:g.a[u])if(v>=25&&(possible[v]&bit)&&!used[v]){
    used[v]=true;
    if(go(go,v,depth+1))return true;
    used[v]=false;
    if(cap<0)break;
   }
   return false;
  };
  return !longOne(longOne,x,0);
 }
 bool permitsForks() {
  using Set=bitset<CAP>;
  Set dom[CAP];
  for(int l=4;l>=0;--l)for(int i=0;i<(int)g.a.size();i++)if(g.h[i]==l){
    if(l<4&&i>=25){
     bool first=true;
     for(int w:g.a[i])if(g.h[w]==l+1){
      if(first)dom[i]=dom[w];else dom[i]&=dom[w];
      first=false;
     }
    }
    dom[i].set(i);
  }
  for(int x:{9,19,15,21}){
   unsigned bit=1u<<x;
   for(int v:g.a[x])if(v>=25&&g.h[v]==2){
    Set common;common.set();int groups=0;
    for(int p:g.a[v])if(p>=25&&g.h[p]==1){
     bool present=false;
     for(int a:g.a[p])if(a>=25&&g.h[a]==0){
      for(int b:g.a[a])if(b>=25&&g.h[b]==0&&!(possible[b]&bit)){
       present=true;common&=dom[b];
      }
     }
     if(present)groups++;
    }
    if(groups>=2&&common.none())return false;
   }
  }
  return true;
 }
 unsigned liveSources() {
  for(int i=0;i<25;i++)possible[i]=1u<<i;
  for(int level=5;level>=0;--level)for(int i=25;i<(int)g.a.size();i++)if(g.h[i]==level){
   unsigned bits=0;
   for(int j:g.a[i])if(g.h[j]==level+1)bits|=possible[j];
   if(!bits)abort();
   possible[i]=bits;
  }
  unsigned live=0;
  for(int x:{9,19,15,21})if(validSource(x))live|=1u<<x;
  if(getenv("VISE_NO_O"))for(int x:{9,19,15,21})if(!validSource(x,false))return 0;
  if(getenv("VISE_NO_O")&&max(lower[9],lower[19])+max(lower[15],lower[21])>8)return 0;
  if(getenv("VISE_NO_O")&&!permitsForks())return 0;
  return live;
 }
 bool lowerAfter(int x,int y,int l){
  int n=g.a.size(),u=x,A=g.h[x],B=g.h[y];
  if(l==1&&A==B&&A>0)return false;
  for(int j=1;j<l;j++){
   int h=max(A-j,B-l+j);
   int w=g.add(h);
   g.edge(u,w);
   u=w;
  }
  g.edge(u,y);
  bool ok=rankLower();
  g.unedge(u,y);
  while((int)g.a.size()>n){int w=(int)g.a.size()-1,v0=g.a[w][0];g.unedge(v0,w);g.pop();}
  return ok;
 }
 bool solve(int depth,bool dirty){
  if(expire())return false;++s.nodes;s.depth=max(s.depth,depth);s.order=max(s.order,(int)g.a.size());
  if(s.nodes>maxNodes||depth>maxDepth||g.a.size()>CAP-14){s.fail="guard";return false;}
  unsigned live=liveSources();if(!live){s.rank++;return true;}
  if(dirty&&rankLower()){s.rank++;return true;}if(timed)return false;
  vector<int> candidates;for(int i=5;i<(int)g.a.size();i++)if(i!=18&&g.a[i].size()<3)candidates.push_back(i);
  if(candidates.empty()){s.fail="full";return false;}if(variant==1||variant==3||variant==6)stable_sort(candidates.begin(),candidates.end(),[&](int i,int j){return pair<int,int>(g.h[i],g.a[i].size())<pair<int,int>(g.h[j],g.a[j].size());});
  if(variant==5)stable_sort(candidates.begin(),candidates.end(),[&](int i,int j){return pair<int,int>(-g.h[i],g.a[i].size())<pair<int,int>(-g.h[j],g.a[j].size());});if(variant==7)reverse(candidates.begin(),candidates.end());vector<pair<int,int>> best;int x=-1;double bestScore=1e100;vector<int> memo(g.a.size(),-1);

  double penalty[]={1.26, 1.55, 1.17, 1.0, 1.90, 1.43, 1.3, 1.28, 1.4, 1.18};
  double age[]={1.085,1.04,1.17,1.0,.96,1.0,1.26,1.03,1.095,1.0};
  for(int u:candidates){
   limitDFS=s.visits+(variant==3?120000:variant==8?20000:variant==9?54000:8000);
   auto o=site(u,memo);
   if(timed)return false;
   if(o.empty())return true;
   double score=0;
   for(auto [y,l]:o){
    if(variant>=8 && o.size()<=16 && lowerAfter(u,y,l))continue;
    score+=pow(penalty[variant],l+(y==0||g.a[y].size()>=3));
   }
   if(timed)return false;
   score*=pow(age[variant],(int)g.a.size()-1-u);
   if((variant==7||variant==1||variant==4)&&(possible[u]&live))score*=0.10;
   if(x<0||score<bestScore){x=u;bestScore=score;}
   if(score<=1.1)break;
  }
  limitDFS=UINT64_MAX;
  best=site(x,memo);
  if(timed)return false;
  for(auto [y,l]:best){int n=g.a.size(),u=x,A=g.h[x],B=g.h[y];bool rankDirty=(A==0&&B==0&&l==1);
   for(int j=1;j<l;j++){int h=max(A-j,B-l+j);if(h==0)rankDirty=true;int w=g.add(h);g.edge(u,w);u=w;}
   g.edge(u,y);if(g.h[g.a[x].back()]>A||g.h[u]>B)rankDirty=true;
   // Direct edge: either endpoint may gain a higher neighbor.
   if(l==1&&A!=B)rankDirty=true;
   s.children++;bool ok=solve(depth+1,rankDirty);if(!ok)return false;
   g.unedge(u,y);while((int)g.a.size()>n){int w=g.a.size()-1,v=g.a[w][0];g.unedge(v,w);g.pop();}
  }
  return true;
 }
};

G shape() {
 G g;
 for(int i=0;i<5;i++){g.leaf.push_back(i);g.add(0);}
 for(int i=0;i<3;i++)g.add(1);
 for(int i=0;i<3;i++)for(int j=2;j<=4;j++)g.add(j);
 g.add(5);g.add(6);
 for(auto [x,y]:vector<pair<int,int>>{{0,1},{1,2},{2,3},{3,4},{0,5},{3,5},{1,6},{2,6},{4,7},{0,7},{2,4},{17,18}})g.edge(x,y);
 for(int i=0;i<3;i++){
  int a=8+3*i;
  g.edge(5+i,a);g.edge(a,a+1);g.edge(a+1,a+2);g.edge(a+2,17);
 }
 return g;
}
void split(vector<G>& cases,G g, int step){
 if(step==3){cases.push_back(g);return;}
 int x=step==0?8:(step==1?14:11);
 if(g.a[x].size()>=3){split(cases,g,step+1);return;}
 Solver s(g,5);s.budget=UINT64_MAX;s.limitDFS=UINT64_MAX;
 vector<int> memo(g.a.size(),-1);
 auto O=s.site(x,memo);
 if(s.timed)abort();
 for(auto [y,l]:O){
  G a=g;int u=x;
  for(int j=1;j<l;j++){int v=a.add(max(g.h[x]-j,g.h[y]-l+j));a.edge(u,v);u=v;}
  a.edge(u,y); split(cases,a,step+1);
 }
}
// Simultaneous extensions after the two earlier finite lists.
struct Arm {int target, price, tail; vector<int> route;};
void fan(vector<G>& out, G g, vector<Arm> F, vector<int> types){
 static const int sites[4]={9,19,15,21};
 int k=F.size();
 if(k==4){out.push_back(g);return;}
 int x=sites[k];
 if(g.a[x].size()!=2||g.h[x]!=3)abort();
 Solver check(g,5);check.budget=UINT64_MAX;check.limitDFS=UINT64_MAX;
 vector<int> memo(g.a.size(),-1);auto opts=check.site(x,memo);
 if(check.timed)abort();
 for(int i=0;i<4;i++){
  // Order each pair of hinges, then order the two pairs lexicographically.
  if(k%2 && types.back()>i)continue;
  if(k==2 && types[0]>i)continue;
  if(k==3 && types[0]==types[2]&&types[1]>i)continue;
  int y=i==0?x+1:(i==1?17:18), l=i==0||i==2?8:9, tail=i==0?4:(i==3?6:5);
  vector<int> targets{y}; // Sole hit when the tail is fresh.
  for(auto &f:F)if(f.target==y){
   for(int j=1;j<=min(f.tail,tail);++j){
    int v=f.route[f.price-j];
    if(find(targets.begin(),targets.end(),v)==targets.end())targets.push_back(v);
   }
  }
  for(int v:targets){
   int d=g.h[y]-g.h[v],remain=l-d;
   if(find(opts.begin(),opts.end(),pair<int,int>(v,remain))==opts.end())continue;
   G a=g;int last=x;
   Arm b{y,l,tail,{x}};
   for(int j=1;j<remain;j++){
    int w=a.add(max(3-j,g.h[y]-l+j));
    a.edge(last,w);last=w;b.route.push_back(w);
   }
   a.edge(last,v);b.route.push_back(v);
   if(d){
    bool found=false;
    for(const Arm &p:F)if(p.target==y&&d<=p.tail&&p.route[p.price-d]==v){
     b.route.insert(b.route.end(),p.route.begin()+p.price-d+1,p.route.end());
     found=true;break;
    }
    if(!found)abort();
   }
   if((int)b.route.size()!=l+1)abort();
   for(int j=0;j<=l;j++)if(a.h[b.route[j]]!=max(3-j,g.h[y]-l+j))abort();
   auto more=F;more.push_back(b);
   auto ts=types;ts.push_back(i);
   fan(out,a,more,ts);
  }
 }
}
int main(int argc,char**argv){
 if(argc<5)return 3;
 int p=atoi(argv[1]), nt=atoi(argv[2]);
 uint64_t budget=strtoull(argv[3],nullptr,10);
 string schedule=argv[4];
 if(p<1||p>6||nt<1||nt>12||!budget||schedule.empty()||schedule.find_first_not_of("0123456789")!=string::npos)return 3;
 for(int l=0;l<64;l++)for(int D:DYS)if(D-l>=1&&D-l<=13)dm[l]|=1u<<(D-l);
 Gen ge;ge.limit=p;ge.run();
 if(p==5&&getenv("VISE_BANK5")){
  for(int i:{50,272,399,402}){auto key=seedKey(ge.seeds[5].at(i));allowedFive.push_back(key);cout<<"ALLOW "<<i<<" "<<key<<endl;}
 }
 if(p!=5||allowedFive.empty())return 3;
 vector<G> tmp,f; split(tmp,shape(),0);if(tmp.size()!=27)abort(); fan(f,tmp[0],{},{});int n=f.size();
 cout<<"row "<<p<<" classes "<<n<<" seeds "<<ge.count[p]<<" schedule "<<schedule<<" bound "<<budget<<endl;
 vector<int> todo;
 for(int j=5;j<argc;j++){int i=atoi(argv[j]);if(i<0||i>=n)return 3;todo.push_back(i);}
 if(todo.empty())for(int i=0;i<n;i++)todo.push_back(i);
 atomic<int> next(0), success(0);
 mutex print;
 auto worker=[&](){
  for(;;){
   int k=next++;
   if(k>=(int)todo.size())break;
   int i=todo[k];
   bool ok=false;
   for(char c:schedule){
    Solver sol(f[i],p);
    sol.variant=c-'0';sol.useExact=true;sol.maxNodes=1000000;sol.budget=budget;
    ok=sol.solve(0,true);
    if(ok){
     auto& a=sol.s;
     if(sol.timed||a.children+1!=a.nodes)abort();
     success++;
     lock_guard<mutex> guard(print);
     cout<<"PASS "<<i<<" "<<c<<" "<<a.nodes<<" "<<a.visits<<" "<<a.rank<<" "<<a.depth<<" "<<a.order<<endl;
     break;
    }
   }
   if(!ok){lock_guard<mutex> guard(print);cout<<"OPEN "<<i<<endl;}
  }
 };
 vector<thread> pool;for(int j=0;j<nt;j++)pool.emplace_back(worker);
 for(auto& t:pool)t.join();
 cout<<"done "<<success.load()<<" attempted "<<todo.size()<<endl;
 return success.load()==(int)todo.size()?0:2;
}
