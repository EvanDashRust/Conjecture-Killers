// Unions of two short column supports. See hexagon_budget.md.
// C++20, no graph package. In the first copy columns and rows retain
// their numbers. New columns and rows are numbered in second-copy order.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <initializer_list>
#include <stdexcept>
#include <set>
#include <tuple>
using W=std::uint32_t;
constexpr W bit(int i){return 1u<<i;}
int pop(W x){return std::popcount(x);}
int take(W& s){int v=std::countr_zero(s);s&=s-1;return v;}
void check(bool yes,const char* msg){if(!yes)throw std::logic_error(msg);}
struct Pattern {
  int n=0,m=0;
  W row[24]{},col[14]{},near[14]{};
  W leaves=0;
  Pattern(std::initializer_list<std::array<int,3>> data){
    for(auto c:data){
      for(int r:c){m=std::max(m,r+1);row[r]|=bit(n);col[n]|=bit(r);}
      ++n;
    }
    for(int r=0;r<m;++r)if(pop(row[r])==1)leaves|=bit(r);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)
      if(i!=j && (col[i]&col[j]))near[i]|=bit(j);
    check(pop(leaves)==3,"ports");
  }
};
const Pattern T{{0,1,2},{1,3,4},{2,3,5}};
const Pattern A{{0,1,2},{1,3,4},{3,5,10},{4,5,6},{6,7,8},{2,7,9},{8,9,11}};
const Pattern R{{0,1,2},{3,4,10},{1,3,5},{2,5,6},{6,7,8},{4,7,9},{8,9,11}};
const Pattern B{{0,1,2},{1,3,4},{3,5,6},{4,5,7},{7,8,10},{2,8,9},{6,9,11}};

