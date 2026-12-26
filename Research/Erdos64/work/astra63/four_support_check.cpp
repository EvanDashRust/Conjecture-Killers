// Verify the four-port apex receipts and exterior-return obstructions.
// See four_projection.md. No search for missing histories is done here.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
using W=std::uint64_t;
constexpr W bit(int i){return W(1)<<i;}
int pop(W x){return std::popcount(x);}
int take(W& x){int w=std::countr_zero(x); x&=x-1;return w;}
bool power(int k){return (k>=2)&&!(k&(k-1));}
void require(bool b,const char* msg){if(!b)throw std::logic_error(msg);}
struct Graph{
 int n=0,e=0;
 W adj[64]{};
 W edges[96]{};
 void pair_path(int x,W used,int k,W ends,int &allowed){
    if(ends&bit(x)){
       for(int d=1;d<=3;d++)if(power(k+d))allowed&=~(1<<d);
    }
    if(!(ends&~used)||k>=15)return;
    W next=adj[x]&~used;
    while(next&&allowed){
       int y=take(next);
       pair_path(y,used|bit(y),k+1,ends,allowed);
    }
 }
 int exterior(){
    for(int x=0;x<n;x++){
       W h=adj[x];
       while(h){
          int y=take(h);
          if(y>x)edges[e++]=bit(x)|bit(y);
       }
    }
    require(e*2==3*n-4,"edge count");
    int p[4]{};
    auto toggle=[&](W w){
       int a=take(w),b=take(w);
       adj[a]^=bit(b);adj[b]^=bit(a);
    };
    for(int i=0;i<e;i++)for(int j=i+1;j<e;j++){
       toggle(edges[i]);toggle(edges[j]);int allowed=14;
       for(W z=edges[i];z&&allowed;){
          int x=take(z);
          pair_path(x,bit(x),1,edges[j],allowed);
       }
       for(int d=1;d<=3;d++)p[d]+=((allowed>>d)&1);
       toggle(edges[i]);toggle(edges[j]);
    }
    return std::max({n+e-6-p[1],3*e-14-3*p[1]-p[2],
        n+5*e-34-7*p[1]-3*p[2]-4*p[3]});
 }
 bool connected(int gone=-1){
    W all=bit(n)-1;
    if(gone>=0)all^=bit(gone);
    W reach=all&-all,old=0;
    while(old!=reach){
        W more=reach^old;old=reach;
        while(more)reach|=adj[take(more)]&all;
    }
    return reach==all;
 }
 bool two(){
    if(!connected())return false;
    for(int x=0;x<n;x++)if(!connected(x))return false;
    return true;
 }
};
int main(int argc,char**argv){
 try{
    require(argc==2||argc==3,"usage: four_support_check path [last marked length]");
    std::ifstream f(argv[1]);
    require(bool(f),"receipt not readable");
    std::string line;
    std::map<int,int> total,ordinary,worst;
    long long calls=0,rows=0,hist=0,pending=0;
    int limit=-1,expected=4,max_order=0;
    while(std::getline(f,line)){
       std::istringstream is(line);
       char tag;
       require(bool(is>>tag),"empty receipt row");
       if(tag=='T'){
           long long degree,cap,L,n,dead,chords,tripods,masks,hits,depth,top;
           std::string status,end;
           require(bool(is>>degree>>cap>>L>>n>>dead>>chords>>tripods>>masks
                            >>hits>>depth>>top>>status)&&!(is>>end),"counter format");
           if(limit<0)limit=cap;
           require(4<=limit&&limit<=31&&cap==limit&&degree==4&&L==expected,
                   "range or apex degree");
           require(n==1+chords+tripods&&dead+hits<=n&&hits==pending&&masks>0,
                   "counter identity");
           require(0<=depth&&depth<128&&L<=top&&top<=limit&&max_order<=top,
                   "storage count");
           require(status=="CLOSED","open row");
           calls+=n;rows+=masks;hist+=hits;
           ++expected;pending=0;max_order=0;
           continue;
       }
       require(tag=='G',"unknown row");
       Graph g;
       int L,M;W a;
       require(bool(is>>L>>M>>a)&&L==expected&&L<=M&&M<=31&&M%2==1,"graph header");
       g.n=M-1;++pending;
       max_order=std::max(max_order,M);
       require(pop(a)==4&&!(a&1)&&!(a>>M),"apex");
       ++total[g.n];
       for(int x=0;x<g.n;x++){
           W b;
           require(bool(is>>b)&&pop(b)==3&&(b>>M)==0&&!(b&bit(x+1)),"adjacency");
           require(((a>>(x+1))&1)==(b&1),"apex incidence");
           g.adj[x]=b>>1;
       }
       std::string extra;require(!(is>>extra),"extra graph data");
       for(int x=0;x<g.n;x++)for(int y=0;y<x;y++)
           require(bool(g.adj[x]&bit(y))==bool(g.adj[y]&bit(x)),"symmetry");
       if(!g.two())continue;
       ++ordinary[g.n];
       if(g.n<16)continue;
       int v=g.exterior();
       if(!worst.count(g.n)||v<worst[g.n])worst[g.n]=v;
       require(v>57,"surviving exterior estimate");
    }
    int last=(argc==2)?limit:std::stoi(argv[2]);
    require(f.eof()&&limit>=4&&last>=4&&last<=limit&&expected==last+1&&pending==0,
            "missing rows");
    if(last<limit)std::printf("PREFIX ONLY. Last marked length %d.\n",last);
    for(int n=6;n<limit;n+=2){
       std::printf("physical order %d histories %d two-connected %d",n,total[n],ordinary[n]);
       if(worst.count(n))std::printf(" minimum exterior bound %d",worst[n]);
       std::printf("\n");
    }
    std::printf("cap %d calls %lld price rows %lld histories %lld\n",limit,calls,rows,hist);
    std::puts("PASS. Local checks on the receipt only.");
 }catch(const std::exception& e){
    std::cerr<<"INCOMPLETE "<<e.what()<<"\n";
    return 1;
 }
}
