#include <nauty.h>

typedef unsigned long long mask64;

static void exclude_paths(const mask64 *adj, int v, mask64 used, int next_depth,
                          int maximum, mask64 forbidden, mask64 *eligible) {
    mask64 next=adj[v] & ~used;
    if ((forbidden >> next_depth)&1) *eligible &= ~next;
    if (next_depth>=maximum) return;
    while(next && *eligible){
        mask64 bit=next&-next; next ^= bit;
        exclude_paths(adj,__builtin_ctzll(bit),used|bit,next_depth+1,maximum,forbidden,eligible);
    }
}

int successors(const unsigned char *token, int cutoff, unsigned char *out) {
    int n=token[0]-63, count=0, b=0, stride=1+(n*(n+1)/2+5)/6;
    if(n>=62)return -1;
    mask64 adj[64]={0}, forbidden=0;int maximum=0;
    graph g[64]={0}, canon[64];int lab[64],ptn[64],orbits[64];
    static DEFAULTOPTIONS_GRAPH(options);
    options.getcanon=TRUE;
    statsblk stats;
    for(int j=1;j<n;++j)for(int i=0;i<j;++i,++b)if((token[1+b/6]-63)&(32>>(b%6))){
        adj[i]|=1ull<<j;adj[j]|=1ull<<i;ADDONEEDGE(g,i,j,1);
    }
    for(int p=4;p<=n+1 && p<=cutoff;p*=2){forbidden |= 1ull<<(p-2);maximum=p-2;}
    for(int i=0;i<n-1;++i){
        mask64 eligible=((1ull<<n)-1)^((1ull<<(i+1))-1);
        if(maximum)exclude_paths(adj,i,1ull<<i,1,maximum,forbidden,&eligible);
        while(eligible){
            mask64 endpoint=eligible&-eligible;int j=__builtin_ctzll(endpoint);eligible^=endpoint;
            ADDONEEDGE(g,i,n,1);ADDONEEDGE(g,j,n,1);
            densenauty(g,lab,ptn,orbits,&options,&stats,1,n+1,canon);
            unsigned char *dest=out+count*stride;dest[0]=n+1+63;
            for(int t=1;t<stride;++t)dest[t]=63;
            int k=0;
            for(int v=1;v<=n;++v)for(int u=0;u<v;++u,++k)if(ISELEMENT(canon+v,u))dest[1+k/6]+=(32>>(k%6));
            ++count;DELELEMENT(g+i,n);DELELEMENT(g+j,n);g[n]=0;
        }
    }
    return count;
}
