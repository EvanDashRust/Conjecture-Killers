/* Normalized interval certification for even_center.md.
   gcc or clang -std=c11 -O3 -UNDEBUG even_center.c -o even_center
   ./even_center < even_center_distances.txt
   The distances need not be sorted. The table order is the enumeration order.
*/
#ifdef NDEBUG
#error Enable assertions
#endif
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum {SIZE=100,WORDS=512};
static uint64_t bits[SIZE+1][WORDS],nodes;
static int mincost[SIZE+1][SIZE+1];
static int k,m,b,r,target,dist[SIZE];

/* Subset sums of normalized gains are symmetric about w/2.
   Locate the last missing value in the lower half. */
static int width(int n,int w){
    for(int i=w>>7;i>=0;i--){
        uint64_t v=~bits[n][i];
        if(i==(w>>7))v&=~(uint64_t)0>>(63-((w>>1)&63));
        if(v)return w-2*(64*i+64-__builtin_clzll((unsigned long long)v));
    }
    return w;
}

/* n distances chosen, next distance selected among dist[0..i-1]. */
static void visit(int n,int i,int w,int odd){
    ++nodes;
    int u=width(n,w);
    if(n==r){
        if(odd)assert(u>=target);
        return;
    }
    if(u>=m-2 && u+mincost[i][r-n]>=target)return;
    for(int j=i-1;j>=r-n-1;j--){
        int g=m-dist[j],c=g&63,t=g>>6;
        const uint64_t *p=bits[n];
        uint64_t *q=bits[n+1];
        assert((w>>6)+t+1<WORDS);
        memset(q,0,(((w+g)>>6)+1)*sizeof(*q));
        for(int h=0;h<=w>>6;h++){
            q[h]|=p[h];
            q[h+t]|=p[h]<<c;
            if(c)q[h+t+1]|=p[h]>>(64-c);
        }
        visit(n+1,j,w+g,odd+(g&1));
    }
}

int main(void){
    bits[0][0]=1;
    while(scanf("%d",&k)==1){
        assert(scanf("%d%d%d",&r,&b,&target)==3);
        assert(k%2==0&&k>=6&&k<=600&&b<=SIZE&&r>=2&&r<=b);
        m=k/2;
        assert(target>=m-2);
        for(int i=0;i<b;i++){
            assert(scanf("%d",&dist[i])==1);
            assert(dist[i]>0&&dist[i]<m);
            for(int j=0;j<i;j++)assert(dist[j]!=dist[i]);
        }
        /* Least sum from t distinct gains among the first i distances. */
        for(int i=1;i<=b;i++)for(int t=1;t<=i;t++){
            int yes=m-dist[i-1]+mincost[i-1][t-1];
            mincost[i][t]=(t==i||yes<mincost[i-1][t])?yes:mincost[i-1][t];
        }
        nodes=0;
        visit(0,b,0,0);
        printf("%d %d %llu\n",k,target,(unsigned long long)nodes);
        fflush(stdout);
    }
    assert(feof(stdin));
    return 0;
}
