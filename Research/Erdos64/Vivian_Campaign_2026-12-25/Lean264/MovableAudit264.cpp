// Independent labeled square-free graph enumeration, no external library.
#include <bits/stdc++.h>
using namespace std;
constexpr int MAXN=10;
int n; unsigned adj[MAXN]; unsigned FULL;
uint64_t graphs, bic, cases, excluded, fixedPair, strong;
uint64_t oneOrTwo, zeros;
bool connected(unsigned live) {
    if(!live)return true;
    unsigned reached=live&-live,old=0;
    while(reached!=old){old=reached;unsigned t=reached;while(t){int v=__builtin_ctz(t);t&=t-1;reached|=adj[v]&live;}}
    return reached==live;
}
bool twoConnected(){
    for(int v=0;v<n;v++)if(!connected(FULL^(1u<<v)))return false;
    return true;
}
unsigned menus[MAXN];
void dfs(int v,unsigned used,int length) {
    menus[v]|=1u<<length;
    unsigned next=adj[v]&~used;
    while(next){int w=__builtin_ctz(next);next&=next-1;dfs(w,used|(1u<<w),length+1);}
}
int gd(unsigned x){
    if(!x)return 0;
    int base=__builtin_ctz(x),g=0; x&=x-1;
    while(x){int i=__builtin_ctz(x); x&=x-1; g=std::gcd(g,i-base);}
    return g;
}
bool closeStep(unsigned x){return (x&(x>>1))||(x&(x>>2));}
void fail(const string &name,int s,int t){
    cout<<"FAIL "<<name<<" n="<<n<<" s="<<s<<" t="<<t<<" adjacency";
    for(int i=0;i<n;i++)cout<<" "<<adj[i];
    cout<<endl;exit(2);
}
void check(){
    for(int v=0;v<n;v++)if(__builtin_popcount(adj[v])<2)return;
    if(!twoConnected())return;
    bic++;
    vector<int>P;
    for(int v=0;v<n;v++)if(__builtin_popcount(adj[v])==2)P.push_back(v);
    if(P.size()>=2){
        for(int v:P){
            fill(menus,menus+n,0);dfs(v,1u<<v,0);
            vector<int> works;
            bool strong_ok=false;
            for(int w:P)if(w!=v){int g=gd(menus[w]);if(g&&4%g==0)works.push_back(w);if(g&&2%g==0)strong_ok=true;}
            cases++;
            if(works.empty())fail("movable gcd four",v,-1);
            strong++;
            if(!strong_ok)fail("movable gcd two",v,-1);
            if(P.size()>=3)for(int banned:P)if(banned!=v){
                excluded++;
                if(none_of(works.begin(),works.end(),[&](int w){return w!=banned;}))fail("forbidden target",v,banned);
            }
        }
    }
    if(P.size()<=4){
        for(int s=0;s<n;s++){
            fill(menus,menus+n,0);dfs(s,1u<<s,0);
            for(int t=s+1;t<n;t++){
                int extras=P.size()-(__builtin_popcount(adj[s])==2)-(__builtin_popcount(adj[t])==2);
                if(extras<=2){fixedPair++;if(!closeStep(menus[t]))fail("fixed endpoints step",s,t);}
            }
        }
    }
}
void addVertex(int k);
void subsets(int k,int pos,unsigned chosen,unsigned banned,const unsigned *conflict){
    if(pos==k){
        // Reject final vertices whose minimum degree cannot be completed.
        if(__builtin_popcount(chosen)+(n-k-1)<2)return;
        for(int v=0;v<k;v++)if(__builtin_popcount(adj[v])+bool(chosen&(1u<<v))+(n-k-1)<2)return;
        adj[k]=chosen;
        unsigned t=chosen;while(t){int v=__builtin_ctz(t);t&=t-1;adj[v]|=1u<<k;}
        addVertex(k+1);
        t=chosen;while(t){int v=__builtin_ctz(t);t&=t-1;adj[v]^=1u<<k;}
        adj[k]=0;
        return;
    }
    subsets(k,pos+1,chosen,banned,conflict);
    if(!(banned&(1u<<pos)))subsets(k,pos+1,chosen|(1u<<pos),banned|conflict[pos],conflict);
}
void addVertex(int k){
    if(k==n){graphs++;check();return;}
    unsigned conflict[MAXN]{};
    for(int v=0;v<k;v++){
        unsigned t=adj[v];
        while(t){int x=__builtin_ctz(t);t&=t-1;conflict[v]|=adj[x];}
        conflict[v]&=~(1u<<v);
    }
    subsets(k,0,0,0,conflict);
}
int main(int argc,char **argv){
    int M=argc>1?atoi(argv[1]):8;
    for(n=3;n<=M;n++){
        FULL=(1u<<n)-1;graphs=bic=cases=excluded=fixedPair=strong=0;fill(adj,adj+MAXN,0);
        auto start=chrono::steady_clock::now();
        addVertex(0);
        cout<<"n="<<n<<" labeled C4-free min2 graphs="<<graphs<<" 2conn="<<bic<<" s tests="<<cases<<" forbidden tests="<<excluded<<" gcd2 tests="<<strong<<" fixed spare-step tests="<<fixedPair<<" seconds="<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
    }
}
