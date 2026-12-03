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
long long counts[40]{};
long long completions=0, misses=0;
bool with_mates=true,small_cores=true;
void tree(const Boundary& h,int depth,int last);
void consider(const Boundary& h,int depth,int used,const Match* potential,int count,int offset){
    for(int i=offset;i<count;i++) {
        Match e = potential[i];
        int mask=(1<<e.a)|(1<<e.b);
        if (mask&used) continue;
        Boundary next = h;
        if (!next.rung(e)) continue;
        tree(next,depth+1,used|mask);
        consider(next,depth+1,used|mask,potential,count,i+1);
    }
}
void tree(const Boundary& h,int depth,int last) {
    counts[depth]++;
    if(small_cores) {
        Triple x{},y{};
        int n=0,m=0;
        for(int i=0;i<6;i++)
            if((h.colors>>i)&1) x[n++]=h.port[i];
            else y[m++]=h.port[i];
        for(int a=0;a<3;a++) for(int b=a+1;b<3;b++) if(y[a]>y[b]) {int t=y[a];y[a]=y[b];y[b]=t;}
        do {
            for(int theta=0;theta<=1;theta++) {
                completions++;
                if (!h.closure(x,y,theta)) misses++;
            }
        } while(permute(y));
    }
    Match all[9]; int size=0;
    for(int u=0;u<6;u++) for(int v=u+1;v<6;v++) {
        int mask=(1<<u)|(1<<v);
        if ((mask&last) && (((h.colors>>u)^(h.colors>>v))&1)) all[size++]={u,v};
    }
    consider(h,depth,0,all,size,0);
}
int main(int argc,char** argv) {
    if(argc>1 && argv[1][0]=='0') { with_mates=false; small_cores=false; }
    Boundary h;
    if(with_mates) {h.g.add(1,2);h.g.add(4,5);}
    tree(h,0,63);
    for(int i=0;i<40;i++) if(counts[i]) printf("%d %lld\n",i,counts[i]);
    printf("completions %lld missed %lld\n",completions,misses);
}
