/* Proof search for the outer paths at radius five. C11, no dependencies.
   cc -O3 rank_three.c -o rank_three
   Either run directly, or let verify_outer_short.py request the complete
   binary stream of local obstructions on stdout with --trace.
   No bound, impossible state or unsaturated support is counted as closed. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

enum { N=192, LENGTH=32, H=4, DEPTH=192 };
typedef unsigned long long U;
static int n=0, degree[N], level[N], adj[N][N], occupied[N];
static int arm[2][LENGTH+1], arm_size[2], emit=0;
static U visited=0, forbidden[5], tests=0;
static int largest=0, deepest=0;
static void stop(const char *x){
    fprintf(stderr,"FAIL %s, sites=%d nodes=%llu\n",x,n,visited);
    exit(1);
}
static int imax(int a,int b){return a>b?a:b;}
static int power(int x){return x>=4 && x<=LENGTH && (x&(x-1))==0;}
static int adjacent(int x,int y){
    for(int i=0;i<degree[x];i++)if(adj[x][i]==y)return 1;
    return 0;
}
static int new_site(int l){
    if(n>=N||l<0||l>H||degree[n])stop("site storage");
    level[n]=l;
    return n++;
}
static void join(int x,int y){
    if(x==y||abs(level[x]-level[y])>1||adjacent(x,y))stop("bad tested edge");
    adj[x][degree[x]++]=y;
    adj[y][degree[y]++]=x;
}
static void undo(int x,int y){
    if(!degree[x]||!degree[y]||adj[x][--degree[x]]!=y||adj[y][--degree[y]]!=x)
        stop("undo order");
}

/* d already counts the proposed new path and the edges chosen so far.
   Every witness returned uses only old vertices. */
static int old_route(int x,int y,int d,int steps){
    arm[0][steps]=x;
    if(x==y){
        if(!power(d))return 0;
        arm_size[0]=steps+1;return 1;
    }
    if(d>=LENGTH)return 0;
    occupied[x]=1;
    int ok=0;
    for(int i=0;i<degree[x]&&!ok;i++){
        int z=adj[x][i];
        if(!occupied[z])ok=old_route(z,y,d+1,steps+1);
    }
    occupied[x]=0;
    return ok;
}
static int to_mark(int x,int d,int steps,int index){
    arm[index][steps]=x;
    if(level[x]==H&&power(d+2)){
        arm_size[index]=steps+1;return 1;
    }
    if(d>=LENGTH-2||d+H-level[x]>LENGTH-2)return 0;
    occupied[x]=1;
    int ok=0;
    for(int i=0;i<degree[x]&&!ok;i++){
        int z=adj[x][i];
        if(!occupied[z])ok=to_mark(z,d+1,steps+1,index);
    }
    occupied[x]=0;
    return ok;
}
static int two_marks(int x,int y,int d,int steps){
    if(d+H-level[x]+H-level[y]>LENGTH-2)return 0;
    arm[0][steps]=x;occupied[x]=1;
    int ok=0;
    if(level[x]==H&&!occupied[y]){
        ok=to_mark(y,d,0,1);
        if(ok)arm_size[0]=steps+1;
    }
    if(!ok&&d<LENGTH-2)for(int i=0;i<degree[x]&&!ok;i++){
        int z=adj[x][i];
        if(z!=y&&!occupied[z])ok=two_marks(z,y,d+1,steps+1);
    }
    occupied[x]=0;
    return ok;
}

static int reject(int x,int y,int length){
    tests++;
    if(y==n)return to_mark(x,length,0,0)?2:0;
    if(old_route(x,y,length,0))return 1;
    return two_marks(x,y,length,0)?2:0;
}
static unsigned char buffer[1<<20];
static size_t fill=0;
static void send_buffer(void){
    if(fill&&fwrite(buffer,1,fill,stdout)!=fill)stop("binary stream");
    fill=0;
}
static void byte(int k){
    if(k<0||k>255)stop("bad output byte");
    buffer[fill++]=(unsigned char)k;
    if(fill==sizeof buffer)send_buffer();
}
static void send_arm(int i){
    byte(arm_size[i]);
    for(int k=0;k<arm_size[i];k++)byte(arm[i][k]);
}

