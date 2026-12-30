/* Optional nauty geng 2.9.3 PREPRUNE plugin.
   Build geng with -DPREPRUNE=denseprune -DWORDSIZE=32 and this source.
   Use geng -C -d2 -f n m:0 to test biconnected simple graphs with >= m edges.
   Parent nodes passed the same test. Check new 8 and 16 cycles
   at the sole new vertex. C4 is removed by -f. */
#include <stdint.h>
typedef uint32_t U;
static int extend(const U*g,U k,U done,int i,int d){
    U ns=g[i]&k;
    if(d==1)return (ns&done)!=0;
    while(ns){
        U t=ns&-ns;
        if(extend(g,k^t,done,__builtin_clz(t),d-1))return 1;
        ns^=t;
    }
    return 0;
}
int denseprune(U*g,int n,int maxn){
    if(n<8||n>31)return 0;
    U keep=~(0x80000000u>>(n-1));
    U ns=g[n-1];
    while(ns){
        U t=ns&-ns;ns^=t;
        if(!ns)break;
        if(extend(g,keep^t,ns,__builtin_clz(t),6))return 1;
        if(n>=16&&extend(g,keep^t,ns,__builtin_clz(t),14))return 1;
    }
    return 0;
}