bool linear(const W *cols,int n,int m){
  W basis[24]{};
  for(int i=0;i<n;i++){
    W z=cols[i];
    while(z){
      int k=std::countr_zero(z);
      if(basis[k])z^=basis[k];else{basis[k]=z;break;}
    }
    if(!z)return false;
  }
  W roots[24]{};
  for(int i=m-1;i>=0;i--){
    W z=basis[i]?basis[i]^bit(i):bit(i),r=0;
    if(!basis[i])r=z;
    else while(z)r^=roots[take(z)];
    if(!r)return false;
    for(int j=i+1;j<m;j++)if(roots[j]==r)return false;
    roots[i]=r;
  }
  return true;
}
bool cycles(const W *cols,int n,int m){
  W at[24]{};
  for(int i=0;i<n;i++)for(W z=cols[i];z;)at[take(z)]|=bit(i);
  auto has=[&](auto&& self,int s,int x,W used,W rows,int d)->bool{
    for(W r=cols[x]&~rows;r;){
      int a=take(r);
      W more=at[a];
      if((d==1||d==3||d==7)&&(more&bit(s)))return true;
      if(d==7)continue;
      more&=~used;
      while(more){
        int v=take(more);
        if(self(self,s,v,used|bit(v),rows|bit(a),d+1))return true;
      }
    }
    return false;
  };
  for(int i=0;i<n;++i)
    if(has(has,i,i,bit(i+1)-1,0,0))return true;
  return false;
}
using Counts=unsigned long long;
struct Join{
  const Pattern &h,&t;
  int mapping[14]{},rowmap[24]{},fixed[14]{};
  bool rooted=false,triangle=false,center=false;
  W image[24]{};
  Counts attempts=0,linear_ok=0,ok=0,overlap[14]{};
  std::set<std::pair<W,W>> touched;
  bool detailed=false;
  explicit Join(const Pattern &h,const Pattern &t):h(h),t(t){
     std::fill_n(fixed,14,-1);
  }
  void accept(W common,int total){
    W cols[14]{};
    std::copy_n(h.col,h.n,cols);
    int n=h.n;
    for(int i=0;i<t.n;i++)if(mapping[i]<0){
      for(W z=t.col[i];z;)cols[n]|=bit(rowmap[take(z)]);
      n++;
    }
    ++attempts;
    if(!linear(cols,n,total))return;
    ++linear_ok;
    if(cycles(cols,n,total))return;
    ++ok;
    ++overlap[pop(common)];
    if(!rooted&& &t==&T && &h==&A && pop(common)<3){
       check(pop(common)==2 && n==h.n+1,"unexpected overlap with A");
       W r=cols[h.n]&(bit(h.m)-1);
       touched.insert({common,r});
       if(common&(bit(1)|bit(2)|bit(3))){
          bool one=(common==(bit(0)|bit(1)))&&
                   (r==(bit(2)|bit(3))||r==(bit(0)|bit(3)));
          bool three=(common==(bit(3)|bit(4)))&&
                    (r==(bit(5)|bit(7))||r==(bit(5)|bit(8))||r==(bit(4)|bit(8)));
          check(one||three,"unexpected triangle at A anchor");
       }
    }
    if(!rooted&& &t==&T && &h==&B)
       check(!(common&bit(5)),"triangle at B center");
    if(triangle&& &t==&A && &h==&A)
       check(mapping[2]==2&&rowmap[10]==10,"different A ports");
    if(detailed&&ok<=20){
      std::printf("  columns");
      for(int i=0;i<t.n;i++)std::printf(" %d",mapping[i]);
      std::printf(" rows");
      for(int i=0;i<t.m;i++)std::printf(" %d",rowmap[i]);
      std::printf("\n");
    }
  }
  void rows(int i,W common,W used,int fresh,int repeat){
    if(i==t.m){accept(common,h.m+fresh);return;}
    W x=image[i];
    bool leaf=t.leaves&bit(i);
    if(!x){
      rowmap[i]=h.m+fresh;
      rows(i+1,common,used,fresh+1,repeat);
    }
    for(int j=0;j<h.m;j++){
      if((used&bit(j))||(h.row[j]&common)!=x)continue;
      if(rooted&&i==0&&j!=0)continue;
      if(pop(t.row[i])+pop(h.row[j])-pop(x)>3)continue;
      int r=repeat+int(leaf&&bool(h.leaves&bit(j)));
      if(r>1)continue;
      rowmap[i]=j;
      rows(i+1,common,used|bit(j),fresh,r);
    }
  }
  void columns(int i,W common){
    if(i==t.n){
      if(!common)return;
      std::fill_n(image,t.m,W(0));
      for(int j=0;j<t.n;j++)if(mapping[j]>=0)
        for(W z=t.col[j];z;)image[take(z)]|=bit(mapping[j]);
      rows(0,common,0,0,0);return;
    }
    if(fixed[i]<0){
      mapping[i]=-1;columns(i+1,common);
    }
    for(int j=0;j<h.n;j++){
      if((common&bit(j))||(fixed[i]>=0&&fixed[i]!=j))continue;
      bool possible=true;
      for(int k=0;k<i;k++)if(mapping[k]>=0)
         possible&=bool(t.near[i]&bit(k))==bool(h.near[j]&bit(mapping[k]));
      if(!possible)continue;
      mapping[i]=j;columns(i+1,common|bit(j));
    }
  }
  void run(){
    if(rooted)fixed[0]=0;
    if(center)fixed[5]=5;
    if(triangle){
      std::array<int,3> a{1,2,3};
      do{
        for(int i=0;i<3;i++)fixed[i+1]=a[i];
        columns(0,0);
      }while(std::next_permutation(a.begin(),a.end()));
    }else columns(0,0);
    std::printf("unions %llu linear %llu accepted %llu overlap",attempts,linear_ok,ok);
    for(int i=0;i<14;++i)if(overlap[i])std::printf(" %dx%llu",i,overlap[i]);
    std::printf("\n");
    for(auto [cols,rows]:touched){
      std::printf("  common");
      W s=cols;while(s)std::printf(" %d",take(s));
      std::printf(" fresh touches");
      s=rows;while(s)std::printf(" %d",take(s));
      std::printf("\n");
    }
    std::fflush(stdout);
  }
};
int main(){
  const Pattern* shapes[]={&T,&A,&R,&B};
  for(int i=0;i<4;i++)for(int j=i;j<4;j++){
    std::printf("fixed leaf %d %d ",i,j);
    Join z(*shapes[i],*shapes[j]);z.rooted=true;z.run();
  }
  for(int i:{1,3})for(int j:{1,3})if(i<=j){
    std::printf("fixed triangle %d %d\n",i,j);
    Join z(*shapes[i],*shapes[j]);z.triangle=z.detailed=true;z.run();
  }
  for(int i:{0,1,3}){
    std::printf("extra hexagon at %d\n",i);
    Join z(*shapes[i],T);z.run();
  }
  std::printf("fixed center\n");
  Join z(B,B);z.center=z.detailed=true;z.run();
  check(z.ok==0,"shared B center");
  std::puts("PASS. Local unions only.");
}