/* Search aids. The verifier only sees explicit vertex lists. */
enum { MAXA=256 };
typedef struct { U a,b,c; } Mask;
static Mask marks[N][30][MAXA];
static unsigned char choices[N][30][MAXA][30],route[32];
static unsigned char route_to[N][10][32],route_length[N][10];
static int nm[N][30],prices[N],cp[N+1],cd[32],md[10],capture;

static inline Mask plus(Mask p,int x){
    if(x<64)p.a|=1ull<<x;
    else if(x<128)p.b|=1ull<<(x-64);else p.c|=1ull<<(x-128);
    return p;
}
static inline int seen(Mask p,int x){
    return x<64?((p.a>>x)&1):x<128?((p.b>>(x-64))&1):((p.c>>(x-128))&1);
}
static void from_mark(int x,Mask p,int d){
    p=plus(p,x);route[d]=(unsigned char)x;
    int i=nm[x][d];
    if(i<=MAXA)nm[x][d]++;
    if(i<MAXA){
        marks[x][d][i]=p;
        if(emit)memcpy(choices[x][d][i],route,d+1);
    }
    prices[x]|=1<<d;
    if(d==29)return;
    for(int j=0;j<degree[x];j++){
        int y=adj[x][j];
        if(!seen(p,y))from_mark(y,p,d+1);
    }
}
static void from_base(int x,Mask p,int d){
    p=plus(p,x);
    if(capture&&emit){
        route[d]=(unsigned char)x;
        int fresh=cd[d]&~cp[x];
        while(fresh){
            int l=__builtin_ctz((unsigned)fresh);fresh&=fresh-1;
            memcpy(route_to[x][l],route,d+1);
            route_length[x][l]=(unsigned char)(d+1);
        }
    }
    cp[x]|=cd[d];
    if(d==31)return;
    for(int j=0;j<degree[x];j++){
        int y=adj[x][j];
        if(!seen(p,y))from_base(y,p,d+1);
    }
}
static void prepare(void){
    memset(nm,0,n*sizeof nm[0]);
    memset(prices,0,n*sizeof prices[0]);
    for(int i=0;i<n;i++)if(level[i]==H)from_mark(i,(Mask){0,0},0);
}
static void output_choice(int x,int d,int j){
    byte(d+1);
    for(int k=d;k>=0;k--)byte(choices[x][d][j][k]);
}
static int blocked(int x,int y,int l){
    if(cp[y]&(1<<l)){
        if(capture&&emit){
            byte(1);int k=route_length[y][l];byte(k);
            for(int i=0;i<k;i++)byte(route_to[y][l][i]);
        }
        return 1;
    }
    int ask=md[l],overflow=0;
    if(y==n){
        int t=prices[x]&ask;
        if(!t)return 0;
        if(capture&&emit){
            byte(2);output_choice(x,__builtin_ctz((unsigned)t),0);
        }
        return 2;
    }
    while(ask){
        int total=__builtin_ctz((unsigned)ask);ask&=ask-1;
        int a=prices[x]&((1<<(total+1))-1);
        while(a){
            int d=__builtin_ctz((unsigned)a);a&=a-1;
            int e=total-d;
            int c=nm[x][d],v=nm[y][e];
            if(!v)continue;
            if(c>MAXA||v>MAXA)overflow=1;
            if(c>MAXA)c=MAXA;
            if(v>MAXA)v=MAXA;
            Mask *R=marks[x][d],*S=marks[y][e];
            for(int i=0;i<c;i++)for(int j=0;j<v;j++){
                if((R[i].a&S[j].a)||(R[i].b&S[j].b)||(R[i].c&S[j].c))continue;
                if(capture&&emit){
                    byte(2);output_choice(x,d,i);output_choice(y,e,j);
                }
                return 2;
            }
        }
    }
    if(overflow){
        int k=reject(x,y,l);
        if(k&&capture&&emit){
            byte(k);send_arm(0);if(k==2)send_arm(1);
        }
        return k;
    }
    return 0;
}

