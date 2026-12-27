// Independent exhaustive labelled finite controls (not a proof by census).
// No dyadic exclusion: the structural theorem is purely deficit-based.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int n; unsigned adj[9]; unsigned full; uint64_t candidates, stricts, cuts, edgecuts, errors;
uint64_t degreeHist[10]; uint64_t splitHist[10][10];
int def(unsigned s){int b=0;for(unsigned t=s;t;t&=t-1){int v=countr_zero(t);b+=max(0,3-popcount(adj[v]&s));if(b>3)return b;}return b;}
unsigned neigh(unsigned a){unsigned z=0;for(unsigned t=a;t;t&=t-1)z|=adj[countr_zero(t)];return z;}
int main(int argc,char**argv){
 int maxn=argc>1?atoi(argv[1]):7;
 for(n=2;n<=maxn;n++){
   full=(1u<<n)-1; vector<pair<int,int>> edges;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)edges.push_back({i,j});
   candidates=stricts=cuts=edgecuts=errors=0;for(auto &x:degreeHist)x=0;for(auto&r:splitHist)for(auto&x:r)x=0;
   for(auto &x:adj)x=0;
   uint64_t lim=1ull<<edges.size();
   for(uint64_t i=0;i<lim;i++){
     if(i){int k=countr_zero(i);auto [a,b]=edges[k];adj[a]^=1u<<b;adj[b]^=1u<<a;}
     if(def(full)!=2)continue;
     ++candidates;
     bool ok=true;for(unsigned s=1;s<full;s++)if(def(s)<=2){ok=false;break;}
     if(!ok)continue;++stricts;
     unsigned ports=0;for(int v=0;v<n;v++)if(popcount(adj[v])==2)ports|=1u<<v;
     if(popcount(ports)!=2)++errors;
     if(neigh(1u<<countr_zero(ports))&ports)++errors;
     for(unsigned D=0;D<=full;D++)if(popcount(D)<=2){
       unsigned rem=full^D;if(popcount(rem)<2)continue;
       unsigned A=rem&-rem,prev=0;while(prev!=A){prev=A;A|=neigh(A)&rem;}
       unsigned B=rem^A;if(!B)continue;
       ++cuts;
       if(popcount(D)!=2||popcount(A&ports)!=1||popcount(B&ports)!=1||D&ports)++errors;
       for(unsigned s=D;s;s&=s-1){int v=countr_zero(s);int da=popcount(adj[v]&A),db=popcount(adj[v]&B),d=popcount(adj[v]);++degreeHist[d];++splitHist[da][db];
         if(d<3||d>5||da<1||da>2||db<1||db>2)++errors;
       }
       int p=countr_zero(ports),q=countr_zero(ports&(ports-1));
       if(!(D>>p&1)&&!(D>>q&1))continue; // original two-port clique edge connects this split
       ++errors;
     }
     // All nontrivial two-edge partitions: six endpoints and one port per side.
     for(unsigned A=1;A<full;A+=2){unsigned B=full^A;if(popcount(A)<2||popcount(B)<2)continue;
       int cnt=0;unsigned ea=0,eb=0;for(unsigned t=A;t;t&=t-1){int v=countr_zero(t);unsigned x=adj[v]&B;cnt+=popcount(x);if(x)ea|=1u<<v;eb|=x;}
       if(cnt!=2)continue;++edgecuts;
       if(popcount(ea)!=2||popcount(eb)!=2||(ea|eb)&ports||popcount(ports&A)!=1)++errors;
       for(unsigned x=ea|eb;x;x&=x-1)if(popcount(adj[countr_zero(x)])!=3)++errors;
     }
   }
   cout<<"n="<<n<<" candidates="<<candidates<<" strict="<<stricts<<" splits="<<cuts<<" nontrivial_edgecuts="<<edgecuts<<" mismatches="<<errors<<" degree_hist=";
   for(int d=0;d<n;d++)if(degreeHist[d])cout<<d<<":"<<degreeHist[d]<<",";
   cout<<" contacts=";for(int a=1;a<=2;a++)for(int b=1;b<=2;b++)if(splitHist[a][b])cout<<a<<"/"<<b<<":"<<splitHist[a][b]<<",";
   cout<<endl;
 }
}
