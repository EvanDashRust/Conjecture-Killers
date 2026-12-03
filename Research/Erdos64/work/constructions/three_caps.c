/* Evaluate cyclic triple lifts of a subcubic core, capped independently at every port. */
#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API
#endif
typedef unsigned long long U;
static U base[64],up[64],ports;
static int N,M,T,first[60],last[60],tree[60],rank,portList[40];
static int possiblePath(int a,int v,int d,int goal,U available){
    if(d==goal)return ((ports>>v)&1) && a!=v;
    for(U m=base[v]&available;m;m&=m-1){
        int w=__builtin_ctzll(m);
        if(possiblePath(a,w,d+1,goal,available^((U)1<<w)))return 1;
    }
    return 0;
}
static int cyclic(U *adj,int v,int a,int d,int target,U available){
    if(d==target)return (adj[v]>>a)&1;
    for(U m=adj[v]&available;m;m&=m-1){
        int w=__builtin_ctzll(m);
        if(cyclic(adj,w,a,d+1,target,available^((U)1<<w)))return 1;
    }
    return 0;
}
static int has(U *adj,int n,int k){
    for(int i=0;i<=n-k;++i)
        if(cyclic(adj,i,i,1,k,~(((U)2<<i)-1)))return 1;
    return 0;
}
static void link(U *adj,int a,int b){
    adj[a]|=(U)1<<b;adj[b]|=(U)1<<a;
}
API int init(int n,const int *flat,int m){
    N=n;M=m;T=rank=0;ports=0;int root[64];
    for(int i=0;i<n;++i){base[i]=0;root[i]=i;}
    for(int j=0;j<m;++j){
        int a=flat[2*j],b=flat[2*j+1];first[j]=a;last[j]=b;link(base,a,b);
        int x=a,y=b;while(root[x]!=x)x=root[x];while(root[y]!=y)y=root[y];
        if(x==y)tree[j]=rank++;else{tree[j]=-1;root[x]=y;}
    }
    for(int i=0;i<N;++i)if(__builtin_popcountll(base[i])==2){ports|=(U)1<<i;portList[T++]=i;}
    return T;
}
API int pathBarrier(int target){
    for(int k=8;k<=target;k*=2){
        int len=k/2-2;
        for(int j=0;j<T;++j){
            int a=portList[j];
            if(possiblePath(a,a,0,len,~((U)1<<a)))return k;
        }
    }
    return 0;
}
API int enumerate(int target,int *example){
    int n=3*N+T,top=1,count=0;
    if(n>63)return -1;
    for(int i=0;i<rank;++i)top*=3;
    *example=-1;
    for(int code=0;code<top;++code){
        int w=code,s[40]={0},firstNonzero=0;
        for(int j=0;j<rank;++j){s[j]=w%3;w/=3;if(!firstNonzero && s[j])firstNonzero=s[j];}
        if(firstNonzero==2)continue;
        for(int i=0;i<n;++i)up[i]=0;
        for(int j=0;j<M;++j)for(int i=0;i<3;++i)
            link(up,3*first[j]+i,3*last[j]+(i+(tree[j]<0?0:s[tree[j]]))%3);
        for(int j=0;j<T;++j)for(int i=0;i<3;++i)link(up,3*N+j,3*portList[j]+i);
        int k=4;while(k<=target && !has(up,n,k))k*=2;
        if(k>target){++count;if(*example<0)*example=code;}
    }
    return count;
}