typedef struct {int y,l;} Option;
enum { LIMIT=9*(N+1) };
static int outer=3, check_next=0;
static int witness[7];
static double loss[12],age[N],fat[N];
static int longer(int x,int i){
    witness[i]=x;
    if(i==outer)return 1;
    for(int j=0;j<degree[x];j++){
        int y=adj[x][j];
        if(level[y])continue;
        int k;
        for(k=0;k<=i&&witness[k]!=y;k++){}
        if(k>i&&longer(y,i+1))return 1;
    }
    return 0;
}
static int add_path(int x,int y,int l,int path[10]){
    int old=n,a=level[x],b=y<n?level[y]:H;
    path[0]=x;
    for(int k=1;k<=l;k++){
        int z=(y<old&&k==l)?y:new_site(imax(a-k,b-l+k));
        join(path[k-1],z);
        path[k]=z;
    }
    return old;
}
static void restore(int old,int path[10],int l){
    for(int k=l;k;k--)undo(path[k-1],path[k]);
    n=old;
}

/* Exclude a strictly earlier initial three-path equality diagram.
 * Every listed occurrence consists of three ascending arms. */
typedef struct { int a[5]; } Arm;
static int first(Arm A,Arm B){
    int j=1;
    while(j<5&&A.a[j]!=B.a[j])j++;
    for(int k=j;k<5;k++)if(A.a[k]!=B.a[k])return 0;
    return j;
}
static int rank3(Arm A, Arm B, Arm C){
    int ab=first(A,B),ac=first(A,C),bc=first(B,C);
    if(!ab||!ac||!bc)return 0;
    return 25*ab+5*ac+bc;
}
static int initial_rank(void){
    Arm a[3];
    for(int i=0;i<3;i++){
        int x=i;
        a[i].a[0]=i;
        for(int q=1;q<=4;q++){
            int next=-1;
            for(int t=0;t<degree[x];t++)if(level[adj[x][t]]==q){
                if(next!=-1)stop("ambiguous initial rise");
                next=adj[x][t];
            }
            if(next<0)stop("missing initial rise");
            x=next;a[i].a[q]=x;
        }
    }
    return rank3(a[0],a[1],a[2]);
}
enum { A_MAX=16 };
static Arm routes[N][A_MAX],selected[3];
static int route_count[N];
static void rises(int v,Arm q,int depth){
    if(route_count[v]>=A_MAX)return;
    if(depth==4){routes[v][route_count[v]++]=q;return;}
    int x=q.a[depth];
    for(int j=0;j<degree[x];j++){
        int y=adj[x][j];
        if(level[y]!=depth+1)continue;
        q.a[depth+1]=y;rises(v,q,depth+1);
    }
}
static int lower(int base){
    if(!base)return 0;
    for(int i=0;i<n;i++)if(!level[i]){
        route_count[i]=0;
        Arm a={{0}};a.a[0]=i;rises(i,a,0);
    }
    for(int b=0;b<n;b++)if(!level[b]){
        for(int j=0;j<degree[b];j++){
            int a=adj[b][j];if(level[a])continue;
            for(int h=0;h<degree[b];h++){
                int c=adj[b][h];if(a==c||level[c])continue;
                for(int x=0;x<route_count[a];x++)for(int y=0;y<route_count[b];y++)for(int z=0;z<route_count[c];z++){
                    int v=rank3(routes[a][x],routes[b][y],routes[c][z]);
                    if(v>0&&v<base){
                        selected[0]=routes[a][x];selected[1]=routes[b][y];selected[2]=routes[c][z];
                        return 1;
                    }
                }
            }
        }
    }
    return 0;
}
static int structural(int x,int y,int l,int base){
    if(!base)return 0;
    int a=level[x],b=y<n?level[y]:H;
    int path[10],old=add_path(x,y,l,path),bad=0;
    if(l==a+b+1)for(int j=0;j<n&&!bad;j++)if(!level[j]&&longer(j,0))bad=3;
    if(!bad&&lower(base))bad=4;
    if(bad&&capture&&emit){
        byte(bad);
        if(bad==3)for(int i=0;i<=outer;i++)byte(witness[i]);
        if(bad==4)for(int i=0;i<3;i++)for(int j=0;j<=4;j++)byte(selected[i].a[j]);
    }
    restore(old,path,l);return bad;
}

