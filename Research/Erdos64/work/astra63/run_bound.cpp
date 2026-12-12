// Progress by number of regular steps. Only compare equivalent orderings.
#define main width_forward_main
#include "width_dp.cpp"
#undef main
struct Node{
    map<unsigned,int> next;
    bool leaf=false;
};
struct Filter{
    vector<Node> nodes{Node()};
    bool contained(const Row &a,int x=0) const{
        const auto &t=nodes[x];if(t.leaf)return true;
        for(auto &[i,y]:t.next)if((a[i/16]>>(i%16))&1){
            if(contained(a,y))return true;
        }
        return false;
    }
    void insert(const Row &a){
        int x=0;
        for(size_t i=1;i<typ.size();i++)for(Bits v=a[i];v;v&=v-1){
            int key=i*16+countr_zero(v);
            auto [it,b]=nodes[x].next.emplace(key,nodes.size());
            x=it->second;
            if(b)nodes.emplace_back();
        }
        nodes[x].leaf=true;
    }
};
int main(int argc,char **argv){
    if(argc!=2)return 2;
    p=atoi(argv[1]);limit=16;defects=0;rankcap=p/2;
    if(p!=3&&p!=4)return 2;
    mask=65535;forbid=16+256+65536;
    setup();
    State first{0,M(p,3),Row(typ.size(),0)};first.a[0]=1;
    vector<State> level{first};
    for(int h=1;h<=130;h++){
        map<M,unordered_map<Row,int,Hash>> classes;
        int count=0;
        for(auto &s:level){
            State b;
            for(int u=0;u<=p;u++)for(unsigned S=0;S<1u<<(p+1);S++){
                if(S>>u&1||!transition(s,u,S,b))continue;
                Row r=canon(b);
                M d(r.begin()+typ.size(),r.end()-1);r.resize(typ.size());
                if(classes[d].emplace(move(r),0).second)count++;
            }
        }
        level.clear();
        cout<<h<<" total="<<count<<flush;
        for(auto &[d,C]:classes){
            vector<pair<int,const Row*>> v;
            for(auto &[a,_]:C){
                int w=0;for(auto z:a)w+=popcount(z);v.emplace_back(w,&a);
            }
            sort(v.begin(),v.end());Filter f;
            for(auto [w,a]:v){
                if(f.contained(*a))continue;
                f.insert(*a);level.push_back(State{0,d,*a});
            }
        }
        cout<<" kept="<<level.size()<<endl;
        if(level.empty()){cout<<"CLOSED max="<<h-1<<endl;return 0;}
        if(level.size()>200000){cout<<"UNRESOLVED census"<<endl;return 3;}
    }
    cout<<"UNRESOLVED depth"<<endl;return 3;
}
