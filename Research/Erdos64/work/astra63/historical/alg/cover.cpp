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
#include "cover.h"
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
 for(n=14;n<=17;n++){
   minmiss=bestdef=100;
   for(int it=1;it<=1000000;it++){
    cap=3+(it%5==0);run(it);
   }
 }
}