static double choose(int x,int strict,double best,Option* options,int *size,int base){
    memset(cp,0,sizeof cp);
    from_base(x,(Mask){0,0},0);
    double total=0;
    *size=0;
    for(int y=0;y<=n;y++)if(y!=x){
        int a=level[x],b=y<n?level[y]:H;
        for(int l=imax(1,abs(a-b));l<=a+b+1;l++){
            if(strict&&l!=b-a)continue;
            if(y<n&&l==1&&adjacent(x,y))continue;
            int k=blocked(x,y,l);
            if(!k)k=structural(x,y,l,base);
            if(capture)forbidden[k]++;
            if(k)continue;
            if(capture&&emit)byte(0);
            int r=l;
            if(y==n)r+=2;
            else if(degree[y]>=(level[y]==H?2:3))r++;
            total+=loss[r]*(n<72?age[n-1-x]:fat[n-1-x]);
            if(*size>=LIMIT)stop("candidate storage");
            if(options)options[*size]=(Option){y,l};
            ++*size;
            if(!capture&&total>best+1.e-6)return total;
        }
    }
    return total;
}
static void search(int depth,int base){
    if(depth>=DEPTH||n>=N-9)stop("search storage");
    if(n>largest)largest=n;
    if(depth>deepest)deepest=depth;
    visited++;
    if(!(visited%100000)){fprintf(stderr,"outer=%d working, visited=%llu maximum=%d\n",outer,visited,largest);fflush(stderr);}
    int x=-1,strict=0;
    for(int u=0;u<n;u++)if(level[u]<H){
        int missing=1;
        for(int j=0;j<degree[u];j++)if(level[adj[u][j]]>level[u])missing=0;
        if(missing){x=u;strict=1;break;}
    }
    if(!strict&&!base)base=initial_rank();
    prepare();
    capture=0;
    double best=1.e30;
    if(!strict)for(int u=0;u<n;u++)if(degree[u]<(level[u]==H?2:3)){
        int count=0;
        double a=choose(u,0,best,NULL,&count,base);
        if(a<best-1.e-6||(a<=best+1.e-6&&x>=0&&level[u]<level[x])){
            best=a;x=u;
        }
        if(!count)break;
    }
    if(x<0)stop("all degrees met");
    capture=1;
    if(emit){byte(x);byte(strict);}
    Option z[LIMIT];int c=0;
    choose(x,strict,1.e30,z,&c,base);
    capture=0;
    for(int i=0;i<c;i++){
        int path[10];
        int old=add_path(x,z[i].y,z[i].l,path);
        search(depth+1,base);
        restore(old,path,z[i].l);
    }
}
int main(int argc,char**argv){
    int at=1;
    if(argc>at&&!strcmp(argv[at],"--trace")){emit=1;at++;}
    if(argc>at)outer=atoi(argv[at++]);
    if(outer!=3||at!=argc)stop("need outer length 3");
    check_next=outer<5;
#ifdef _WIN32
    if(emit&&_setmode(_fileno(stdout),_O_BINARY)==-1)stop("binary mode");
#endif
    for(int d=0;d<=31;d++)for(int l=1;l<10;l++){
        if(power(d+l))cd[d]|=1<<l;
        if(power(d+l+2))md[l]|=1<<d;
    }
    loss[0]=1;
    for(int i=1;i<12;i++)loss[i]=1.35*loss[i-1];
    age[0]=1;
    for(int i=1;i<N;i++)age[i]=(outer>=5?1.0:1.08)*age[i-1];
    fat[0]=1;
    for(int i=1;i<N;i++)fat[i]=1.15*fat[i-1];
    for(int i=0;i<outer;i++)new_site(0);
    for(int i=1;i<outer;i++)join(i-1,i);
    search(0,0);
    if(forbidden[0]+1!=visited)stop("tree count");
    send_buffer();if(fflush(stdout))stop("flush");
    fprintf(emit?stderr:stdout,"outer %d nodes %llu max sites %d max depth %d\n"
        "children %llu cycle refusals %llu mark refusals %llu longer path refusals %llu earlier patterns %llu\n",
        outer,visited,largest,deepest,forbidden[0],forbidden[1],forbidden[2],forbidden[3],forbidden[4]);
    return 0;
}
