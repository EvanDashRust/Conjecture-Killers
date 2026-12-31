/* Nauty 2.9.3, geng PREPRUNE and OUTPROC for the rounded comparison.
   Build with -DWORDSIZE=32 -DPREPRUNE=creditprune -DOUTPROC=reporttight.
   Only for order 3..31 with -Cf -d2.  The -f flag is needed for C4. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <assert.h>
typedef uint32_t U;
#define bit(i) (0x80000000u>>(i))
static int extend(const U *g,U k,U target,int i,int d){
    U ns=g[i]&k;
    if(d==1)return (ns&target)!=0;
    while(ns){
        U t=ns&-ns;
        if(extend(g,k^t,target,__builtin_clz(t),d-1))return 1;
        ns^=t;
    }
    return 0;
}
static int demand(const U *g,int n){
   int s=2*n;
   for(int i=0;i<n;i++)s-=(__builtin_popcount(g[i])+1)/2;
   return s;
}
int creditprune(U *g,int n,int maxn){
    if(maxn>31){fputs("too large\n",stderr);exit(3);}
    if(n==maxn && demand(g,n)>3)return 1;
    if(n<8)return 0;
    U keep=~bit(n-1);
    U ns=g[n-1];
    while(ns){
        U t=ns&-ns;ns^=t;
        if(!ns)break;
        if(extend(g,keep^t,ns,__builtin_clz(t),6))return 1;
        if(n>=16&&extend(g,keep^t,ns,__builtin_clz(t),14))return 1;
    }
    return 0;
}
static U prices[32][32];
static void dfs(const U *g,int s,int x,U done,int j){
    prices[s][x]|=1u<<j;
    U ns=g[x]&~done;
    while(ns){
       U b=ns&-ns;
       dfs(g,s,__builtin_clz(b),done|b,j+1);
       ns^=b;
    }
}
static U mask(int l,int r){return ((1u<<(r+1))-1)^((1u<<l)-1);}
static int tag(U p,int k){
    if(p&mask(0,k))return 1;
    U x=p>>k;
    for(int l=1;l<=15;l++){
        U m=mask(l,2*l);
        if((x&m)==m)return 2;
    }
    U f=(1u<<1)|mask(4,6),h=mask(3,5)|mask(9,14);
    if((x&f)==f)return 3;
    if((x&h)==h)return 4;
    return 0;
}
static void show(FILE* f,const U *g,int n,int i,int j,int k,U p){
    fprintf(f,"%d %d %d %u n=%d c=%d",i,j,k,p,n,demand(g,n));
    for(int a=1;a<n;a++)for(int b=0;b<a;b++)if(g[a]&bit(b))fprintf(f," %d-%d",a,b);
    fputc('\n',f);fflush(f);
}
static unsigned long long N=0,A[5],T[3],B=0;
static void close_report(void){
    fprintf(stderr,"credit: %llu graph records of which %llu first failures, pairs - odd %llu %llu %llu - remaining %llu short %llu full %llu first %llu second %llu\n",
          N,B,T[0],T[1],T[2],A[0],A[1],A[2],A[3],A[4]);
}
void reporttight(FILE *f,U *g,int n){
    if(!N)atexit(close_report);
    N++;
    int c=demand(g,n);
    if(c<3){B++;show(f,g,n,-1,-1,0,0);return;}
    assert(c==3);
    for(int i=1;i<n;i++){
        for(int j=0;j<n;j++)prices[i][j]=0;
        dfs(g,i,i,bit(i),0);
        for(int j=0;j<i;j++){
            int k=(__builtin_popcount(g[i])&1)+(__builtin_popcount(g[j])&1);
            U p=prices[i][j];
            int t=tag(p,k);
            assert(p);
            T[k]++;A[t]++;
            if(!t)show(f,g,n,i,j,k,p);
        }
    }
}
