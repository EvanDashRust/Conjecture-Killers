#include <bits/stdc++.h>
#include <omp.h>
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
static unordered_set<string> known;
static unordered_set<string> prefixes;
struct Solver{
 G g;int p;string target;Stats s; uint64_t maxNodes=100000;int maxDepth=100;bool useRank=true,useExact=false;int variant=0; double deadline=0; uint64_t ticks=0; bool timed=false; bool expire(){if((++ticks&2047)==0 && omp_get_wtime()>deadline){timed=true;s.fail="time";}return timed;}
 bool seen[CAP];uint16_t allowed[CAP];int remain;
 vector<int> path; bool zseen[CAP];
 Solver(const G&seed,int q):g(seed),p(q),target(seedKey(seed)){}
 bool zeroWalk(int u,int d,int need){if(d==need)return true;for(int v:g.a[u])if(g.h[v]==0&&!zseen[v]){zseen[v]=1;bool z=zeroWalk(v,d+1,need);zseen[v]=0;if(z)return true;}return false;}
 bool longFrom(int u,int need){memset(zseen,0,sizeof(zseen));zseen[u]=1;return zeroWalk(u,1,need);}
 bool anyLong(int need){for(int u=1;u<(int)g.a.size();u++)if(g.h[u]==0&&longFrom(u,need))return true;return false;}
 bool longer(int x,int y,int l,vector<int>&memo){
  int A=g.h[x],B=g.h[y];
  if(A==0&&B==0&&l==1){g.edge(x,y);bool b=anyLong(p+1);g.unedge(x,y);return b;}
  if(A==0&&B>0&&l==B+1){if(memo[x]<0)memo[x]=longFrom(x,p);return memo[x];}
  if(B==0&&A>0&&l==A+1){if(memo[y]<0)memo[y]=longFrom(y,p);return memo[y];}
  return p==1&&A>0&&B>0&&l==A+B+1;
 }
 struct Arc{int v,id,len;vector<pair<int,int>> targets;};
 vector<vector<Arc>> arcs;vector<char> usedEdges;
 struct State {uint64_t mask;unsigned code;bool operator==(const State&b)const{return mask==b.mask&&code==b.code;}};
 struct StateHash {size_t operator()(const State&k)const{uint64_t z=k.mask^(uint64_t(k.code)*0x9e3779b97f4a7c15ULL);z^=z>>30;z*=0xbf58476d1ce4e5b9ULL;z^=z>>27;z*=0x94d049bb133111ebULL;return z^(z>>31);}};
 unordered_set<State,StateHash> memoPath;vector<int> bid;uint64_t bv;bool memoEnable;

