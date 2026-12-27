// Independent controls: cubic cap matching compatibility and physical
// obstruction cuts after removing the distinguished edge st.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using U=uint32_t;
int n; U all; vector<U> C,W; vector<int> memo;
long long generated,strict,C4free,capOK,matched,edgesTest,incompatible,bar3,bar5,allSingleton,path3,treeComplement,cyclicFailure,dual,cycleFree,cycleFreeTests;
int pc(U x){return __builtin_popcount(x);}
int first(U x){return __builtin_ctz(x);}
int inner(const vector<U>&g,U s){int z=0;for(U v=s;v;v&=v-1)z+=pc(g[first(v)]&s);return z/2;}
int cut(const vector<U>&g,U s){int z=0;for(U v=s;v;v&=v-1)z+=pc(g[first(v)]&~s);return z;}
vector<U> comps(const vector<U>&g,U s){
    vector<U> r;
    while(s){U block=0,front=s&-s;
        while(front){block|=front;U next=0;for(U w=front;w;w&=w-1)next|=g[first(w)];front=next&s&~block;}
        s&=~block;r.push_back(block);
    }return r;
}
bool hascycle(const vector<U>&g,U s){for(U z:comps(g,s))if(inner(g,z)>=pc(z))return true;return false;}
bool c4free(const vector<U>&g){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(pc(g[i]&g[j])>=2)return false;return true;}
bool match(U s){
    if(s==0)return true;
    int &r=memo[s];if(r>=0)return r;
    int u=first(s);
    for(U q=C[u]&s;q;q&=q-1)if(match(s&~(1u<<u)&~(1u<<first(q))))return r=1;
    return r=0;
}
bool strictDef(){
    for(U s=1;s<all;s++)if(3*pc(s)-2*inner(W,s)<3)return false;
    return true;
}
bool capacityStrict(){
    for(U s=1;s<all;s++)if(pc(s)>=2){
        int t=0;for(U r=all^s;r;r&=r-1)t+=max(0,pc(W[first(r)]&s)-1);
        if(t>2*pc(s)-3)return false;
    }return true;
}
void test(){
    ++generated;
    W=C;W[0]&=~2u;W[1]&=~1u;
    if(!strictDef())return;
    ++strict;
    if(!c4free(W))return;
    ++C4free;
    bool ok=capacityStrict();
    if(ok)++capOK;
    memo.assign(1u<<n,-1);assert(match(all^3u));++matched;
    U J=all^3u;
    U common=W[0]&W[1];
    if(common){
        assert(pc(common)==1);int x=first(common);
        int z=first(W[x]&~3u);
        J&=~((1u<<x)|(1u<<z));
    }
    bool has35=false;
    for(U s=1;s<all;s++){
        if(s&3u)continue; // only shores avoiding both genuine defects
        int k=cut(W,s);if((k==3||k==5)&&hascycle(W,s)&&hascycle(W,all^s)){has35=true;break;}
    }
    if(ok&&!has35)cycleFree++;
    for(int u=0;u<n;u++)if(J>>u&1)for(int v=u+1;v<n;v++)if((J>>v&1)&&(W[u]>>v&1)){
        ++edgesTest;
        U X=3u|(1u<<u)|(1u<<v),R=all^X;
        bool hit=match(R);
        // Complement matching containing st but avoiding uv: delete just uv for this search.
        U save1=C[u],save2=C[v];C[u]&=~(1u<<v);C[v]&=~(1u<<u);
        // Local dynamic recursion independent of the cached match test.
        vector<int> m(1u<<n,-1);
        auto pm=[&](auto&&self,U s)->bool{
            if(!s)return true;
            if(m[s]>=0)return m[s];
            int a=first(s);for(U t=C[a]&s;t;t&=t-1)
                if(self(self,s&~(1u<<a)&~(1u<<first(t))))return m[s]=1;
            return m[s]=0;
        };
        bool absent=pm(pm,all^3u);C[u]=save1;C[v]=save2;
        if(hit&&absent)++dual;
        if(ok&&!has35){++cycleFreeTests;if(!hit||!absent){++cyclicFailure;abort();}}
        if(hit)continue;
        ++incompatible;
        bool found=false;
        for(U Uset=R;;Uset=(Uset-1)&R){
            U B=X|Uset;auto cs=comps(C,all^B);int odd=0;
            for(U s:cs)odd+=pc(s)%2;
            if(odd>pc(Uset)){
                found=true;
                assert(odd==pc(Uset)+2);
                int eb=inner(C,B),extra=0,n5=0;bool hasK3=false;
                U K5=0;
                for(U s:cs){
                    assert(pc(s)%2==1);
                    int k=cut(C,s);assert(k==3||k==5);
                    if(k==5){++n5;K5=s;extra+=2;}
                    if(k==3&&pc(s)>1){
                        hasK3=true;
                        assert(hascycle(W,s)&&hascycle(W,all^s));
                    }
                }
                assert(2*(eb-2)+extra==2);assert((eb==3&&n5==0)||(eb==2&&n5==1));
                if(hasK3){++bar3;}
                else if(n5==0){++allSingleton;assert(!ok);}
                else if(pc(K5)==3){
                    ++path3;assert(!ok);
                    // Construct the promised bipartition; center joining B, two ends joining singletons.
                    U center=0;for(U q=K5;q;q&=q-1)if(pc(C[first(q)]&K5)==2)center|=1u<<first(q);
                    assert(pc(center)==1);
                    U side=B|center;
                    assert(inner(W,side)==2&&inner(W,all^side)==0);
                }else{
                    assert(pc(K5)>=5&&hascycle(W,K5));++bar5;
                    if(!hascycle(W,all^K5)){
                        ++treeComplement;
                        assert(pc(all^K5)==5);
                        assert(common&&!(J>>u&1&&J>>v&1)); // incompatible edge outside J if this occurs
                    }
                }
                if(ok&&!hasK3&&n5==1&&pc(K5)>=5){
                    assert(hascycle(W,K5)&&hascycle(W,all^K5));
                }
                break;
            }
            if(Uset==0)break;
        }
        assert(found);
    }
}
void enumC(int i){
    while(i<n&&pc(C[i])==3)i++;
    if(i==n){test();return;}
    int k=3-pc(C[i]);U opts=0;
    for(int j=i+1;j<n;j++)if(pc(C[j])<3&&!(C[i]>>j&1))opts|=1u<<j;
    if(pc(opts)<k)return;
    for(U t=opts;;t=(t-1)&opts){
        if(pc(t)==k){C[i]|=t;for(U z=t;z;z&=z-1)C[first(z)]|=1u<<i;
            enumC(i+1);C[i]&=~t;for(U z=t;z;z&=z-1)C[first(z)]&=~(1u<<i);}
        if(t==0)break;
    }
}
void reset(){generated=strict=C4free=capOK=matched=edgesTest=incompatible=bar3=bar5=allSingleton=path3=treeComplement=cyclicFailure=dual=cycleFree=cycleFreeTests=0;}
void report(const char* tag){
    cout<<tag<<" n="<<n<<" generated="<<generated<<" strict="<<strict<<" W_C4free="<<C4free<<" strict_capacity="<<capOK
        <<" integral_match="<<matched<<" J_edges="<<edgesTest<<" dual_extremes="<<dual<<" incompatible="<<incompatible
        <<" witnesses_3="<<bar3<<" witnesses_5="<<bar5<<" singleton_barriers="<<allSingleton<<" path3_barriers="<<path3
        <<" tree_complement="<<treeComplement<<" clean_capacity_no_defectfree_cyclic35="<<cycleFree<<" clean_edge_tests="<<cycleFreeTests<<" failures="<<cyclicFailure<<endl;
}
void genPetersen(int k,int step,int mode){
    n=2*k;all=(1u<<n)-1;C.assign(n,0);
    auto edge=[&](int a,int b){C[a]|=1u<<b;C[b]|=1u<<a;};
    for(int i=0;i<k;i++){edge(i,(i+1)%k);edge(i,i+k);edge(i+k,(i+step)%k+k);}
    int a=0,b=1;if(mode==1)b=k;if(mode==2){a=k;b=k+step;}
    vector<int> map(n,-1);map[a]=0;map[b]=1;int j=2;
    for(int i=0;i<n;i++)if(map[i]<0)map[i]=j++;
    vector<U> D(n);for(int i=0;i<n;i++)for(U r=C[i];r;r&=r-1)D[map[i]]|=1u<<map[first(r)];
    C=D;
}
int main(int argc,char**argv){
    if(argc>1){
        for(int k: {11})for(int step: {3,4})for(int mode=0;mode<3;mode++){
            reset();genPetersen(k,step,mode);test();
            cout<<"Petersen("<<k<<","<<step<<") edge_mode="<<mode<<" ";
            report("targeted");
        }
        return 0;
    }
    for(n=4;n<=10;n+=2){
        reset();all=(1u<<n)-1;C.assign(n,0);C[0]=14;for(int i=1;i<=3;i++)C[i]=1;
        enumC(1);report("labelled_fixed_neighbours");
    }
    mt19937 rng(271);
    for(n=12;n<=16;n+=2){
        reset();all=(1u<<n)-1;
        int valid=0;
        for(int it=0;it<200000&&valid<4000;it++){
            C.assign(n,0);C[0]=2;C[1]=1;
            vector<int> stubs;for(int i=0;i<n;i++)for(int j=0;j<(i<2?2:3);j++)stubs.push_back(i);
            shuffle(stubs.begin(),stubs.end(),rng);bool ok=true;
            for(int i=0;i<(int)stubs.size();i+=2){int a=stubs[i],b=stubs[i+1];
                if(a==b||(C[a]>>b&1)){ok=false;break;}C[a]|=1u<<b;C[b]|=1u<<a;}
            if(ok){++valid;test();}
        }
        report("random_configuration");
    }
}
