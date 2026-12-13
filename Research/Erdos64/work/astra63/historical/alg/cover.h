int M[L][L],N[L][L], masks[L][L], S[L];
void dfs(int i,int u,int mask,int len){
  if(len>=8)return;
  for(int m=B[u]&~mask;m;m&=m-1){
     int v=__builtin_ctz(m);
     masks[i][v]|=1<<(len+1);if(len==6) M[i][v]|=1<<u;
     if(len==7) N[i][v]|=1<<u;
     dfs(i,v,mask|(1<<v),len+1);
  }
}
int minmiss=100,bestdef=100;
void eval(int it) {
 int d=0,h=0;
 for(int v=1;v<n;v++){
  if (__builtin_popcount(A[v])<2 || ((v==1||v==n-1) && __builtin_popcount(A[v])<3))return;
  if(__builtin_popcount(A[v])==2) d++;
  if(__builtin_popcount(A[v])>3)h|=1<<v;
  B[v]=A[v]&~1;
 }
 for(int u=1;u<n;u++)if(h>>u&1 && (A[u]&h))return;
 if(A[1]>>(n-1)&1)return;
 bool ear=false;
 int x,y;
 for(int i=2;i<n-1;i++)for(int j=i+1;j<n-1;j++){
  if(__builtin_popcount(B[i])!=2 || __builtin_popcount(B[j])!=2 || !(B[i]>>j&1))continue;
  x=__builtin_ctz(B[i]^(1<<j));y=__builtin_ctz(B[j]^(1<<i));
  if(x!=y && x!=1&&x!=n-1&&y!=1&&y!=n-1 && !(B[x]>>y&1) && !((B[x]|B[y])&h)){ear=true;goto out;}
 }
 out:
 if(!ear)return;
 h|=(1<<x)|(1<<y);
 for(int v=0;v<n;v++) if(__builtin_popcount(A[v])==3 && __builtin_popcount(A[v]&h)>=2)return;
 int nt=n+4;
 for(int v=0;v<2;v++){
  int r=n+2*v;
  B[x]|=1<<r;B[y]|=1<<(r+1);
  B[r]=(1<<x)|(1<<(r+1));B[r+1]=(1<<r)|(1<<y);
 }
 memset(masks,0,sizeof(masks));memset(M,0,sizeof(M));memset(N,0,sizeof(N));
 int miss=0;
 for(int s:{1,n-1}){
   dfs(s,s,1<<s,0);
   for(int v=1;v<nt;v++)if(v!=s){
    if(!(B[s]>>v&1)&&!M[s][v]) return;
    if(!N[s][v])return;
   }
 }
 for(int v=2;v<nt;v++)if(v!=n-1){
   if(M[1][v] && M[n-1][v] && __builtin_popcount(M[1][v]|M[n-1][v])==1)return;
 }
 for(int s=2;s<nt;s++)if(s!=n-1){
   dfs(s,s,1<<s,0);
   for(int v=s+1;v<nt;v++)if(v!=n-1){
    if(!(B[s]>>v&1)&&!M[s][v])miss++;
    if(!(B[s]&B[v])&&!N[s][v]&&!(masks[s][v]>>4&1))miss++;
    if(miss>minmiss)return;
   }
 }
 if(miss<minmiss || (miss==minmiss && d<bestdef)){
  minmiss=miss;bestdef=d;
  cout<<n<<" it "<<it<<" miss "<<miss<<" d "<<d<<" B ";
  for(int v=1;v<nt;v++)cout<<B[v]<<" ";cout<<endl;
 }
}
