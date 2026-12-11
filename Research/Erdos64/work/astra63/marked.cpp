// Enumerate partial physical graphs, adding one edge of a deficient vertex.
// No label-propagation or path-length cutoff is used here.
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cassert>
using Mask=uint32_t;
static Mask bit(int v){return Mask(1)<<v;}
static int pop(Mask v){return std::popcount(v);}
static int take(Mask& a){int i=std::countr_zero(a);a&=a-1;return i;}
struct Search{
    Mask adj[32]={};
    int m,first,cap;
    Mask labels;
    uint64_t nodes=0,dead=0,tops=0,exceptions=0,limit;
    bool reduce=true;
    void edge(int a,int b){adj[a]^=bit(b); adj[b]^=bit(a);}
    // Union of endpoints reached by a simple 2, 3 or 7 edge path.
    template<int depth> Mask ban(int i,Mask seen) const{
        Mask next=adj[i]&~seen;
        if constexpr(depth==6)return next;
        else{
            Mask ans=(depth==1||depth==2)?next:0;
            while(next){int j=take(next);ans|=ban<depth+1>(j,seen|bit(j));}
            return ans;
        }
    }
    Mask domain(int i,int n,int w) const{
        Mask d=(bit(n)-1)&~(1u|bit(i)|adj[i]);
        if(i==w)d&=~labels;
        return d&~ban<0>(i,bit(i));
    }
    // The chosen vertex is fixed. Use explicit automorphisms only.
    Mask quotient(Mask options,int i)const{
        Mask unused_labels=0, unused_hosts=0;
        for(int s=1;s<=m;s++){
            int a=1+m+2*(s-1);
            if(i==a||i==a+1||i==s)continue;
            if(adj[a]==adj[a+1])options &= ~bit(a+1);
            if(pop(adj[s])==3 && pop(adj[a])==1 && pop(adj[a+1])==1){
                unused_labels|=bit(s);unused_hosts|=bit(a);
            }
        }
        for(Mask t:{unused_labels,unused_hosts}){
            Mask part=t&options;
            if(part) options &= ~(part&(part-1));
        }
        return options;
    }
    void search(int n,int w){
        if(limit && nodes>=limit){std::fprintf(stderr,"INCOMPLETE at %llu\n",(unsigned long long)nodes);std::exit(2);}
        ++nodes;
        int best=100,x=-1;
        Mask opt=0;
        for(int i=m+1;i<n;i++){
            int missing=3-(i==w)-pop(adj[i]);
            if(missing<=0) continue;
            bool spare=(w<0 && i>=first && !(adj[i]&labels));
            Mask eligible=domain(i,n,w);
            int slack=pop(eligible)+(cap-n)+spare-missing;
            if(slack<0){++dead;return;}
            Mask available=reduce?quotient(eligible,i):eligible;
            int cost=pop(available)+spare;
            if(cost<best){x=i; best=cost; opt=available;}
        }
        if(x<0){
            // A possible completion (even if it lacks w) must be reported.
            std::printf("UNRESOLVED n=%d w=%d\n",n,w);
            for(int i=0;i<n;i++){
                std::printf("%d",i);Mask a=adj[i];
                while(a)std::printf(" %d",take(a));
                std::puts("");
            }
            std::exit(1);
        }
        if(n==cap) ++tops;
        if(w<0 && x>=first && !(adj[x]&labels) && pop(adj[x])==2){
            ++exceptions; search(n,x);
        }
        while(opt){
            int j=take(opt);
            edge(x,j);search(n,w);edge(x,j);
        }
        if(n<cap){edge(x,n);search(n+1,w);edge(x,n);}
    }
    void run(int d,int rem,uint64_t stop,bool sym){
        m=d-1;first=3*m+1;cap=first+rem;limit=stop;reduce=sym;
        assert(d>=3 && cap<=31 && rem>=0);
        labels=bit(m+1)-2;
        for(int s=1;s<=m;s++){
            edge(0,s);
            int x=m+1+2*(s-1); edge(s,x);edge(s,x+1);
        }
        search(first,-1);
        std::printf("CLOSED d=%d rem=%d cap=%d sym=%d nodes=%llu dead=%llu at_cap=%llu w_chosen=%llu\n",
                    d,rem,cap,sym,(unsigned long long)nodes,(unsigned long long)dead,(unsigned long long)tops,(unsigned long long)exceptions);
    }
};
int main(int argc,char**argv){
    if(argc<3||argc>5){std::fprintf(stderr,"d remainder [diagnostic node limit, 0 for none] [symmetry 0 or 1]\n");return 3;}
    Search t;
    t.run(std::atoi(argv[1]),std::atoi(argv[2]),argc>=4?std::strtoull(argv[3],nullptr,10):0,argc<5 || std::atoi(argv[4]));
}
