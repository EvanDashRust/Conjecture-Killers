// Finite pathwidth transfer. See width_dp.md. Compile with -std=c++20 -O3.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
#include <cassert>
using namespace std;
using Bits=uint32_t;
using Row=vector<Bits>;
using M=vector<int>; // free -1, internal -2, or mate index
struct Op {int a,b; vector<int> to;};
struct Perm { M old; vector<int> to; };
int p,limit,defects,rankcap;
Bits mask,forbid;
vector<M> typ;
vector<int> rank_of;
map<M,int> num;
vector<vector<Op>> ops;
vector<Perm> perms;
vector<vector<int>> single;
constexpr int NONE=-1, CYCLE=-2;

void create(M &a,int i) {
    if(i==p){
        int rank=0;
        for(int v:a)rank+=(v>=0);
        if(rank>2*rankcap || (!rank && count(a.begin(),a.end(),-2)))return;
        rank_of.push_back(rank/2);num.emplace(a,int(typ.size()));typ.push_back(a);return;
    }
    if(a[i]!=-1){create(a,i+1);return;}
    create(a,i+1);
    a[i]=-2;create(a,i+1);a[i]=-1;
    for(int j=i+1;j<p;j++)if(a[j]==-1){
        a[i]=j;a[j]=i;create(a,i+1);a[j]=a[i]=-1;
    }
}
int update(M m,int u,int a,int b){
    m.push_back(-1);
    if(a>=0){
        int v=(b<0?u:b);
        if((b<0?m[u]<0:m[u]!=-1)||m[a]==-2||m[v]==-2)return NONE;
        if(m[a]==v){
            // No other path may contribute to the length of this cycle.
            return count_if(m.begin(),m.end(),[](int x){return x>=0;})==2?CYCLE:NONE;
        }
        int i=m[a],j=m[v];
        if(i<0)i=a;else m[a]=-2;
        if(j<0)j=v;else m[v]=-2;
        m[i]=j;m[j]=i;
    }else if(m[u]>=0)return NONE;
    if(m[u]>=0)return NONE;
    m[u]=m[p];m.pop_back();
    for(int &x:m)if(x==p)x=u;
    auto it=num.find(m);
    return it==num.end()?NONE:it->second;
}
void setup(){
    M m(p,-1);create(m,0);assert(num.at(m)==0);
    single.assign(p,vector<int>(p,-1));
    for(int i=0;i<p;i++)for(int j=0;j<i;j++){
        m[i]=j;m[j]=i;single[i][j]=single[j][i]=num.at(m);m[i]=m[j]=-1;
    }
    ops.resize(p+1);
    for(int u=0;u<=p;u++)for(int a=-1;a<=p;a++)if(a!=u)
        for(int b=-1;b<=p;b++)if(b!=u&&(b==-1||(a>=0&&b>a))){
            Op op{a,b,{}};
            for(auto &m:typ)op.to.push_back(update(m,u,a,b));
            ops[u].push_back(move(op));
        }
    iota(m.begin(),m.end(),0);
    do{
        Perm t{m,{}};
        M inv(p),out(p);
        for(int i=0;i<p;i++)inv[m[i]]=i;
        for(auto &a:typ){
            for(int i=0;i<p;i++){
                int v=a[m[i]];out[i]=v<0?v:inv[v];
            }
            t.to.push_back(num.at(out));
        }
        // Pull back both the degrees and the path table by the same map.
        auto action=t.to;
        for(size_t i=0;i<action.size();++i)t.to[action[i]]=int(i);
        perms.push_back(move(t));
    }while(next_permutation(m.begin(),m.end()));
}
struct State{int used;M d;Row a;};
struct Hash{
    size_t operator()(const Row &a)const{
        size_t h=0;for(Bits b:a)h=(h^b)*1099511628211ULL;return h;
    }
};
Row canon(State &s){
    // Any relabelling is valid. Use invariant ordering then compare ties.
    using Key=pair<int,Row>;
    vector<Key> keys(p);
    for(int i=0;i<p;i++){
        keys[i].first=s.d[i];auto &r=keys[i].second;
        for(int j=0;j<p;j++)if(j!=i)r.push_back(s.a[single[i][j]]);
        sort(r.begin(),r.end());
    }
    Row best;
    for(auto &perm:perms){
        auto &m=perm.old;bool ok=true;
        for(int i=1;i<p;i++)if(keys[m[i]]<keys[m[i-1]]){ok=false;break;}
        if(!ok)continue;
        Row out;
        for(int x:perm.to)out.push_back(s.a[x]);
        for(int x:m)out.push_back(s.d[x]);
        out.push_back(s.used);
        if(best.empty()||out<best)best=move(out);
    }
    assert(!best.empty());
    return best;
}
struct Step{int u;unsigned S;};
struct Record{State s;int parent;Step step;};
bool transition(State const& s,int u,unsigned S,State &out){
    int deg=(u==p?0:s.d[u])+popcount(S);
    if(deg<2||s.used+(deg==2)>defects)return false;
    out.used=s.used+(deg==2);
    out.d=s.d;out.d.push_back(0);
    for(int i=0;i<=p;i++)if(S>>i&1)out.d[i]=min(3,out.d[i]+1);
    out.d[u]=out.d[p];out.d.pop_back();
    out.a.assign(typ.size(),0);
    for(auto &op:ops[u]){
        if((op.a>=0&&!(S>>op.a&1))||(op.b>=0&&!(S>>op.b&1)))continue;
        int delta=(op.a>=0)+(op.b>=0);
        for(int i=0;i<(int)typ.size();i++)if(s.a[i]){
            int j=op.to[i];
            if(j==CYCLE){
                if((forbid>>delta)&s.a[i])return false;
            }else if(j>=0)out.a[j]|=(s.a[i]<<delta)&mask;
        }
    }
    assert(out.a[0]==1);return true;
}
bool accepts(State const&s){
    return find(s.d.begin(),s.d.end(),1)==s.d.end() &&
           s.used+count(s.d.begin(),s.d.end(),2)<=defects;
}
int main(int argc,char**argv){
    if(argc<4)return 2;
    p=atoi(argv[1]);limit=atoi(argv[2]);defects=atoi(argv[3]);
    rankcap=argc>4?atoi(argv[4]):p/2;
    int budget=argc>5?atoi(argv[5]):100000;
    if(p<2||p>6||rankcap<1||defects<0||defects>2||
       (limit!=4&&limit!=8&&limit!=16))return 2;
    mask=(1u<<limit)-1;for(int i=4;i<=limit;i*=2)forbid|=1u<<i;
    setup();
    cout<<"p="<<p<<" D="<<limit<<" defects="<<defects<<" rank="<<rankcap
        <<" rows="<<typ.size()<<endl;
    vector<Record> q;unordered_map<Row,int,Hash> seen;
    State start{0,M(p,0),Row(typ.size(),0)};start.a[0]=1;
    seen.emplace(canon(start),0);q.push_back({start,-1,{}});
    vector<vector<int>> dest;
    long long edges=0;
    for(int k=0;k<(int)q.size();k++){
        if(k>=budget){cout<<"UNRESOLVED resource bound "<<k<<" of "<<q.size()<<endl;return 3;}
        dest.emplace_back();State cur=q[k].s, next;
        for(int u=0;u<=p;u++)for(unsigned S=0;S<1u<<(p+1);S++){
            if(S>>u&1||!transition(cur,u,S,next))continue;
            edges++;
            if(accepts(next)){
                cout<<"OPEN terminal from "<<k<<" (needs physical check)"<<endl;
                vector<Step> seq={{u,S}};
                for(int t=k;t>0;t=q[t].parent)seq.push_back(q[t].step);
                reverse(seq.begin(),seq.end());
                for(auto st:seq)cout<<st.u<<","<<st.S<<" ";
                cout<<endl;return 1;
            }
            auto [it,added]=seen.emplace(canon(next),int(q.size()));dest.back().push_back(it->second);
            if(added)
                q.push_back({next,k,{u,S}});
        }
    }
    vector<int> order,indeg(q.size()),d(q.size());
    for(auto &v:dest)for(int i:v)indeg[i]++;
    for(int i=0;i<(int)q.size();i++)if(!indeg[i])order.push_back(i);
    for(size_t k=0;k<order.size();k++)for(int i:dest[order[k]]){
        d[i]=max(d[i],d[order[k]]+1);
        if(!--indeg[i])order.push_back(i);
    }
    if(order.size()==q.size()){
        cout<<"DAG longest="<<*max_element(d.begin(),d.end())<<endl;
        map<pair<int,int>,int> high;
        for(size_t i=1;i<q.size();i++){
            const auto &a=q[i].s.d;
            int support=p-count(a.begin(),a.end(),0);
            auto &x=high[{q[i].s.used,support}];
            x=max(x,d[i]);
        }
        for(auto [key,x]:high)cout<<"used="<<key.first<<" support="<<key.second<<" max="<<x<<endl;
    }else cout<<"Cyclic state graph"<<endl;
    cout<<"CLOSED states="<<seen.size()<<" transitions="<<edges<<endl;return 0;
}
