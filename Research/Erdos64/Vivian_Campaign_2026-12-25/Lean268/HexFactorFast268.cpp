// Independent exact search for a connected dyadic-free cubic hexagon-factor
// graph, with optionally two missing matching incidences (defect ports).
// Fresh cycles are interchangeable and rotatable until first contacted.
// All new edges are tested for a physical simple dyadic cycle.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
int N,cap,goal,adj[60][3],deg[60],m[60]; U freeMask;
uint64_t nodes,pruned,complete,loops,completedBySites[11];uint64_t stopAt;
bool stopFlag=false,firstWitness=false;
bool path(int v,int target,int remaining,U seen){
    if(v==target)return remaining==0;
    if(!remaining)return false;
    for(int i=0;i<deg[v];i++){int w=adj[v][i];if(!(seen>>w&1) && path(w,target,remaining-1,seen|(1ull<<w)))return true;}
    return false;
}
bool legalShort(int v,int w,int used){
    for(int i=0;i<deg[v];i++)if(adj[v][i]==w)return false;
    for(int d=4;d<=min(8,6*used);d*=2)if(path(v,w,d-1,1ull<<v))return false;
    return true;
}
void add(int v,int w){adj[v][deg[v]++]=w;adj[w][deg[w]++]=v;m[v]=w;m[w]=v;freeMask&=~((1ull<<v)|(1ull<<w));}
void undo(int v,int w){--deg[v];--deg[w];m[v]=m[w]=-1;freeMask|=(1ull<<v)|(1ull<<w);}
void dfs(int used,int defects){
    if(++nodes>stopAt){stopFlag=true;return;}
    if(!freeMask){
      if(defects==goal){
       ++complete;++completedBySites[used];
       if(!firstWitness){
         firstWitness=true;
         cout<<"FIRST WITNESS "<<used<<" sites, "<<defects<<" defects: ";
         for(int v=0;v<6*used;v++)if(m[v]>v)cout<<v<<"-"<<m[v]<<",";
         cout<<" ports=";for(int v=0;v<6*used;v++)if(m[v]==-2)cout<<v<<",";cout<<endl;
       }
      }
      return;
    }
    // MRV among present sockets, one canonical option for a fresh site.
    int pivot=-1;U options=0;int best=999;
    for(U x=freeMask;x;x&=x-1){int v=countr_zero(x);U ok=0;
      for(U z=freeMask&~(1ull<<v);z;z&=z-1){int w=countr_zero(z);if(legalShort(v,w,used))ok|=1ull<<w;else ++pruned;}
      int c=popcount(ok)+(used<cap)+(defects<goal);
      if(c<best){best=c;pivot=v;options=ok;if(c<=1)break;}
    }
    if(pivot<0||!best)return;
    if(defects<goal){m[pivot]=-2;freeMask&=~(1ull<<pivot);dfs(used,defects+1);m[pivot]=-1;freeMask|=1ull<<pivot;if(stopFlag)return;}
    for(U z=options;z;z&=z-1){int w=countr_zero(z);if(6*used>=16 && path(pivot,w,15,1ull<<pivot)){++pruned;continue;}if(w/6==pivot/6)++loops;add(pivot,w);dfs(used,defects);undo(pivot,w);if(stopFlag)return;}
    if(used<cap){
      // Any first contact to an untouched site has an equivalent relabeling
      // to this site at socket zero; first-contact edge cannot close a cycle.
      int w=6*used;freeMask|=63ull<<w;add(pivot,w);dfs(used+1,defects);undo(pivot,w);freeMask&=~(63ull<<w);
    }
}
int main(int argc,char**argv){
 cap=argc>1?atoi(argv[1]):5;goal=argc>2?atoi(argv[2]):0;stopAt=argc>3?strtoull(argv[3],nullptr,10):1000000000ull;
 if(cap<1||cap>10||(goal!=0&&goal!=2))return 2;
 for(int i=0;i<6*cap;i++){int a=i/6*6,k=i%6;deg[i]=2;adj[i][0]=a+(k+1)%6;adj[i][1]=a+(k+5)%6;m[i]=-1;}
 // All rim cycles initially present but active subgraph includes only first.
 freeMask=63;
 dfs(1,0);
 cout<<"scope cap="<<cap<<" defect_ports="<<goal<<" nodes="<<nodes<<" rejected_edge_tests="<<pruned<<" chords="<<loops<<" complete="<<complete<<" exhausted="<<!stopFlag<<"\n";
 for(int k=1;k<=cap;k++)if(completedBySites[k])cout<<"sites="<<k<<" witnesses="<<completedBySites[k]<<"\n";
}
