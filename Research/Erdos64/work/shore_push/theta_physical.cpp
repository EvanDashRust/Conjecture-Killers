// Independent six-rail verification by physical DFS and Cartier-Foata layers.
extern "C" int printf(const char*, ...);
extern "C" void abort();
using Bits = unsigned long long;
struct Triple {
    int v[3];
    int& operator[](int i) { return v[i]; }
    int operator[](int i) const { return v[i]; }
};
bool permute(Triple& t) {
    int i=1;
    while (i>=0 && t[i]>t[i+1]) i--;
    if (i<0) return false;
    int j=2;
    while(t[j]<t[i]) j--;
    int x=t[i]; t[i]=t[j]; t[j]=x;
    if (i==0) {x=t[1];t[1]=t[2];t[2]=x;}
    return true;
}
struct Match { int a,b; };
Bits bit(int i) { return Bits(1)<<i; }
struct Graph {
    Bits adj[64]{};
    int order = 6;
    void add(int a,int b) { adj[a] |= bit(b); adj[b] |= bit(a); }
    bool closes(int u, int target, Bits visited, int length) const {
        if (u==target) return length==3 || length==7 || length==15 || length==31;
        if (length>=31) return false;
        Bits free = adj[u] & ~visited;
        while (free) {
            int v = __builtin_ctzll(free);
            free &= free-1;
            if (closes(v,target,visited|bit(v),length+1)) return true;
        }
        return false;
    }
    bool add_test(int a,int b) {
        if (adj[a]&bit(b)) abort();
        if (closes(a,b,bit(a),0)) return true;
        add(a,b);
        return false;
    }
};
struct Boundary {
    Graph g;
    int port[6]{0,1,2,3,4,5};
    int colors = 7;
    bool rung(Match e) {
        int a=port[e.a], b=port[e.b];
        if (g.add_test(a,b)) return false;
        if (g.order+2>60) abort();
        port[e.a]=g.order++;
        port[e.b]=g.order++;
        g.add(a,port[e.a]);
        g.add(b,port[e.b]);
        colors ^= (1<<e.a)|(1<<e.b);
        return true;
    }
    bool crown(int mask) {
        int old[3],middle[3],out[3],k=0;
        for(int i=0;i<6;i++)if((mask>>i)&1)old[k++]=port[i];
        if(k!=3 || g.order+6>60) abort();
        for(int i=0;i<3;i++) middle[i]=g.order++;
        for(int i=0;i<3;i++) for(int j=0;j<3;j++) if(i!=j)
            if(g.add_test(old[i],middle[j])) return false;
        for(int i=0;i<3;i++) {out[i]=g.order++;g.add(middle[i],out[i]);}
        k=0;
        for(int i=0;i<6;i++)if((mask>>i)&1)port[i]=out[k++];
        return true;
    }
    bool small_theta(int mask){
        if(g.order+8>60)abort();
        int a=g.order++,b=g.order++;
        for(int i=0;i<6;i++)if((mask>>i)&1){
            int x=port[i],y=g.order++,z=g.order++;
            bool side=(colors>>i)&1;
            if(g.add_test(x,y) || g.add_test(side?a:b,x) || g.add_test(side?b:a,y))return false;
            g.add(y,z);port[i]=z;
        }
        return true;
    }
    bool closure(const Triple& x,const Triple& y,bool theta) const {
        Graph h = g;
        if (theta) {
            int s=h.order++,t=h.order++;
            for(int i=0;i<3;i++) {
                if(h.add_test(x[i],y[i]) || h.add_test(x[i],s) || h.add_test(y[i],t)) return true;
            }
        } else {
            for (int i=0;i<3;i++) for (int j=0;j<3;j++)
                if (i!=j && h.add_test(x[i],y[j])) return true;
        }
        return false;
    }
};
struct Job {int a,b,mask;};
long long counts[40][16][16]{};
long long complete_count=0, misses=0;
bool mates=true,small=false;
void tree(const Boundary&,int,int,int,int);
void batch(const Boundary& h,int pairs,int crowns,int thetas,int used,const Job* opt,int n,int offset) {
    for(int i=offset;i<n;i++) {
        Job e=opt[i];
        if(e.mask&used)continue;
        Boundary next=h;
        bool good=e.a==-2?next.small_theta(e.mask):(e.a==-1?next.crown(e.mask):next.rung({e.a,e.b}));
        if(!good)continue;
        int pp=pairs+(e.a>=0),cc=crowns+(e.a==-1),tt=thetas+(e.a==-2),taken=used|e.mask;
        tree(next,pp,cc,tt,taken);
        batch(next,pp,cc,tt,taken,opt,n,i+1);
    }
}
void tree(const Boundary& h,int pairs,int crowns,int thetas,int last) {
    counts[pairs][crowns][thetas]++;
    if(small){
        Triple x{},y{};int nx=0,ny=0;
        for(int i=0;i<6;i++) if((h.colors>>i)&1)x[nx++]=h.port[i];else y[ny++]=h.port[i];
        for(int a=0;a<3;a++)for(int b=a+1;b<3;b++) if(y[a]>y[b]){int z=y[a];y[a]=y[b];y[b]=z;}
        do {
            for(int theta=0;theta<=1;theta++){complete_count++;if(!h.closure(x,y,theta))misses++;}
        }while(permute(y));
    }
    Job opt[30];int n=0;
    for(int i=0;i<6;i++)for(int j=i+1;j<6;j++) {
        int mask=(1<<i)|(1<<j);
        if((mask&last) && (((h.colors>>i)^(h.colors>>j))&1))opt[n++]={i,j,mask};
    }
    for(int side=0;side<2;side++){
        int mask=h.colors^(side?63:0);
        if(mask&last)opt[n++]={-1,-1,mask};
    }
    for(int bits=1;bits<63;bits++) if(__builtin_popcount((unsigned)bits)==3 && bits!=h.colors && bits!=(h.colors^63) && (bits&last))
        opt[n++]={-2,-2,bits};
    batch(h,pairs,crowns,thetas,0,opt,n,0);
}
int main(int argc,char**argv){
    if(argc>1 && argv[1][0]=='0')mates=false;
    if(argc>2 && argv[2][0]=='1')small=true;
    Boundary h;if(mates){h.g.add(1,2);h.g.add(4,5);}
    tree(h,0,0,0,63);
    int max_sites=0,max_jobs=0;
    for(int z=0;z<16;z++)for(int j=0;j<16;j++){
        long long n=0;int hi=-1;
        for(int i=0;i<40;i++)if(counts[i][j][z]){
            n+=counts[i][j][z];hi=i;
            if(i+3*j+4*z>max_sites)max_sites=i+3*j+4*z;
            if(i+j+z>max_jobs)max_jobs=i+j+z;
        }
        if(n)printf("theta %d hexagons %d max pairs %d traces %lld\n",z,j,hi,n);
    }
    printf("max removed per part %d max jobs %d small closures %lld missed %lld\n",max_sites,max_jobs,complete_count,misses);
}
