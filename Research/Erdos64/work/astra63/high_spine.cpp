#include "ear64.hpp"
struct High{
 int b;bool audit;
 long long nodes=0, complete=0, refused=0;
 int order=0;
 bool bad(const Graph&g,int v,int w,Mask seen,int l) {
   if(v==w)return l==2||l==6;
   if(l==6)return false;
   Mask n=g.adj[v]&~seen;
   while(n){int i=pop(n);if(bad(g,i,w,seen|bit(i),l+1))return true;}
   return false;
 }
 void visit(const Graph&g,Mask spare){
  ++nodes; order=std::max(order,g.n);
  if(std::popcount(spare)==2){
   Mask c=spare;int v=pop(c),w=pop(c);
   if(bad(g,v,w,bit(v),0)){++refused;return;}
  }
  Options opt(g,std::max(b-4,2),b,audit);
  int v=-1; std::vector<Move> best;
  for(int i=0;i<g.n;++i) {
   int need=(i==b||spare&bit(i)) ? 2:3;
   if(std::popcount(g.adj[i])>=need)continue;
   if(v>=0 && best.empty())break;
   auto trial=opt.enumerate(i,v<0? best.max_size():best.size());
   if(v<0||trial.size()<best.size()){v=i;best.swap(trial);}
  }
  if(v<0){
   ++complete;
   throw std::logic_error("complete candidate");
   return;
  }
  if(std::popcount(spare)<2){
    if(v!=0&&v!=b)visit(g,spare|bit(v));
    for(int u=0;u<g.n;++u)if(u!=v){
      Mask ls=opt.lengths(u,v)&~bit(1);
      while(ls){
       Graph h=g;h.ear(v,u,pop(ls));
       for(int z=g.n;z<h.n;++z)visit(h,spare|bit(z));
      }
    }
  }
  for(auto m:best){
   auto [i,j,x,y,z]=m;
   Graph h=g;
   if(j<0)h.edge(v,i);
   else{int c=h.add();h.ear(c,v,x);h.ear(c,i,y);h.ear(c,j,z);}
   visit(h,spare);
  }
 }
 void run(){
  Graph g;g.add();for(int i=1;i<=b;i++){g.add();g.edge(i-1,i);}
  visit(g,0);
  std::cerr<<b<<" "<<nodes<<" "<<complete<<" "<<refused<<" "<<order<<std::endl;
 }
};
int main(int argc,char**argv){for(int b=std::stoi(argv[1]);b<=std::stoi(argv[2]);++b)High{b,argc>3 && b<=std::stoi(argv[3])}.run();}
