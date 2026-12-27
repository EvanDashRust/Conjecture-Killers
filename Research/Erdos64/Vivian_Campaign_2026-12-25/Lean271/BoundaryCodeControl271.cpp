// Independent finite test of the general boundary-label argument.
// Generate physical C4-free incidence relations with all A rows cubic,
// B columns subcubic. Brute XOR every subset and, when <=2 odd rows
// appear, build the smaller physical pair-projection and prune a leaf.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;using U=uint32_t;
int pc(U s){return __builtin_popcount(s);}
int first(U s){return __builtin_ctz(s);}
long long carriers,subsets,low,zero,one,two,leaf,independent,labelsDistinct,collisions;
void check(int a,int b,const vector<U>&rows){
    ++carriers;vector<U> col(b);
    for(int i=0;i<a;i++)for(U q=rows[i];q;q&=q-1)col[first(q)]|=1u<<i;
    vector<U> span(1u<<a);bool hasLow=false;
    for(U s=1;s<(1u<<a);s++){
        span[s]=span[s&(s-1)]^rows[first(s)];++subsets;
        int k=pc(span[s]);if(k>2)continue;
        hasLow=true;++low;if(!k)++zero;else if(k==1)++one;else ++two;
        vector<U> g(a);vector<vector<int>> owner(a,vector<int>(a,-1));
        for(int j=0;j<b;j++){
            U q=col[j]&s;
            if(pc(q)%2)q&=q-1; // one actual incidence discarded
            if(!q)continue;assert(pc(q)==2);
            int x=first(q),y=first(q&(q-1));assert(!(g[x]>>y&1));
            assert(rows[x]>>j&1&&rows[y]>>j&1);
            g[x]|=1u<<y;g[y]|=1u<<x;owner[x][y]=owner[y][x]=j;
        }
        int deficit=0;U keep=s,leaves=0;
        for(U q=s;q;q&=q-1){int i=first(q);int d=pc(g[i]&s);assert(d>=1&&d<=3);deficit+=3-d;if(d==1)leaves|=1u<<i;}
        assert(deficit==k);
        if(leaves){assert(pc(leaves)==1&&k==2);++leaf;keep&=~leaves;}
        assert(keep);
        int finalDef=0;for(U q=keep;q;q&=q-1){int i=first(q);int d=pc(g[i]&keep);assert(d>=2&&d<=3);finalDef+=3-d;}
        assert(finalDef<=2);
    }
    vector<U> piv(b);int rank=0;
    auto reduce=[&](U x){for(int i=b-1;i>=0;i--)if((x>>i&1)&&piv[i])x^=piv[i];return x;};
    for(U r:rows){r=reduce(r);if(r){int h=31-__builtin_clz(r);piv[h]=r;rank++;}}
    if(rank==a)++independent;
    vector<U> labels;
    bool distinct=true;
    for(int i=0;i<b;i++){
        U r=reduce(1u<<i);
        if(!r||find(labels.begin(),labels.end(),r)!=labels.end())distinct=false;
        labels.push_back(r);
    }
    if(distinct)++labelsDistinct; else ++collisions;
    assert(hasLow== (rank<a||!distinct));
    if(!hasLow){assert(b>=a);int d=b-a;assert(b< (1u<<d));assert(a+b<= (1u<<(d+1))-d-2);}
}
int main(){
    mt19937 rng(271271);
    for(int a=3;a<=14;a++){
        carriers=subsets=low=zero=one=two=leaf=independent=labelsDistinct=collisions=0;
        for(int it=0;it<1500;it++){
            int b=a+(rng()%8);vector<U>rows;vector<int>deg(b);
            for(int i=0;i<a;i++){
                U z=0;bool ok=false;
                for(int rep=0;rep<1000;rep++){
                    z=0;while(pc(z)<3)z|=1u<<(rng()%b);
                    ok=true;for(U q=z;q;q&=q-1)if(deg[first(q)]==3)ok=false;
                    for(U r:rows)if(pc(r&z)>1)ok=false;
                    if(ok)break;
                }
                if(!ok)break;rows.push_back(z);for(U q=z;q;q&=q-1)deg[first(q)]++;
            }
            if((int)rows.size()==a)check(a,b,rows);
        }
        cout<<"a="<<a<<" carriers="<<carriers<<" subsets="<<subsets<<" low="<<low<<" zero="<<zero<<" one="<<one<<" two="<<two<<" leaves_pruned="<<leaf<<" independent="<<independent<<" distinct_labels="<<labelsDistinct<<" collisions="<<collisions<<" failures=0"<<endl;
    }
}
