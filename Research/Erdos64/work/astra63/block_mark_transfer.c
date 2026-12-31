/* Check rooted block inequalities. Either compile separately and supply
 * graph6 records on stdin, or link with nauty geng as an output callback
 * using -DWORDSIZE=32 -DPREPRUNE=blockprune -DOUTPROC=blockout -DNAUTY_RUN.
 * Geng supports orders 3 through 31 with -Cfd2. Standalone LARGE supports
 * orders through 62 on prefiltered one-byte-order graph6 input.
 * Physical paths use ordinary edges; all masks stop at 30. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef LARGE
typedef uint64_t U;
#define B(x) (UINT64_C(0x8000000000000000)>>(x))
#define at(x) __builtin_clzll(x)
#define N 64
#else
typedef uint32_t U;
#define B(x) (0x80000000u>>(x))
#define at(x) __builtin_clz(x)
#define N 32
#endif
#define W(x) (1u<<(x))
#define pc(x) __builtin_popcountll(x)
#define F (W(2)|W(6)|W(14)|W(30))
#define T (W(1)|W(3)|W(7)|W(15))
enum { K=14, C=7, LIMIT=(1<<K)-1 };
static const int gain[K] = {1,0,0,0,0,0,0,-1,-1,-1,-1,-1,-1,-2};
static const U sym[K] = {1,6,60,114,120,16368,32736,2,12,56,240,992,32704,0};
static const U minus[C] = {6,28,120,496,32736,60,16368};

static U mask[N][N], must[N][N][31];
static U inc[N][N][K], dest[N][K], allowed[N], positions;
static U conflict[K][K];
static U *graph;
static int n,root,exc,failed;
static int picked[N];
static unsigned long long tested, cases, branches;
static void init(void){
    for(int a=0;a<K;a++)for(int b=0;b<K;b++){
        U d=0;
        for(int i=0;i<=30;i++) if(sym[a]&W(i))
            for(int j=0;i+j<=30;j++) if(sym[b]&W(j))d|=F>>(i+j);
        conflict[a][b]=d;
    }
 }
static int rootgood(U code) {
    int good=0;
    for(int i=0;i<C;i++)if((code&minus[i])==minus[i])good=1;
    for(int i=5;i<C;i++)if((code&minus[i])==minus[i])good=2;
    return good;
}
static U reach(U h,U m){
    U d=0;for(;m;m&=m-1) d|=h<<__builtin_ctz(m); return d&0x7fffffff;
}
static void walk(int start,int x,int d,U seen){
    mask[start][x]|=W(d);
    must[start][x][d]&=seen;
    if(d==30)return;
    U nb=graph[x]&~seen;
    while(nb){
        int y=at(nb);
        walk(start,y,d+1,seen|B(y));nb^=B(y);
    }
}
static void bad(int w,U profile){
    failed=1;
    fprintf(stdout,"FAIL n=%d root=%d exceptional=%d w=%d mask=%x graph",n,root,exc,w,(unsigned)profile);
    for(int i=1;i<n;i++)for(int j=0;j<i;j++)if(graph[i]&B(j))fprintf(stdout," %d-%d",i,j);
    fprintf(stdout," assignment");
    for(int i=0;i<n;i++)if(positions&B(i))fprintf(stdout," %d:%d",i,picked[i]);
    fprintf(stdout,"\n");fflush(stdout);exit(2);
}
static void search(U left,int w,U profile){
    branches++;
    if(!left){
        if(w>0 || (!exc && w+2>(int)rootgood(profile)))bad(w,profile);
        return;
    }
    int ub=w;
    int sn=K+1,i=-1;
    for(U u=left;u;u^=B(at(u))){
        int j=at(u);
        if(!allowed[j])return;
        ub+=gain[__builtin_ctz(allowed[j])];
        if(pc(allowed[j])<sn){sn=pc(allowed[j]);i=j;}
    }
    if(ub < (exc ? 1 : (int)rootgood(profile)-1))return;
    U rem=left^B(i);
    U opts=allowed[i];
    /* Earlier options have at least this score. Discard only when the
     * allowed remaining choices are supersets and the output mask is
     * no larger. */
    U done=0;
    for(U u=opts;u;u&=u-1){
        int a=__builtin_ctz(u);
        if(ub-gain[__builtin_ctz(opts)]+gain[a] < (exc ? 1 : (int)rootgood(profile)-1))break;
        int worse=0;
        U p=profile|dest[i][a];
        for(U d=done;d;d&=d-1){
            int b=__builtin_ctz(d);
            if(!exc && (dest[i][b]&~p))continue;
            U v=rem;
            while(v){
                int j=at(v);
                if(allowed[j]&inc[i][j][b]&~inc[i][j][a])break;
                v^=B(j);
            }
            if(!v){worse=1;break;}
        }
        if(worse)continue;
        done|=W(a);
        U old[N];
        picked[i]=a;
        for(U v=rem;v;v^=B(at(v))){
            int j=at(v);old[j]=allowed[j];allowed[j]&=~inc[i][j][a];
        }
        search(rem,w+gain[a],p);
        for(U v=rem;v;v^=B(at(v)))allowed[at(v)]=old[at(v)];
    }
}
static void check(void) {
    U low=0;
    for(int i=0;i<n;i++)if(pc(graph[i])==2)low|=B(i);
    memset(mask,0,sizeof(mask));memset(must,255,sizeof(must));
    for(U u=low;u;u^=B(at(u)))walk(at(u),at(u),0,B(at(u)));
    for(root=0;root<n;root++)for(exc=0;exc<2;exc++){
        positions=low&~B(root);
        for(U u=positions;u;u^=B(at(u))){
            int i=at(u);
            allowed[i]=LIMIT;
            for(int a=0;a<K;a++){
                dest[i][a]=reach(mask[i][root],sym[a]);
                if(exc && dest[i][a]&T)allowed[i]^=W(a);
            }
            for(U v=positions&~B(i);v;v^=B(at(v))){
                int j=at(v);
                U h=mask[i][j];
                if(exc)for(U w=h;w;w&=w-1){
                    int k=__builtin_ctz(w);
                    if(must[i][j][k]&B(root))h^=W(k);
                }
                for(int a=0;a<K;a++){
                    U f=0;
                    for(int b=0;b<K;b++)if(conflict[a][b]&h)f|=W(b);
                    inc[i][j][a]=f;
                }
            }
        }
        search(positions,0,0);
        cases++;
    }
    tested++;
}
static int connector(U *g,int x,U seen,U targets,int len){
    U ne=g[x]&~seen;
    if(len==1)return !!(ne&targets);
    while(ne){
        int y=at(ne);
        if(connector(g,y,seen|B(y),targets,len-1))return 1;
        ne^=B(y);
    }
    return 0;
}
int blockprune(U *g,int order,int top){
    if(top>31)exit(3);
    if(order<8)return 0;
    U ns=g[order-1];
    while(ns){
        int v=at(ns);
        ns^=B(v);
        if(!ns)break;
        U used=B(order-1)|B(v);
        if(connector(g,v,used,ns,6))return 1;
        if(order>=16 && connector(g,v,used,ns,14))return 1;
    }
    return 0;
}
static void report(void){
    if(failed)return;
    fprintf(stderr,"blocks %llu rooted tests %llu search nodes %llu passed\n",tested,cases,branches);
}
void blockout(FILE *out,U *g,int order) {
    (void)out;
    if(!tested){atexit(report);init();}
    graph=g;n=order;
    check();
}
#ifndef NAUTY_RUN
int main(void) {
    char line[500];
    while(fgets(line,sizeof(line),stdin)) {
        int order=line[0]-63;
        U g[N]={0};
        if(order<3||order>=N||order>62||strlen(line)<1+(order*(order-1)/2+5)/6)return 3;
        int k=0;
        for(int i=1;i<order;i++)for(int j=0;j<i;j++,k++){
            if((line[1+k/6]-63)&(32>>(k%6))){g[i]|=B(j);g[j]|=B(i);}
        }
        blockout(stdout,g,order);
    }
}
#endif
