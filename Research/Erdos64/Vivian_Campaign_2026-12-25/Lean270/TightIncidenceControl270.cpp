// Own finite controls for equality parity and the colour reduction.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int A,B;
vector<int> rows, cols, candidates;
long long carriers, tests, odd, allzero, colourTests, zeroWithDyadic, parityMismatch, colourMismatch;
int pc(int x){return __builtin_popcount((unsigned)x);}
long long rootCount(int root) {
    // Each column chooses no incidence or exactly two; track selected row degrees.
    vector<long long> dp(1<<(2*A)), next(dp.size()); dp[0]=1;
    for(int m:cols) {
        next=dp;
        for(int i=0;i<A;i++) if(m>>i&1) for(int j=i+1;j<A;j++) if(m>>j&1) {
            int step=(1<<(2*i))+(1<<(2*j));
            for(int w=0;w<(int)dp.size();w++)
                if(dp[w]&&((w>>(2*i))&3)<3&&((w>>(2*j))&3)<3)
                    next[w+step]+=dp[w];
        }
        dp.swap(next);
    }
    long long sum=0;
    for(int w=0;w<(int)dp.size();w++) if(dp[w]) {
        bool ok=true; for(int i=0;i<A;i++) if(i!=root) {int z=w>>(2*i)&3;if(z==1||z==2){ok=false;break;}}
        if(ok) sum+=dp[w];
    }
    return sum;
}
int allocationParity(int root,int j=0,int used=0) {
    if(j==B) {
        for(int i=0;i<A;i++){
            int req=pc(rows[i])-(i==root?0:2);
            if(req<0||((used>>(2*i))&3)!=req)return 0;
        }
        return 1;
    }
    int ans=0;
    for(int i=0;i<A;i++)if(cols[j]>>i&1){
        int req=pc(rows[i])-(i==root?0:2);
        if(((used>>(2*i))&3)<req)ans^=allocationParity(root,j+1,used+(1<<(2*i)));
    }
    return ans;
}
bool hasC8(){
    // On the A side, a 4-cycle through four distinct shared columns is physical C8.
    for(int i=0;i<A;i++) for(int j=0;j<A;j++)if(j!=i)
    for(int k=0;k<A;k++)if(k!=i&&k!=j)
    for(int l=0;l<A;l++)if(l!=i&&l!=j&&l!=k){
        int u=rows[i]&rows[j],v=rows[j]&rows[k],w=rows[k]&rows[l],q=rows[l]&rows[i];
        if(u&&v&&w&&q&&pc(u|v|w|q)==4)return true;
    }
    return false;
}
void check(){
    cols.assign(B,0);
    for(int i=0;i<A;i++)for(int j=0;j<B;j++)if(rows[i]>>j&1)cols[j]|=1<<i;
    if(any_of(cols.begin(),cols.end(),[](int m){return !m||pc(m)>3;}))return;
    ++carriers;
    bool all=true;
    for(int r=0;r<A;r++){
        long long n=rootCount(r);int p=allocationParity(r);
        ++tests;odd+=(n%2);
        if((n%2)!=p){++parityMismatch;abort();}
        if(n!=1)all=false;
    }
    if(!all)return;
    ++allzero;
    if(hasC8())++zeroWithDyadic;
    // Reconstruct the two-dimensional nullspace of cubic rows by brute force.
    vector<int>K;
    for(int w=1;w<(1<<B);w++){
        bool good=true;for(int r:rows)if(pc(r)==3&&(pc(r&w)&1)){good=false;break;}
        if(good)K.push_back(w);
    }
    if(K.size()!=3){++colourMismatch;abort();}
    vector<int>c(B);array<int,4>n{},d{},k{};
    for(int j=0;j<B;j++){
        c[j]=((K[0]>>j)&1)+2*((K[1]>>j)&1);
        if(c[j]==0){++colourMismatch;abort();}
        n[c[j]]++;d[c[j]]+=3-pc(cols[j]);
    }
    int x=0,y=0,e=0;
    for(int r:rows){
        int m=0;for(int j=0;j<B;j++)if(r>>j&1)m|=1<<c[j];
        if(pc(r)<2||pc(m)!=pc(r)){++colourMismatch;abort();}
        e+=pc(r);x+=3-pc(r);
        if(pc(r)==2)for(int j=1;j<=3;j++)if(m>>j&1)k[j]++;
    }
    y=3*B-e;int sum=0;
    for(int remove=1;remove<=3;remove++){
        vector<int>deg(B);int edge=0;vector<vector<int>>adj(B,vector<int>(B));
        for(int r:rows){
            vector<int>v;for(int j=0;j<B;j++)if((r>>j&1)&&c[j]!=remove)v.push_back(j);
            if(v.size()==2){
                int a=v[0],b=v[1];assert(c[a]!=c[b]);assert(!adj[a][b]);
                adj[a][b]=adj[b][a]=1;deg[a]++;deg[b]++;edge++;
            }
        }
        int dr=0;for(int j=0;j<B;j++)if(c[j]!=remove)dr+=3-deg[j];
        if(dr!=y-d[remove]+k[remove]){++colourMismatch;abort();}
        assert(dr==3*(B-n[remove])-2*edge);
        sum+=dr;colourTests++;
    }
    if(sum!=2*(x+y)){++colourMismatch;abort();}
}
void recurse(int i,int start,int edges,vector<int>& coldeg){
    int total=B+2*A-2;
    if(i==A){if(edges==total)check();return;}
    if(edges+(A-i)>total||edges+3*(A-i)<total)return;
    for(int p=start;p<(int)candidates.size();p++){
        int m=candidates[p],d=pc(m);if(edges+d+(A-i-1)>total||edges+d+3*(A-i-1)<total)continue;
        bool ok=true;for(int r:rows)if(pc(r&m)>1){ok=false;break;}
        if(!ok)continue;
        for(int j=0;j<B;j++)if((m>>j&1)&&coldeg[j]==3){ok=false;break;}
        if(!ok)continue;
        // Column symmetry: previously unused columns used in an initial segment.
        // Only prune if choosing a new column skips a lower unused column.
        bool skipped=false;for(int j=0;j<B;j++)if(coldeg[j]==0){if(m>>j&1){if(skipped){ok=false;break;}}else skipped=true;}
        if(!ok)continue;
        for(int j=0;j<B;j++)if(m>>j&1)coldeg[j]++;
        rows.push_back(m);recurse(i+1,p,edges+d,coldeg);rows.pop_back();
        for(int j=0;j<B;j++)if(m>>j&1)coldeg[j]--;
    }
}
int main(){
    for(A=2;A<=6;A++)for(B=A;B<=A+2;B++){
        carriers=tests=odd=allzero=colourTests=zeroWithDyadic=parityMismatch=colourMismatch=0;
        candidates.clear();for(int m=1;m<(1<<B);m++)if(pc(m)<=3)candidates.push_back(m);
        vector<int>coldeg(B);recurse(0,0,0,coldeg);
        cout<<"a="<<A<<" b="<<B<<" carriers="<<carriers<<" roots="<<tests<<" odd="<<odd<<" zero_only_all_roots="<<allzero<<" colour_reductions="<<colourTests<<" zero_carriers_C8="<<zeroWithDyadic<<" mismatches="<<parityMismatch+colourMismatch<<endl;
    }
}
