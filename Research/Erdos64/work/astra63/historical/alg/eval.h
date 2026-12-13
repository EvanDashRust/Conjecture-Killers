constexpr bool requireAll = false;
constexpr bool requireX = false;
int M[2][L], masks[2][L],N[2][L];
void dfs(int i,int u,int mask,int len){
  if(len>=8)return;
  for(int m=B[u]&~mask;m;m&=m-1){
     int v=__builtin_ctz(m);
     if(len==6) M[i][v]|=1<<u;
     if(len==7) N[i][v]|=1<<u;
     masks[i][v]|=1<<(len+1);
     dfs(i,v,mask|(1<<v),len+1);
  }
}
int minmiss=100,bestdef=100;
bool check(int s,int t,int mask,int len){
 if(s==t) return len==4||len==8||len==16;
 if(len==8&&n<17)return false;
 for(int m=A[s]&~mask;m;m&=m-1)
 if(check(__builtin_ctz(m),t,mask|(m&-m),len+1)) return true;
 return false;
}
void eval(int it) {
 int d=0;
 for(int v=1;v<n;v++){
  if (__builtin_popcount(A[v])<2 || ((v==1||v==n-1) && __builtin_popcount(A[v])<3))return;
  if(__builtin_popcount(A[v])==2) d++;
  B[v]=A[v]&~1;
 }
 memset(M,0,sizeof(M));memset(N,0,sizeof(N));memset(masks,0,sizeof(masks));
 int miss=0;
 for(int i=0;i<2;i++){
   int s=i?n-1:1;
   dfs(i,s,1<<s,0);
   for(int v=1;v<n;v++)if(v!=s){
    if(!(B[s]>>v&1)&&!M[i][v]) miss++;
    if((requireAll||!(B[s]&B[v]))&&!N[i][v])miss++;
    if(miss>minmiss)return;
   }
 }
 for(int v=2;v<n-1;v++){
   if(M[0][v] && M[1][v] && __builtin_popcount(M[0][v]|M[1][v])==1)miss++;
   if(requireX && N[0][v] && N[1][v] && __builtin_popcount(N[0][v]|N[1][v])==1)miss++;
 }
 for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(!(A[u]&A[v])&&!check(u,v,1<<u,0))miss++;
 if(miss<minmiss || (miss==minmiss && d<bestdef)){
  minmiss=miss;bestdef=d;
  cout<<n<<" it "<<it<<" miss "<<miss<<" d "<<d<<" B ";
  for(int v=1;v<n;v++)cout<<B[v]<<" ";cout<<endl;
 }
}
