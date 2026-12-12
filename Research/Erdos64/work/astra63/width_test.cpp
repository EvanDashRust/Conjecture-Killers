// Physical DFS reference. No frontier operations in the reference enumeration.
#define WIDTH_NO_JOIN_MAIN
#include "width_join.cpp"
#include <random>
using Edge=pair<int,int>;
struct Model{
    int n=p;
    vector<Edge> e;
    M bag;
    Model():bag(p){iota(bag.begin(),bag.end(),0);}
    Model step(int u,unsigned S)const{
        Model t=*this;t.bag.push_back(t.n++);
        for(int i=0;i<=p;i++)if(S>>i&1)t.e.emplace_back(t.bag[u],t.bag[i]);
        t.bag[u]=t.bag.back();t.bag.pop_back();return t;
    }
    bool compute(State &s)const{
        vector<M> g(n);
        for(auto [i,j]:e){g[i].push_back(j);g[j].push_back(i);}
        M pos(n,-1);s={0,M(p),Row(typ.size())};s.a[0]=1;
        for(int i=0;i<p;i++){pos[bag[i]]=i;s.d[i]=min<int>(3,g[bag[i]].size());}
        for(int i=0;i<n;i++)if(pos[i]<0){
            if(g[i].size()<2)return false;
            s.used+=g[i].size()==2;
        }
        if(s.used>defects)return false;
        struct Path{int a,b,len;unsigned sites;};
        vector<Path> paths;
        bool valid=true;
        for(int root=0;root<n;root++){
            auto visit=[&](auto &&self,int x,int depth,unsigned sites)->void{
                if(pos[root]>=0 && pos[x]>pos[root] && depth<limit)
                    paths.push_back({pos[root],pos[x],depth,sites});
                for(int y:g[x]){
                    if(y==root && (forbid>>(depth+1)&1))valid=false;
                    if(depth+1<limit && !(sites>>y&1))self(self,y,depth+1,sites|1u<<y);
                }
            };
            visit(visit,root,0,1u<<root);
        }
        if(!valid)return false;
        auto put=[&](Path a,Path b){
            unsigned sites=a.sites|b.sites;M m(p,-1);
            for(int i=0;i<p;i++)if(sites>>bag[i]&1)m[i]=-2;
            m[a.a]=a.b;m[a.b]=a.a;
            if(b.len){m[b.a]=b.b;m[b.b]=b.a;}
            if(a.len+b.len<limit)s.a[num.at(m)]|=1u<<(a.len+b.len);
        };
        for(auto a:paths){
            put(a,{});
            for(auto b:paths)if(!(a.sites&b.sites))put(a,b);
        }
        return true;
    }
    Model glue(Model const&r)const{
        Model t=*this;M x(r.n,-1);
        for(int i=0;i<p;i++)x[r.bag[i]]=bag[i];
        for(int &v:x)if(v<0)v=t.n++;
        for(auto [i,j]:r.e)t.e.emplace_back(x[i],x[j]);
        return t;
    }
};
int main(){
    p=4;limit=16;rankcap=2;defects=2;mask=65535;forbid=16+256+65536;
    setup();add_setup();
    mt19937 gen(64);
    int tries=0,passed=0,actions=0,inserts=0,joins=0,clean=0,freeOfCycles=0;
    vector<pair<Model,State>> cuts,right;
    for(int run=0;run<550;run++){
        Model t;State s;assert(t.compute(s));
        for(int h=0;h<8;h++){
            vector<pair<Model,State>> next;
            for(int u=0;u<=p;u++)for(unsigned S=0;S<32;S++)if(!(S>>u&1)){
                Model w=t.step(u,S);State a,b;
                bool ok=w.compute(a);tries++;assert(transition(s,u,S,b)==ok);
                if(ok){
                    passed++;assert(a.d==b.d && a.used==b.used && a.a==b.a);
                    next.emplace_back(w,a);
                }
            }
            if(next.empty())break;
            tie(t,s)=next[gen()%next.size()];
            if(s.used==2)cuts.emplace_back(t,s);
            if(!s.used)right.emplace_back(t,s);
            for(auto &perm:perms){
                Model w=t;for(int i=0;i<p;i++)w.bag[i]=t.bag[perm.old[i]];
                State a;assert(w.compute(a));actions++;
                for(int i=0;i<p;i++)assert(a.d[i]==s.d[perm.old[i]]);
                for(int i=0;i<(int)a.a.size();i++)assert(a.a[i]==s.a[perm.to[i]]);
            }
        }
    }
    predicates=feature(typ.size(),0);bad.resize(predicates);score.assign(predicates,0);
    right.emplace_back(Model(),State());assert(right.back().first.compute(right.back().second));
    for(int rep=0;rep<3000;rep++){
        auto [t,s]=right[gen()%right.size()];
        for(int i=0;i<(int)adj.size();i++)if(gen()%2){
            Model w=t;auto [a,b]=adj[i];w.e.emplace_back(t.bag[a],t.bag[b]);
            State v,u=s;bool ok=w.compute(v);inserts++;
            assert(insert_edge(u,i)==ok);
            if(ok){assert(u.d==v.d && u.a==v.a);t=w;s=u;}
        }
        for(auto &v:bad)v.clear();
        rights=0;Row r=s.a;for(int d:s.d)r.push_back(d);register_right(r);
        for(int k=0;k<10;k++){
            auto &[w,a]=cuts[gen()%cuts.size()];
            Model m=w.glue(t);assert(m.n<32);
            State b;bool survives=m.compute(b);
            State forced=a;forced.d.assign(p,3);
            assert(possible(forced)==survives);freeOfCycles+=survives;
            bool ok=survives&&accepts(b);
            assert(possible(a)==ok);joins++;clean+=ok;
        }
    }
    cout<<"physical transitions="<<tries<<" valid="<<passed<<" relabels="<<actions
        <<" insertions="<<inserts<<" joins="<<joins<<" cycle-free="<<freeOfCycles<<" admissible="<<clean<<endl;
}
