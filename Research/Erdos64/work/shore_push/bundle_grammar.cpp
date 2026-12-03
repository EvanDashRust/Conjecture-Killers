// Complete six-rail grammar. Pairs of previous- and new-side paths give a fast exact rejection.
#define main saved_dimer_main
#include "dimer_physical.cpp"
#undef main
extern "C" int scanf(const char*,...);
struct Template {
    int typ,flip,mask,n,ne;
    Match edges[32];
    int destination[6];
    unsigned forbidden[15];
};
Template catalogue[64][500];
int lengths[64]{};
struct World {
    Graph g;
    int port[6]{0,1,2,3,4,5};
    int colors=7;
    bool apply(const Template& t) {
        int offset=g.order-6;
        if(offset+t.n>59)abort();
        g.order=offset+t.n;
        for(int i=0;i<t.ne;i++){
            int a=t.edges[i].a,b=t.edges[i].b;
            if(g.add_test(a<6?port[a]:a+offset,b<6?port[b]:b+offset))return false;
        }
        for(int i=0;i<6;i++)if(t.destination[i]>=6)port[i]=t.destination[i]+offset;
        colors^=t.flip;return true;
    }
    void enumerate(int u,Bits seen,int d,const int* reverse,unsigned* paths)const {
        if(reverse[u]>=0 && d) {
            paths[reverse[u]] |= unsigned(1)<<d;
            return;
        }
        if(d==31)return;
        Bits free=g.adj[u]&~seen;
        while(free){int v=__builtin_ctzll(free);free&=free-1;enumerate(v,seen|bit(v),d+1,reverse,paths);}
    }
    void pair_lengths(unsigned* answer) const {
        int reverse[64];for(int i=0;i<64;i++)reverse[i]=-1;
        for(int i=0;i<6;i++)reverse[port[i]]=i;
        int n=0;
        for(int i=0;i<5;i++){
            unsigned local[6]{};
            enumerate(port[i],bit(port[i]),0,reverse,local);
            for(int j=i+1;j<6;j++)answer[n++]=local[j];
        }
    }
};
long long totals[40][12]{},closures=0,missed_small=0;
bool close_small=false;
void grammar(const World&,int,int,int);
void batch(const World& h,int weight,int ntheta,int used,int colorAtStart,int previous,int offset){
    unsigned paths[15];
    h.pair_lengths(paths);
    for(int i=offset;i<lengths[colorAtStart];i++){
        const Template& t=catalogue[colorAtStart][i];
        if (!(t.mask&previous) || (t.mask&used))continue;
        bool killed=false;
        for(int j=0;j<15;j++)if(paths[j]&t.forbidden[j]){killed=true;break;}
        if(killed)continue;
        World child=h;
        if(!child.apply(t))continue;
        int w=weight+(t.n-6)/2;
        int th=ntheta+(t.typ>1);
        grammar(child,w,th,used|t.mask);
        if((used|t.mask)!=63)batch(child,w,th,used|t.mask,colorAtStart,previous,i+1);
    }
}
void grammar(const World& h,int weight,int ntheta,int previous){
    if(weight>=40 || ntheta>=12)abort();
    totals[weight][ntheta]++;
    if(close_small){
        Boundary z;z.g=h.g;
        Triple xs{},ys{};int x=0,y=0;
        for(int i=0;i<6;i++)if((h.colors>>i)&1)xs[x++]=h.port[i];else ys[y++]=h.port[i];
        for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if(ys[i]>ys[j]){int t=ys[i];ys[i]=ys[j];ys[j]=t;}
        do{
            for(bool theta=false;;theta=true){
                closures++;if(!z.closure(xs,ys,theta))missed_small++;
                if(theta)break;
            }
        }while(permute(ys));
    }
    batch(h,weight,ntheta,0,h.colors,previous,0);
}
int main(int argc,char**argv){
    for(int z=0;z<20;z++){
        int c,n;if(scanf("%d%d",&c,&n)!=2||n>500)return 1;
        lengths[c]=n;
        for(int i=0;i<n;i++){
            auto& t=catalogue[c][i];
            if(scanf("%d%d%d%d%d",&t.typ,&t.flip,&t.mask,&t.n,&t.ne)!=5)return 2;
            for(int j=0;j<t.ne;j++)if(scanf("%d%d",&t.edges[j].a,&t.edges[j].b)!=2)return 3;
            for(int& v:t.destination)if(scanf("%d",&v)!=1)return 4;
            for(auto& v:t.forbidden)if(scanf("%u",&v)!=1)return 5;
        }
    }
    World h;
    if(argc<=1 || argv[1][0]!='0'){h.g.add(1,2);h.g.add(4,5);}
    close_small=argc>2 && argv[2][0]=='1';
    grammar(h,0,0,63);
    for(int w=0;w<40;w++){long long sum=0;for(auto x:totals[w])sum+=x;
        if(sum)printf("physical sites %d traces %lld\n",2*w,sum);}
    for(int j=0;j<12;j++){long long sum=0;int hi=0;for(int w=0;w<40;w++)
            if(totals[w][j]){sum+=totals[w][j];hi=w;}
        if(sum)printf("triple blocks %d traces %lld max removed per part %d\n",j,sum,hi);}
    printf("small closures %lld missed %lld\n",closures,missed_small);
    return 0;
}
