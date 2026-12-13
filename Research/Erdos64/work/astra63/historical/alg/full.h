int M[L][L], N[L][L], masks[L][L];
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
void eval(int it) {
 int d=0;
 for(int v=1;v<n;v++){
  if (__builtin_popcount(A[v])<2 || ((v==1||v==n-1) && __builtin_popcount(A[v])<3))return;
  if(__builtin_popcount(A[v])==2) d++;
  B[v]=A[v]&~1;
 }
 bool ear=false;
 for(int i=2;i<n-1;i++)for(int j=i+1;j<n-1;j++){
  if(__builtin_popcount(B[i])!=2 || __builtin_popcount(B[j])!=2 || !(B[i]>>j&1))continue;
  int x=__builtin_ctz(B[i]^(1<<j)),y=__builtin_ctz(B[j]^(1<<i));
  if(x!=y && x!=1&&x!=n-1&&y!=1&&y!=n-1 && !(B[x]>>y&1))ear=true;
 }
 if(!ear)return;
 memset(M,0,sizeof(M));memset(N,0,sizeof(N));memset(masks,0,sizeof(masks));
 int miss=0;
 for(int s:{1,n-1}){
   dfs(s,s,1<<s,0);
   for(int v=1;v<n;v++)if(v!=s){
    if(!(B[s]>>v&1)&&!M[s][v]) return;
    if(!N[s][v])return;
   }
 }
 for(int v=2;v<n-1;v++){
   if(M[1][v] && M[n-1][v] && __builtin_popcount(M[1][v]|M[n-1][v])==1)return;
 }
 for(int s=2;s<n-1;s++){
   dfs(s,s,1<<s,0);
   for(int v=s+1;v<n-1;v++){
    if(!(B[s]>>v&1)&&!M[s][v])miss++;
    if(!N[s][v])miss++;
    if(miss>minmiss)return;
   }
 }
 if(miss<minmiss || (miss==minmiss && d<bestdef)){
  minmiss=miss;bestdef=d;
  cout<<n<<" it "<<it<<" miss "<<miss<<" d "<<d<<" B ";
  for(int v=1;v<n;v++)cout<<B[v]<<" ";cout<<endl;
 }
}
