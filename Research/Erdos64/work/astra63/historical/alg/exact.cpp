#include <bits/stdc++.h>
using namespace std;
constexpr int L=24;
mt19937 rng(51); int n,cap;
int A[L],B[L];
bool oddpath(int u,int v,int mask,int len){
  if (u==v) return len==3 || len==7 || len==15;
  if(len>=15 || (n<=16 && len>=7)) return false;
  for(int m=A[u]&~mask;m;m&=m-1) if(oddpath(__builtin_ctz(m),v,mask|(m&-m),len+1))return true;
  return false;
}
bool add(int u,int v){
  if (u==v || A[u]>>v&1 || __builtin_popcount(A[u])>=(u==1 || u==n-1?3:cap) ||__builtin_popcount(A[v])>=(v==1||v==n-1?3:cap) || oddpath(u,v,1<<u,0)) return false;
  A[u]|=1<<v; A[v]|=1<<u;return true;
}
int P[L], M[2][L], masks[2][L];
void dfs(int i,int u,int mask,int len){
  if(len>=16)return;
  for(int m=B[u]&~mask;m;m&=m-1){
     int v=__builtin_ctz(m);
     if(len==2||len==6||len==14) M[i][v]|=1<<u;
     masks[i][v]|=1<<(len+1);
     dfs(i,v,mask|(1<<v),len+1);
  }
}
int minmiss=100,bestdef=100;
void eval(int it) {
 int d=0;
 for(int v=1;v<n;v++){
  if (__builtin_popcount(A[v])<2 || ((v==1||v==n-1) && __builtin_popcount(A[v])<3))return;
  if(__builtin_popcount(A[v])==2) d++;
  B[v]=A[v]&~1;
 }
 memset(M,0,sizeof(M));memset(masks,0,sizeof(masks));
 int miss=0;
 for(int i=0;i<2;i++){
   int s=i?n-1:1;
   dfs(i,s,1<<s,0);
   for(int v=1;v<n;v++)if(v!=s){
    if(!(B[s]>>v&1)&&!M[i][v]) miss++;
    if(!(B[s]&B[v])&&!(masks[i][v]&((1<<4)|(1<<8)|(1<<16))))miss++;
    if(miss>minmiss)return;
   }
 }
 for(int v=2;v<n-1;v++)
   if(M[0][v] && M[1][v] && __builtin_popcount(M[0][v]|M[1][v])==1)miss++;
 if(miss<minmiss || (miss==minmiss && d<bestdef)){
  minmiss=miss;bestdef=d;
  cout<<n<<" it "<<it<<" miss "<<miss<<" d "<<d<<" B ";
  for(int v=1;v<n;v++)cout<<B[v]<<" ";cout<<endl;
 }
}
void run(int it){
 memset(A,0,sizeof(A));
 int k=rng()%(n-4)+5;if(k==8||k==16)k--;
 for(int i=0;i<k-2;i++) add(i,i+1);
 add(k-2,n-1); add(n-1,0);
 vector<pair<int,int>> E;
 for(int i=1;i<n;i++)for(int j=i+1;j<n;j++)E.emplace_back(i,j);
 shuffle(E.begin(),E.end(),rng);
 for(auto [u,v]:E) add(u,v);
 eval(it);
}
int main(int argc,char **argv){
 for(n=7;n<=17;n++){
   minmiss=bestdef=100;
   for(int it=1;it<=1000000;it++){
    cap=3+it%3;run(it);
   }
 }
}
