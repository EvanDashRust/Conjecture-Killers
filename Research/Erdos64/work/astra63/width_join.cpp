// Two-sided proof at pathwidth four. Include only frontiers with exact tables.
#define main unused_main
#include "width_dp.cpp"
#undef main

vector<pair<int,int>> adj;
vector<vector<int>> addmap;
void add_setup(){
    for(int i=0;i<p;i++)for(int j=0;j<i;j++){
        adj.push_back({i,j});vector<int> t;
        for(auto a:typ){
            if(a[i]==-2||a[j]==-2){t.push_back(NONE);continue;}
            if(a[i]==j){t.push_back(count_if(a.begin(),a.end(),[](int z){return z>=0;})==2?CYCLE:NONE);continue;}
            int u=a[i],v=a[j];
            if(u<0)u=i;else a[i]=-2;
            if(v<0)v=j;else a[j]=-2;
            a[u]=v;a[v]=u;t.push_back(num.at(a));
        }
        addmap.push_back(move(t));
    }
}
bool insert_edge(State &s,int k){
    auto [a,b]=adj[k];
    s.d[a]=min(s.d[a]+1,3);s.d[b]=min(s.d[b]+1,3);
    Row r=s.a;
    for(int i=0;i<(int)typ.size();i++)if(s.a[i]){
        int j=addmap[k][i];
        if(j==CYCLE){
            if((forbid>>1)&s.a[i])return false;
        }else if(j>=0)r[j]|=(s.a[i]<<1)&mask;
    }
    s.a.swap(r);
    return true;
}

using Word=uint64_t;
vector<vector<Word>> bad;
int predicates;
long long rights=0,queries=0;
int feature(int i,int d){return 4*p+16*i+d;}
void register_right(Row const&r){
    if(rights%64==0)for(auto &b:bad)b.push_back(0);
    Word flag=Word(1)<<(rights++%64);
    for(int x=0;x<p;x++)for(int d=0;d<=3;d++){
        int z=d+r[typ.size()+x];
        if(z&&z<3)bad[4*x+d].back()|=flag;
    }
    for(int i=1;i<(int)typ.size();i++){
        auto &a=typ[i];
        Bits blocked=0;
        for(int j=1;j<(int)typ.size();j++)if(r[j]&&rank_of[i]==rank_of[j]){
            auto &b=typ[j];
            bool ok=true;
            for(int x=0;x<p;x++){
                if((a[x]>=0)!=(b[x]>=0)||(a[x]==-2&&b[x]==-2)){ok=false;break;}
            }
            if(!ok)continue;
            if(rank_of[i]==2 && i==j)continue;
            // Same two ends, or two different perfect matchings on four ends.
            for(Bits v=r[j];v;v&=v-1)blocked|=forbid>>countr_zero(v);
        }
        for(auto v=blocked&mask;v;v&=v-1)
            bad[feature(i,countr_zero(v))].back()|=flag;
    }
}
void build_right(vector<State> const&q){
    predicates=feature(typ.size(),0);bad.resize(predicates);
    unordered_map<Row,int,Hash> done;
    for(auto &base:q){
        if(base.used)continue;
        for(int e=0;e<(1<<adj.size());e++){
            State s=base;bool ok=true;
            for(int k=0;k<(int)adj.size();k++)if(e>>k&1&&!insert_edge(s,k)){ok=false;break;}
            if(!ok||!done.emplace(canon(s),1).second)continue;
            set<Row> labelled;
            for(auto &perm:perms){
                Row r;
                for(int i:perm.to)r.push_back(s.a[i]);
                for(int i:perm.old)r.push_back(s.d[i]);
                if(labelled.insert(r).second)register_right(r);
            }
        }
    }
    cout<<"right canonical="<<done.size()<<" labelled="<<rights<<endl;
}
vector<int> score;
bool possible(State const&s){
    queries++;
    vector<int> f;
    for(int i=0;i<p;i++)f.push_back(4*i+s.d[i]);
    for(int i=1;i<(int)typ.size();i++)for(auto v=s.a[i];v;v&=v-1)
        f.push_back(feature(i,countr_zero(v)));
    sort(f.begin(),f.end(),[](int i,int j){return score[i]>score[j];});
    for(size_t k=0;k<bad[0].size();k++){
        Word alive=~Word(0);
        if(k+1==bad[0].size()&&rights%64)alive=(Word(1)<<(rights%64))-1;
        for(int i:f)if(!(alive&=~bad[i][k]))break;
        if(alive)return true;
    }
    return false;
}
#ifndef WIDTH_NO_JOIN_MAIN
int main(int argc,char **argv){
    p=4;limit=16;rankcap=2;defects=2;
    mask=(1u<<limit)-1;for(int i=4;i<=limit;i*=2)forbid|=1u<<i;
    setup();add_setup();
    State start{0,M(p,0),Row(typ.size(),0)};start.a[0]=1;
    vector<State> q{start},last;
    unordered_map<Row,int,Hash> seen;
    seen.emplace(canon(start),0);
    for(int k=0;k<(int)q.size();k++){
        State cur=q[k],next;
        for(int u=0;u<=p;u++)for(unsigned S=0;S<1u<<(p+1);S++){
            if(S>>u&1||!transition(cur,u,S,next))continue;
            if(accepts(next)){cout<<"OPEN prefix"<<endl;return 1;}
            if(!seen.emplace(canon(next),k).second)continue;
            if(next.used<2)q.push_back(next);
            else last.push_back(next);
        }
    }
    cout<<"prefix="<<q.size()<<" cuts="<<last.size()<<endl;
    build_right(q);
    score.assign(predicates,0);
    for(int i=0;i<predicates;i++)for(auto w:bad[i])score[i]+=popcount(w);
    if(argc>1){cout<<"UNRESOLVED census only"<<endl;return 3;}
    for(auto &s:last)if(possible(s)){
        cout<<"OPEN cut "<<queries<<endl;return 1;
    }
    cout<<"CLOSED cuts="<<queries<<endl;return 0;
}
#endif
