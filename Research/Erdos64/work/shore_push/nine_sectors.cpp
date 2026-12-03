#include <algorithm>
#include <array>
#include <bitset>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <set>
#include <vector>
using namespace std;
constexpr int MX=320;
using Pair=pair<int,int>;
struct Link{int to,id,len;};
int m;
vector<int> label,group;
vector<vector<int>> incidence;
bool power(int x){return x>=4 && (x&(x-1))==0;}

// Every path between terminal junctions consists of private degree-two interiors.
int sector(int omitx,int omity){
    int n=2*m;
    vector<vector<int>> adj(n),kernel_vertices;
    vector<int> junction(n,-1);
    vector<char> used(n,0);
    for(int i=0;i<m;i++) if(group[i]!=omitx){
        for(int y:incidence[i]) if(group[m+y]!=omity){
            adj[i].push_back(m+y); adj[m+y].push_back(i);
        }
    }
    for(int z:{0,m}){adj[z].push_back(z+1);adj[z+1].push_back(z);}
    int k=0,score=0,edge=0;
    for(int i=0;i<n;i++) if(adj[i].size()!=2 && !adj[i].empty()) junction[i]=k++;
    vector<vector<Link>> small(k);
    for(int i=0;i<n;i++) if(junction[i]>=0) for(int first:adj[i]){
        int prev=i,cur=first,len=1;
        while(junction[cur]<0){
            used[cur]=1;
            int next=adj[cur][0]==prev?adj[cur][1]:adj[cur][0];
            prev=cur;cur=next;len++;
        }
        if(i==cur){if(first<prev && power(len)) score++;continue;}
        if(i>cur)continue;
        small[junction[i]].push_back({junction[cur],edge,len});
        small[junction[cur]].push_back({junction[i],edge,len});edge++;
    }
    for(int i=0;i<n;i++) if(adj[i].size()==2 && !used[i]){
        int prev=i,cur=adj[i][0],len=1;
        used[i]=1;
        while(cur!=i){
            used[cur]=1;
            int next=adj[cur][0]==prev?adj[cur][1]:adj[cur][0];
            prev=cur;cur=next;len++;
        }
        if(power(len))score++;
    }
    for(int start=0;start<k;start++){
        auto walk=[&](auto&& self,int current,unsigned long long seen,int first,int len)->void{
            for(Link e:small[current]){
                if(e.to==start){
                    if(e.id>first && power(len+e.len))score++;
                }else if(e.to>start && !(seen>>e.to&1)){
                    self(self,e.to,seen|(1ull<<e.to),first,len+e.len);
                }
            }
        };
        for(Link e:small[start])if(e.to>start)walk(walk,e.to,(1ull<<start)|(1ull<<e.to),e.id,e.len);
    }
    return score;
}

int corank(){
    vector<bitset<MX>> piv(m);
    int dim=0;
    for(auto &col:incidence){
        bitset<MX> v;
        for(int j:col)v.set(j);
        for(int j=0;j<m;j++)if(v[j]){
            if(piv[j].none()){piv[j]=v;dim++;break;}
            v^=piv[j];
        }
    }
    return m-dim;
}
Pair scores(){
    int s=0;
    for(int a=0;a<3;a++)for(int b=0;b<3;b++){
        int bad=sector(a,b);
        s+=(bad>0)+min(8,bad);
    }
    return {s,corank()};
}
int main(int argc,char**argv){
    if(argc!=6){cerr<<"input output seed iterations rank_weight\n";return 1;}
    ifstream in(argv[1]);
    in>>m;
    if(m<1 || m>MX)return 1;
    label.resize(2*m);group.resize(2*m);
    for(int i=0;i<2*m;i++){
        in>>label[i];int p=label[i];
        group[i]=p==3?3:(p==1||p==2?0:(p==5||p==6?1:2));
    }
    incidence.resize(m);
    map<Pair,vector<Pair>> classes;
    for(int i=0;i<m;i++){
        int k;in>>k;incidence[i].resize(k);
        for(int j=0;j<k;j++){
            in>>incidence[i][j];
            classes[{label[i],label[m+incidence[i][j]]}].push_back({i,j});
        }
    }
    vector<vector<Pair>> options;
    for(auto &entry:classes)if(entry.second.size()>=2)options.push_back(entry.second);
    unsigned int seed=stoul(argv[3]);mt19937 rng(seed);
    int total=stoi(argv[4]),rank_weight=stoi(argv[5]);
    auto [s0,r0]=scores();int cost=s0+rank_weight*r0,best=cost;
    uniform_real_distribution<double> random01(0,1);
    cout<<"initial "<<s0<<" rank deficit "<<r0<<endl;
    for(int i=0;i<total;i++){
        auto& slot=options[rng()%options.size()];
        auto [a,b]=slot[rng()%slot.size()];auto [c,d]=slot[rng()%slot.size()];
        if(a==c)continue;
        swap(incidence[a][b],incidence[c][d]);
        auto [s,r]=scores();int fresh=s+rank_weight*r;
        double temp=0.35+1.4*(1-static_cast<double>(i%5000)/5000);
        if(fresh<=cost || random01(rng)<exp((cost-fresh)/temp))cost=fresh;
        else{swap(incidence[a][b],incidence[c][d]);continue;}
        if(cost<best){
            best=cost;
            ofstream out(argv[2]);out<<i<<" "<<s<<" "<<r<<"\n";
            for(const auto &col:incidence){for(int j:col)out<<j<<" ";out<<"\n";}
            if(cost<=3)cout<<"step "<<i<<" sector penalty "<<s<<" rank deficit "<<r<<endl;
        }
        if(cost==0)break;
    }
    cout<<"best combined "<<best<<endl;
}