 void compress(int x){
  int n=g.a.size();arcs.assign(n,{});map<int,int> ids;bid.assign(n,-1);int B=0;for(int u=0;u<n;u++)if(u==x||g.a[u].size()!=2)bid[u]=B++;memoEnable=B<=64;bv=memoEnable?(1ULL<<bid[x]):0;memoPath.clear();
  for(int u=0;u<n;u++)if(u==x||g.a[u].size()!=2)for(int w:g.a[u]){
    int prev=u,v=w,L=1;vector<pair<int,int>> hits;
    while(v!=x&&g.a[v].size()==2){
      if(allowed[v])hits.emplace_back(v,L);
      int next=g.a[v][0]==prev?g.a[v][1]:g.a[v][0];prev=v;v=next;++L;
      if(L>n+1)abort();
    }
    int tag=min(u*CAP+w,v*CAP+prev);auto it=ids.find(tag);
    if(it==ids.end())it=ids.emplace(tag,ids.size()).first;
    arcs[u].push_back({v,it->second,L,move(hits)});
  }
  usedEdges.assign(ids.size(),false);
 }
 void hitAt(int u,int L){
  uint16_t hit=allowed[u]&dm[L];if(hit){remain-=__builtin_popcount((unsigned)hit);s.cycle+=__builtin_popcount((unsigned)hit);allowed[u]^=hit;}
 }
 void dfs(int u,int L,int incoming=-1){
  ++s.visits;if(expire())return;hitAt(u,L);if(!remain||L>=63)return;
  if(memoEnable&&L>=12&&remain<=32&&memoPath.size()<500000){
    unsigned code=(unsigned(u)*64+L)*1024+(incoming+1);if(incoming>=1023)abort();
    if(!memoPath.insert({bv,code}).second)return;
  }
  for(auto &a:arcs[u]){
    if(usedEdges[a.id])continue;
    for(auto [v,d]:a.targets){if(L+d>63)break;++s.visits;hitAt(v,L+d);if(!remain)return;}
    if(L+a.len<=63&&!seen[a.v]){
      seen[a.v]=1;usedEdges[a.id]=1;if(memoEnable)bv^=1ULL<<bid[a.v];dfs(a.v,L+a.len,a.id);if(memoEnable)bv^=1ULL<<bid[a.v];usedEdges[a.id]=0;seen[a.v]=0;
      if(!remain||timed)return;
    }
  }
 }
 vector<pair<int,int>> site(int x,vector<int>&memo){
  ++s.options; // query count; refusal counters count actual individual options
  memset(allowed,0,sizeof(allowed));remain=0;
  for(int y=0;y<(int)g.a.size();y++)if(y!=x){int A=g.h[x],B=g.h[y];for(int l=max(1,abs(A-B));l<=A+B+1;l++){
   if(l==1&&find(g.a[x].begin(),g.a[x].end(),y)!=g.a[x].end())continue;
   if(longer(x,y,l,memo)){s.longer++;continue;}allowed[y]|=1u<<l;remain++;
  }}
  if(remain){compress(x);memset(seen,0,sizeof(seen));seen[x]=1;dfs(x,0);}if(timed)return {};
  vector<pair<int,int>>opts;for(int y=0;y<(int)g.a.size();y++)for(int l=1;l<=13;l++)if(allowed[y]&(1u<<l))opts.emplace_back(y,l);
  if((int)opts.size()!=remain)abort();return opts;
 }
 // Exact lexicographic rank check for a coherent parent assignment of this actual zero path.
 bool assignHeight(const vector<int>& cur,int h,const string& prefix=""){
  if(expire())return false;if(h>6)return known.count(prefix);
  vector<int> U,idx;for(int v:cur){auto it=find(U.begin(),U.end(),v);if(it==U.end()){idx.push_back(U.size());U.push_back(v);}else idx.push_back(it-U.begin());}
  vector<vector<int>> opts(U.size());for(int j=0;j<(int)U.size();j++)for(int w:g.a[U[j]])if(g.h[w]==h)opts[j].push_back(w);
  for(auto &a:opts)if(a.empty())abort();
  vector<int> pick(U.size(),-1);
  function<bool(int)> rec=[&](int j){if(expire())return false;
   vector<int> used;string pre=prefix;
   for(int i=0;i<p;i++){int v=pick[idx[i]];if(v<0)break;auto it=find(used.begin(),used.end(),v);int k;if(it==used.end()){k=used.size();used.push_back(v);}else k=it-used.begin();pre.push_back('0'+k);}
   if(!prefixes.count(pre))return false;
   if(j==(int)U.size()){vector<int>next;for(int k:idx)next.push_back(pick[k]);return assignHeight(next,h+1,pre);}
   vector<int> order=opts[j];stable_sort(order.begin(),order.end(),[&](int v,int w){auto a=find(used.begin(),used.end(),v),b=find(used.begin(),used.end(),w);return (a-used.begin())<(b-used.begin());});
   for(int v:order){pick[j]=v;if(rec(j+1))return true;pick[j]=-1;}return false;
  };return rec(0);
 }
 bool greedyLess(const vector<int>&path){
 for(int mode=0;mode<3;mode++){vector<int>cur=path;string key;
  for(int h=1;h<=6;h++){vector<int> U,idx;for(int v:cur){auto it=find(U.begin(),U.end(),v);if(it==U.end()){idx.push_back(U.size());U.push_back(v);}else idx.push_back(it-U.begin());}
   vector<vector<int>>opt(U.size());for(int j=0;j<(int)U.size();j++)for(int v:g.a[U[j]])if(g.h[v]==h)opt[j].push_back(v);
   vector<int>used,pick;for(int j=0;j<(int)U.size();j++){int z=-1;for(int v:used)if(find(opt[j].begin(),opt[j].end(),v)!=opt[j].end()){z=v;break;}if(z<0){if(opt[j].empty())abort();if(mode==0)z=opt[j].front();else if(mode==1)z=opt[j].back();else{int best=-1;for(int v:opt[j]){int score=0;for(int k=j+1;k<(int)U.size();k++)score+=find(opt[k].begin(),opt[k].end(),v)!=opt[k].end();if(score>best||(score==best&&v<z)){best=score;z=v;}}}used.push_back(z);}pick.push_back(z);}
   vector<int>next,names;for(int j:idx){int v=pick[j];next.push_back(v);auto it=find(names.begin(),names.end(),v);if(it==names.end()){key.push_back('0'+names.size());names.push_back(v);}else key.push_back('0'+(it-names.begin()));}cur=move(next);
   if(!prefixes.count(key))break;if(h==6&&known.count(key))return true;
  }
 }return false;
 }
 bool rankWalk(int u,int d){if(expire())return false;if(d==p)return greedyLess(path)||(useExact&&assignHeight(path,1));for(int v:g.a[u])if(g.h[v]==0&&!zseen[v]){zseen[v]=1;path.push_back(v);bool b=rankWalk(v,d+1);path.pop_back();zseen[v]=0;if(b)return true;}return false;}
 bool rankLower(){if(!useRank||known.empty())return false;memset(zseen,0,sizeof(zseen));for(int u=1;u<(int)g.a.size();u++)if(g.h[u]==0){zseen[u]=1;path={u};bool b=rankWalk(u,1);zseen[u]=0;if(b)return true;}return false;}
 bool solve(int depth,bool dirty){
  if(expire())return false;++s.nodes;s.depth=max(s.depth,depth);s.order=max(s.order,(int)g.a.size());
  if(s.nodes>maxNodes||depth>maxDepth||g.a.size()>CAP-14){s.fail="guard";return false;}
  if(dirty&&rankLower()){s.rank++;return true;}if(timed)return false;
  vector<int> candidates;for(int i=1;i<(int)g.a.size();i++)if(g.a[i].size()<3)candidates.push_back(i);
  if(candidates.empty()){s.fail="full";return false;}if(variant==1||variant==3||variant==6)stable_sort(candidates.begin(),candidates.end(),[&](int i,int j){return pair<int,int>(g.h[i],g.a[i].size())<pair<int,int>(g.h[j],g.a[j].size());});
  if(variant==5)stable_sort(candidates.begin(),candidates.end(),[&](int i,int j){return pair<int,int>(-g.h[i],g.a[i].size())<pair<int,int>(-g.h[j],g.a[j].size());});if(variant==7)reverse(candidates.begin(),candidates.end());vector<pair<int,int>> best;int x=-1;double bestScore=1e100;vector<int> memo(g.a.size(),-1);
  for(int u:candidates){auto o=site(u,memo);if(timed)return false;if(o.empty())return true;double score=o.size()*(variant==4?pow(1.05,u):variant==8?pow(1.10,u):variant==9?pow(1.025,u):variant==10?pow(1.15,u):variant==11?pow(1.4,g.h[u]):variant==12?pow(1.4,-g.h[u]):1.0);if(x<0||score<bestScore){x=u;bestScore=score;best=move(o);}if((variant==1||variant==3)&&best.size()==1)break;}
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
void emitGraph(const G&g,ostream&out){out<<"levels";for(int h:g.h)out<<" "<<h;out<<"\nedges";for(int u=0;u<(int)g.a.size();u++)for(int v:g.a[u])if(u<v)out<<" "<<u<<","<<v;out<<"\n";}
int main(int argc,char**argv){
 int first=6,last=1;if(argc>1)first=atoi(argv[1]);if(argc>2)last=atoi(argv[2]);int threads=argc>3?atoi(argv[3]):min(8,omp_get_max_threads());omp_set_num_threads(threads);
 for(int l=0;l<64;l++)for(int D:DYS)if(D-l>=1&&D-l<=13)dm[l]|=1u<<(D-l);
 Gen ge;ge.limit=first;ge.run();for(int p=1;p<=first;p++)cout<<"SEEDS "<<p<<" "<<ge.count[p]<<" "<<ge.seeds[p].size()<<"\n";cout<<flush;
 for(int p=first;p>=last;p--){
  auto &F=ge.seeds[p];int n=F.size();known.clear();prefixes.clear();if(argc>4){ifstream f(argv[4]);string k;while(f>>k){if(k.size()!=size_t(p*6)||!ge.keys[p].count(k))abort();known.insert(k);for(size_t i=0;i<=k.size();i++)prefixes.insert(k.substr(0,i));}}vector<int> todo;for(int j=0;j<n;j++)if(!known.count(seedKey(F[j])))todo.push_back(j);cout<<"KNOWN "<<p<<" "<<known.size()<<" TODO "<<todo.size()<<"\n";vector<Stats> results(n);atomic<int> done(0);atomic<bool> failed(false);double start=omp_get_wtime();
  #pragma omp parallel for schedule(dynamic,1)
  for(int ii=0;ii<(int)todo.size();ii++){int i=todo[ii];bool ok=false;Solver sol(F[i],p);vector<int> variants={6,9,4,8,11,12,0,7,10};for(int variant:variants){sol=Solver(F[i],p);sol.variant=variant;sol.useExact=true;sol.useRank=true;sol.maxNodes=1000000;sol.deadline=omp_get_wtime()+(argc>5?atof(argv[5]):2.0);ok=sol.solve(0,false);if(ok){if(true){
#pragma omp critical
{cout<<"SOLVED "<<p<<" "<<i<<" "<<seedKey(F[i])<<" variant "<<variant<<" nodes "<<sol.s.nodes<<" children "<<sol.s.children<<" visits "<<sol.s.visits<<" rank "<<sol.s.rank<<" depth "<<sol.s.depth<<" order "<<sol.s.order<<"\n"<<flush;}}break;}if(sol.s.fail=="full")break;}results[i]=sol.s;if(!ok){failed=true;
    #pragma omp critical
    {cerr<<"FAIL "<<p<<" "<<i<<" "<<sol.s.fail<<" nodes "<<sol.s.nodes<<"\n";ofstream f("/tmp/r6_failure_"+to_string(p)+"_"+to_string(i)+".txt");emitGraph(sol.g,f);emitGraph(F[i],f);}
   }
   int d=++done;if(d%100==0||d==(int)todo.size()){
    #pragma omp critical
    {cout<<"PROGRESS "<<p<<" "<<d<<"/"<<todo.size()<<" seconds "<<(omp_get_wtime()-start)<<"\n"<<flush;}
   }
  }
  Stats q;for(auto&s:results){q.nodes+=s.nodes;q.children+=s.children;q.visits+=s.visits;q.options+=s.options;q.cycle+=s.cycle;q.longer+=s.longer;q.rank+=s.rank;q.depth=max(q.depth,s.depth);q.order=max(q.order,s.order);}
  cout<<"ROW "<<p<<" reps "<<n<<" ordered "<<ge.count[p]<<" closed "<<(!failed)<<" nodes "<<q.nodes<<" children "<<q.children<<" visits "<<q.visits<<" queries "<<q.options<<" cycle "<<q.cycle<<" longer "<<q.longer<<" rank "<<q.rank<<" depth "<<q.depth<<" order "<<q.order<<" seconds "<<(omp_get_wtime()-start)<<"\n"<<flush;
  if(failed)return 2;
 }
}

