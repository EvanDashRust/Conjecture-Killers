/* Direct simple-cycle search in a grounded threefold S3 cover of H15. */
#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API
#endif
typedef unsigned long long U;
enum { N=15, E=21, Q=3 };
static const int ends[E][2]={{0,9},{0,13},{1,10},{1,14},{2,11},{2,12},{3,7},
    {3,9},{3,11},{4,8},{4,10},{4,12},{5,6},{5,7},{5,13},{6,8},{6,14},
    {7,13},{8,14},{9,11},{10,12}};
static const int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static U adj[N*Q];
static int dest[N][N][Q];
static void setup(int word){
    int state[E]={0};
    for(int e=E-1;e>=14;--e){state[e]=word%6;word/=6;}
    for(int a=0;a<N*Q;++a)adj[a]=0;
    for(int e=0;e<E;++e)for(int i=0;i<Q;++i){
        int u=ends[e][0],v=ends[e][1],j=perm[state[e]][i];
        int a=Q*u+i,b=Q*v+j;
        adj[a]|=(U)1<<b;adj[b]|=(U)1<<a;
        dest[u][v][i]=j;dest[v][u][j]=i;
    }
}
static int visit(int v,int start,int pos,int target,U avail,int *w){
    w[pos-1]=v;
    if(pos==target)return (adj[v]>>start)&1;
    for(U row=adj[v]&avail;row;row&=row-1){
        int next=__builtin_ctzll(row);
        if(visit(next,start,pos+1,target,avail^((U)1<<next),w))return 1;
    }
    return 0;
}
API int direct(int word,int *w){
    setup(word);
    for(int target=4;target<=N*Q;target*=2)
        for(int start=0;start<=N*Q-target;++start)
            if(visit(start,start,1,target,~(((U)2<<start)-1),w))return target;
    return 0;
}
static int supports(int n,const int *base){
    for(int i=0;i<Q;++i){
        int sh=i;U used=0;
        for(int k=0;k<n;++k){
            int v=base[k],next=base[(k+1)%n];U bit=(U)1<<(Q*v+sh);
            if(used&bit)break;
            used|=bit;sh=dest[v][next][sh];
            if(k+1==n && sh==i)return 1;
        }
    }
    return 0;
}
API int witness(int word,int num,const int *size,const int *walks){
    setup(word);
    for(int i=0;i<num;++i)if(supports(size[i],walks+32*i))return i;
    return -1;
}
