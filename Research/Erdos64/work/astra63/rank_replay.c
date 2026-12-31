/* Independent C11 replay of the short outer path proof.
 * Read only the generator's binary stream. No search for paths,
 * candidate heuristics, pruning assumptions or floating point logic.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
#define B 192
#define MAXOPTIONS 1800
static int p,order,lev[B],degree[B],maximum,deepest;
static unsigned char graph[B][B];
static unsigned long long total=0,tally[5];
static unsigned char buf[1048576];
static size_t head=0,tail=0;
static void bad(const char *s,int line){
    fprintf(stderr,"replay failure at %d, node %llu: %s\n",line,total,s);
    exit(1);
}
#define TEST(v) do {if(!(v))bad(#v,__LINE__);}while(0)
static int readbyte(void){
    if(head==tail){tail=fread(buf,1,sizeof(buf),stdin);head=0;}
    TEST(tail>head);
    return buf[head++];
}
static int power(int v){return v==4||v==8||v==16||v==32;}
typedef struct { int len,v[10],target; } Next;
static void edge(int a,int b,int value){
    TEST(a>=0&&a<order&&b>=0&&b<order&&a!=b);
    TEST(graph[a][b]!=value&&graph[b][a]!=value);
    graph[a][b]=graph[b][a]=(unsigned char)value;
    degree[a]+=value?1:-1;
    degree[b]+=value?1:-1;
}
static int old_path(int start,int end,unsigned char *seen){
    int length=readbyte(),last=-1;
    TEST(length>0);
    for(int i=0;i<length;i++){
        int v=readbyte();
        TEST(v<order&&!seen[v]);
        if(i==0)TEST(v==start);else TEST(graph[last][v]);
        seen[v]=1;last=v;
    }
    if(end<0)TEST(lev[last]==4);else TEST(last==end);
    return length-1;
}
static int install(Next e,int x,int route[10]){
    int old=order;
    route[0]=x;
    for(int j=1;j<=e.len;j++){
        int dest;
        if(j==e.len&&e.target<old)dest=e.target;
        else{
            TEST(order<B&&degree[order]==0);dest=order++;
            lev[dest]=e.v[j];
        }
        TEST(lev[dest]==e.v[j]);
        edge(route[j-1],dest,1);route[j]=dest;
    }
    return old;
}
static void remove_path(int old,int route[10],int len){
    for(int i=len;i>=1;i--)edge(route[i-1],route[i],0);
    for(int i=old;i<order;i++)TEST(!degree[i]);
    order=old;
}

static int meet(int x[5],int y[5]){
    int k=1;
    while(k<=4&&x[k]!=y[k])k++;
    for(int i=k;i<=4;i++)TEST(x[i]==y[i]);
    return k;
}
static int shape(int a[3][5]){
    for(int i=0;i<3;i++)for(int j=0;j<=4;j++){
        int v=a[i][j];TEST(v<order&&lev[v]==j);
        if(j)TEST(graph[a[i][j-1]][v]);
    }
    TEST(a[0][0]!=a[2][0]&&graph[a[0][0]][a[1][0]]&&graph[a[1][0]][a[2][0]]);
    return 25*meet(a[0],a[1])+5*meet(a[0],a[2])+meet(a[1],a[2]);
}
static int assigned(void){
    int a[3][5];
    for(int i=0;i<3;i++){
        a[i][0]=i;
        for(int j=1;j<=4;j++){
            int k=-1;
            for(int u=0;u<order;u++)if(graph[a[i][j-1]][u]&&lev[u]==j){
                TEST(k<0);k=u;
            }
            TEST(k>=0);a[i][j]=k;
        }
    }
    return shape(a);
}

static void verify(int depth,int base){
    TEST(depth<220);
    total++;
    if(deepest<depth)deepest=depth;
    if(maximum<order)maximum=order;
    int x=readbyte(),up=readbyte();TEST(up<2);
    TEST(x<order);
    if(up){
        TEST(!base);
        TEST(lev[x]<4);
        for(int i=0;i<order;i++)TEST(!graph[x][i]||lev[i]<=lev[x]);
    }else TEST(degree[x]<(lev[x]==4?2:3));
    if(!up&&!base)base=assigned();
    static Next tables[220][MAXOPTIONS];Next *kids=tables[depth];
    int nk=0;
    for(int y=0;y<=order;y++)if(y!=x){
        int a=lev[x],b=(y==order)?4:lev[y];
        for(int bot=(a<b?a:b);bot>=0;bot--)for(int flat=0;flat<=1;flat++){
            Next e={0};e.target=y;e.v[0]=a;
            for(int i=a-1;i>=bot;i--)e.v[++e.len]=i;
            if(flat)e.v[++e.len]=bot;
            for(int i=bot+1;i<=b;i++)e.v[++e.len]=i;
            if(!e.len||(e.len==1&&y<order&&graph[x][y]))continue;
            if(up&&(bot!=a||flat))continue;
            int code=readbyte();
            TEST(0<=code&&code<=4);
            tally[code]++;
            if(code==0){TEST(nk<MAXOPTIONS);kids[nk++]=e;}
            if(code==1||code==2){
                unsigned char seen[B]={0};
                int price=e.len;
                if(code==1){
                    TEST(y<order);
                    price+=old_path(x,y,seen);
                }else{
                    price+=old_path(x,-1,seen);
                    if(y<order)price+=old_path(y,-1,seen);
                    price+=2;
                }
                TEST(power(price));
            }
            if(code==4){
                TEST(base>0);
                int route[10],old=install(e,x,route),a[3][5];
                for(int i=0;i<3;i++)for(int j=0;j<=4;j++)a[i][j]=readbyte();
                TEST(shape(a)<base);
                remove_path(old,route,e.len);
            }
            if(code==3){
                TEST(p<5);
                int route[10],old=install(e,x,route),last=-1;
                unsigned char seen[B]={0};
                for(int i=0;i<=p;i++){
                    int w=readbyte();
                    TEST(w<order&&!seen[w]&&lev[w]==0);
                    if(i)TEST(graph[last][w]);
                    last=w;seen[w]=1;
                }
                remove_path(old,route,e.len);
            }
        }
    }
    for(int i=0;i<nk;i++){
        int route[10],old=install(kids[i],x,route);
        verify(depth+1,base);
        remove_path(old,route,kids[i].len);
    }
}
int main(int argc,char **argv){
    TEST(argc==2&&strlen(argv[1])==1);
    p=argv[1][0]-'0';TEST(p==3);
#ifdef _WIN32
    TEST(_setmode(_fileno(stdin),_O_BINARY)!=-1);
#endif
    order=p;
    for(int i=1;i<p;i++)edge(i-1,i,1);
    verify(0,0);
    TEST(head==tail&&fgetc(stdin)==EOF&&!ferror(stdin));
    TEST(total==1+tally[0]);
    printf("verified outer=%d nodes=%llu max sites=%d depth=%d\n",p,total,maximum,deepest);
    printf("children=%llu cycles=%llu marks=%llu longer=%llu earlier=%llu\n",tally[0],tally[1],tally[2],tally[3],tally[4]);
    return 0;
}
