// Independent finite controls of the mixed required/forbidden matching
// count and padded physical binary comparisons. Synthetic graphs may contain dyadics.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;using U=uint32_t;using E=pair<int,int>;
int n;U all;vector<U>C,W,H;
int pc(U x){return __builtin_popcount(x);}int first(U x){return __builtin_ctz(x);}
int inner(const vector<U>&g,U s){int z=0;for(U v=s;v;v&=v-1)z+=pc(g[first(v)]&s);return z/2;}
int cut(const vector<U>&g,U s){int z=0;for(U v=s;v;v&=v-1)z+=pc(g[first(v)]&~s);return z;}
vector<U> comps(const vector<U>&g,U s){
 vector<U>r;while(s){U a=0,f=s&-s;while(f){a|=f;U b=0;for(U q=f;q;q&=q-1)b|=g[first(q)];f=b&s&~a;}r.push_back(a);s&=~a;}return r;
}
bool strict(){for(U s=1;s<all;s++)if(3*pc(s)-2*inner(W,s)<3)return false;return true;}
bool C4free(){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(pc(W[i]&W[j])>1)return false;return true;}
long long graphs,tests,successes,failures,forest,cyclic,lowParity,indepOnly,parityTests,prunes,formalDrops,zero,one,two,forestLarge,nonemptyL,cap3free,rankBound;
array<long long,4> mixes{},badMix{},forestMix{},cycleMix{};
bool matching(U s,vector<int>&memo){
 if(!s)return true;int &m=memo[s];if(m>=0)return m;int v=first(s);
 for(U t=H[v]&s;t;t&=t-1)if(matching(s&~(1u<<v)&~(1u<<first(t)),memo))return m=1;
 return m=0;
}
U largerTreePart(U K){
 U P=K&-K,Q=0,f=P;
 while(f){U g=0;for(U r=f;r;r&=r-1)g|=C[first(r)]&K;
  g&=~(P|Q);if(!g)break;Q|=g;U h=0;for(U r=g;r;r&=r-1)h|=C[first(r)]&K;
  h&=~(P|Q);P|=h;f=h;
 }
 assert((P|Q)==K&&inner(C,P)==0&&inner(C,Q)==0);
 return pc(P)>=pc(Q)?P:Q;
}
bool padded(U A,U B,int &lost,int &dim){
 vector<int> aa,bb;for(U r=A;r;r&=r-1)aa.push_back(first(r));for(U r=B;r;r&=r-1)bb.push_back(first(r));
 int a=aa.size(),b=bb.size();vector<uint64_t> rows;vector<U> cols(b);lost=0;vector<int> formal;
 for(int i=0;i<a;i++){
  uint64_t row=0;int d=0;
  assert(pc(W[aa[i]])==3);
  for(int j=0;j<b;j++)if(W[aa[i]]>>bb[j]&1){row|=1ull<<j;cols[j]|=1u<<i;d++;}
  for(int j=d;j<3;j++){assert(b+lost<63);row|=1ull<<(b+lost);lost++;formal.push_back(i);}
  assert(__builtin_popcountll(row)==3);rows.push_back(row);
 }
 dim=b+lost-a;
 vector<uint64_t> span(1u<<a);bool has=false;
 for(U t=1;t<(1u<<a);t++){
  span[t]=span[t&(t-1)]^rows[first(t)];++parityTests;int h=__builtin_popcountll(span[t]);
  if(h>2)continue;
  has=true;lowParity++;if(h==0)zero++;if(h==1)one++;if(h==2)two++;
  vector<U>g(a);int actualFormal=0;
  for(int f=0;f<lost;f++)if(span[t]>>(b+f)&1)actualFormal++;
  formalDrops+=actualFormal;
  int actualDrop=actualFormal;
  for(int j=0;j<b;j++){
   U q=t&cols[j];if(pc(q)%2){q&=q-1;actualDrop++;}
   if(!q)continue;assert(pc(q)==2);int x=first(q),y=first(q&(q-1));
   assert(!(g[x]>>y&1));assert(W[aa[x]]>>bb[j]&1&&W[aa[y]]>>bb[j]&1);
   g[x]|=1u<<y;g[y]|=1u<<x;
  }
  assert(actualDrop==h);int deficit=0;U leaves=0;
  for(U q=t;q;q&=q-1){int x=first(q),d=pc(g[x]&t);assert(d>=1&&d<=3);deficit+=3-d;if(d==1)leaves|=1u<<x;}
  assert(deficit==h);
  U keep=t;
  if(leaves){assert(pc(leaves)==1&&h==2);keep&=~leaves;prunes++;}
  assert(keep);int fd=0;
  for(U q=keep;q;q&=q-1){int d=pc(g[first(q)]&keep);assert(d>=2&&d<=3);fd+=3-d;}
  assert(fd<=2);int j=pc(keep);assert(3*j-2<=2*b);
  break; // one explicit physical comparison suffices
 }
 if(!has){indepOnly++;assert(dim>=0);assert(b+lost< (1ull<<dim));rankBound++;}
 return has;
}
void check(const vector<E>&R,const vector<E>&F,int mode){
 tests++;mixes[mode]++;U X=0;for(auto [a,b]:R){assert(!(X>>a&1)&&!(X>>b&1));X|=(1u<<a)|(1u<<b);}
 int r=R.size(),f=F.size();H=C;for(auto [a,b]:F){H[a]&=~(1u<<b);H[b]&=~(1u<<a);}
 vector<int>memo(1u<<n,-1);U rest=all^X;
 if(matching(rest,memo)){successes++;return;}
 failures++;badMix[mode]++;
 bool found=false;
 for(U us=rest;;us=(us-1)&rest){
  U B0=X|us;auto cs=comps(H,all^B0);int k=pc(us),q=0;
  for(U v:cs)q+=pc(v)%2;
  if(q>k){
   found=true;int delta=q-k;assert(delta>=2&&delta%2==0);
   vector<int>co(n,-1);for(int i=0;i<(int)cs.size();i++)for(U t=cs[i];t;t&=t-1)co[first(t)]=i;
   int z=0;for(auto [a,b]:F)if(co[a]>=0&&co[b]>=0&&co[a]!=co[b])z++;
   int sum=0,cycOdd=0,cycEven=0,cycVertices=0;bool cyc3=false;
   U A=0,B=B0;
   for(U K:cs){
    int c=cut(C,K);sum+=c;assert(c%2==pc(K)%2&&c>=3);
    if(pc(K)%2)assert(c<=4*r+2*z-3*delta+3);
    else assert(c<=4*r+2*z-3*delta);
    if(inner(C,K)>=pc(K)){
     cycOdd+=pc(K)%2;cycEven+=!(pc(K)%2);cycVertices+=pc(K);
     if(c==3)cyc3=true;
    }else{assert(inner(C,K)==pc(K)-1);U t=largerTreePart(K);A|=t;B|=K^t;}
   }
   assert(sum<=3*k+4*r+2*z);
   assert(!(A&B));assert(pc(A)+pc(B)+cycVertices==n);
   assert(pc(B)-pc(A)<=2*r-delta+cycOdd);assert(2*pc(B)+2<=n+2*r);
   int lost,dim;bool low=padded(A,B,lost,dim);assert(lost<=2*z);nonemptyL+=lost>0;
   assert(dim<=2*r-delta+cycOdd+2*z);
   if(cycVertices==0){
    forest++;forestMix[mode]++;
    int threshold=(1<<(2*(r+f)-1))-2*r-4*f;
    if(!low)assert(n<=threshold);
    if(n>threshold){assert(low);forestLarge++;}
   }else{cyclic++;cycleMix[mode]++;}
   if(!cyc3){
    cap3free++;assert(2*cycOdd<=4*r+2*z-3*delta);
    assert(dim<=4*r+3*f-5);
   }
   break;
  }
  if(!us)break;
 }
 assert(found);
}
void test(mt19937&rng){
 W=C;W[0]&=~2u;W[1]&=~1u;
 if(!strict()||!C4free())return;
 graphs++;vector<E>edges;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(W[a]>>b&1)edges.push_back({a,b});
 U J=all^3u;U common=W[0]&W[1];if(common){int x=first(common),z=first(W[x]&~3u);J&=~((1u<<x)|(1u<<z));}
 vector<E>je;for(auto [a,b]:edges)if((J>>a&1)&&(J>>b&1))je.push_back({a,b});
 for(int rep=0;rep<90;rep++){
  int mode=rep%4,r=1,f=2;if(mode==1){r=2;f=1;}if(mode==2){r=3;f=0;}if(mode==3){r=2;f=0;}
  shuffle(je.begin(),je.end(),rng);
  vector<E>R{{0,1}},F;U used=3;
  for(auto e:je){auto [a,b]=e;U t=(1u<<a)|(1u<<b);if((int)R.size()<r&&!(t&used)){R.push_back(e);used|=t;}}
  if((int)R.size()!=r)continue;
  shuffle(je.begin(),je.end(),rng);
  for(auto e:je)if((int)F.size()<f&&find(R.begin(),R.end(),e)==R.end())F.push_back(e);
  if((int)F.size()==f)check(R,F,mode);
 }
}
int main(){
 mt19937 rng(274);
 for(n=8;n<=16;n+=2){
  all=(1u<<n)-1;int valid=0;
  for(int it=0;it<200000&&valid<500;it++){
   C.assign(n,0);C[0]=2;C[1]=1;vector<int>st;
   for(int i=0;i<n;i++)for(int j=0;j<(i<2?2:3);j++)st.push_back(i);
   shuffle(st.begin(),st.end(),rng);bool ok=true;
   for(int i=0;i<(int)st.size();i+=2){int a=st[i],b=st[i+1];if(a==b||(C[a]>>b&1)){ok=false;break;}C[a]|=1u<<b;C[b]|=1u<<a;}
   if(ok){valid++;test(rng);}
  }
 }
 cout<<"graphs="<<graphs<<" tests="<<tests<<" success="<<successes<<" failures="<<failures<<" forest="<<forest<<" cyclic="<<cyclic<<" low_parity="<<lowParity<<" no_low="<<indepOnly<<" parity_subsets="<<parityTests<<" formal_drops="<<formalDrops<<" prunes="<<prunes<<" zero="<<zero<<" one="<<one<<" two="<<two<<" forest_above_threshold="<<forestLarge<<" padded_cases="<<nonemptyL<<" no_cyclic3="<<cap3free<<" rank_checks="<<rankBound<<" errors=0"<<endl;
 for(int i=0;i<4;i++)cout<<"mode="<<i<<" tests="<<mixes[i]<<" failed="<<badMix[i]<<" forest="<<forestMix[i]<<" cyclic="<<cycleMix[i]<<endl;
}
