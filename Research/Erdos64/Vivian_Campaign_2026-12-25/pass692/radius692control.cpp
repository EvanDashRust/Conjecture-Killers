#define main original_main
#include "radius692compress.cpp"
#undef main
int main(){
 for(int i=0;i<64;i++)for(int D:DYS)if(D-i>=1&&D-i<=13)dm[i]|=1u<<(D-i);
 mt19937 gen(73919);int cases=0;
 for(int k=0;k<1200;k++){
   G g;int n=5+gen()%15;for(int u=0;u<n;u++)g.add(0);
   for(int u=1;u<n;u++)g.edge(u,gen()%u);
   int extra=gen()%10;for(int i=0;i<extra;i++){int u=gen()%n,v=gen()%n;if(u!=v&&find(g.a[u].begin(),g.a[u].end(),v)==g.a[u].end())g.edge(u,v);}
   for(int q=0;q<3;q++){
    int x=gen()%n;Solver s(g,1);s.p=1;s.deadline=omp_get_wtime()+30.;
    vector<uint16_t> want(n);s.remain=0;
    for(int u=0;u<n;u++){want[u]=u==x?0:gen()&0x3ffe;s.allowed[u]=want[u];s.remain+=__builtin_popcount(want[u]);}
    vector<char> visited(n);visited[x]=1;
    function<void(int,int)> simple=[&](int u,int L){want[u]&=~dm[L];if(L>=63)return;for(int v:g.a[u])if(!visited[v]){visited[v]=1;simple(v,L+1);visited[v]=0;}};
    simple(x,0);s.compress(x);memset(s.seen,0,sizeof(s.seen));s.seen[x]=1;s.dfs(x,0);
    if(s.timed)abort();for(int u=0;u<n;u++)if(s.allowed[u]!=want[u]){cerr<<"MISMATCH "<<k<<" "<<x<<" "<<u<<"\n";return 1;}++cases;
   }
 }
 cout<<"COMPRESSED_vs_UNCOMPRESSED "<<cases<<" cases exact match\n";
}
