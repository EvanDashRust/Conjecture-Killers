/* Proof search for the distance-four assertion. C11, no dependencies.
   cc -O3 check_radius_four.c -o check_radius_four
   Either run directly, or let check_radius_four.py request the complete
   binary stream of local obstructions on stdout with --trace.
   No bound, impossible state or unsaturated support is counted as closed. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

enum { N=96, LENGTH=16, DEPTH=192 };
typedef unsigned long long U;
static int minlevel=0;
static int n=0, degree[N], level[N], adj[N][N], occupied[N];
static int arm[2][LENGTH+1], arm_size[2], emit=0;
static U visited=0, forbidden[3], tests=0;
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
    if(n>=N||l<0||l>3||degree[n])stop("site storage");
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
    if(level[x]==3&&power(d+2)){
        arm_size[index]=steps+1;return 1;
    }
    if(d>=LENGTH-2||d+3-level[x]>LENGTH-2)return 0;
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
    if(d+3-level[x]+3-level[y]>LENGTH-2)return 0;
    arm[0][steps]=x;occupied[x]=1;
    int ok=0;
    if(level[x]==3&&!occupied[y]){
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
static void byte(int k){
    if(k<0||k>255||putchar(k)==EOF)stop("binary output");
}
static void send_arm(int i){
    byte(arm_size[i]);
    for(int k=0;k<arm_size[i];k++)byte(arm[i][k]);
}
static int count_choices(int x,int cap){
    int surviving=0;
    for(int y=0;y<=n&&surviving<cap;y++)if(y!=x){
        int a=level[x],b=y<n?level[y]:3;
        for(int l=imax(1,abs(a-b));l<=a+b+1-2*minlevel&&surviving<cap;l++){
            if(y<n&&l==1&&adjacent(x,y))continue;
            if(!reject(x,y,l))surviving++;
        }
    }
    return surviving;
}
static void search(int depth){
    if(depth>=DEPTH||n>=N)stop("search storage");
    if(n>largest)largest=n;
    if(depth>deepest)deepest=depth;
    visited++;

    /* Any deficient site works. Counting choices first only affects time. */
    int x=-1,best=8*N+8;
    for(int u=0;u<n;u++)if(degree[u]<(level[u]==3?2:3)){
        int k=count_choices(u,best+1);
        if(k<best||(k==best && (x<0||level[u]<level[x]))){x=u;best=k;}
        if(!k)break;
    }
    if(x<0)stop("found a support with all degrees met");
    if(emit)byte(x);
    int used=0;
    for(int y=0;y<=n;y++)if(y!=x){
        int a=level[x],b=y<n?level[y]:3;
        for(int l=imax(1,abs(a-b));l<=a+b+1-2*minlevel;l++){
            if(y<n&&l==1&&adjacent(x,y))continue;
            int why=reject(x,y,l);
            forbidden[why]++;
            if(emit){
                byte(why);
                if(why)send_arm(0);
                if(why==2&&y<n)send_arm(1);
            }
            if(why)continue;
            used++;
            int old=n, path[9];
            path[0]=x;
            for(int k=1;k<=l;k++){
                int z=(y<old&&k==l)?y:new_site(imax(a-k,b-l+k));
                join(path[k-1],z);path[k]=z;
            }
            search(depth+1);
            for(int k=l;k;k--)undo(path[k-1],path[k]);
            n=old;
        }
    }
    if(used!=best)stop("choice count");
}
int main(int argc,char **argv){
    int single_mark=0;
    if((argc==2 || argc==3) && !strcmp(argv[1],"--trace")){
        emit=1;
        if(argc==3 && !strcmp(argv[2],"mark"))single_mark=1;
        else if(argc==3){
            if(strlen(argv[2])!=1||argv[2][0]<'1'||argv[2][0]>'4')stop("eccentricity");
            minlevel=4-(argv[2][0]-'0');
        }
    }
    else if(argc!=1)stop("usage");
#ifdef _WIN32
    if(emit&&_setmode(_fileno(stdout),_O_BINARY)==-1)stop("binary mode");
#endif
    for(int a=single_mark?3:minlevel;a<=3;a++)new_site(a);
    for(int i=1;i<n;i++)join(i-1,i);
    search(0);
    if(forbidden[0]+1!=visited)stop("tree count");
    if(fflush(stdout))stop("flush");
    fprintf(emit?stderr:stdout,"nodes %llu max sites %d max depth %d\n"
            "children %llu cycle refusals %llu mark refusals %llu tests with lookahead %llu\n",
            visited,largest,deepest,forbidden[0],forbidden[1],forbidden[2],tests);
    return 0;
}
