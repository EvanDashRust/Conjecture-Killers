/* Exhaustive arithmetic for uniform_odd_factors.md, section 4.
   Build with any C11 compiler, assertions enabled.
   Read odd_factor_distances.txt on standard input.
   Every row is k, r, alphabet size, then the distinct distances in order.
   Only the last r distinct distances are needed for k at least 71.
*/
#ifdef NDEBUG
#error Enable assertions
#endif
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { LIMIT=64, ALPHABET=32, WORDS=LIMIT*240/64+4 };
static uint64_t bits[LIMIT+1][WORDS];
static int k,r,b,d[ALPHABET],q,full_blocks,extra,budget;
static int lower_delta[ALPHABET+1][LIMIT+1][ALPHABET+1];
static int spoiled, all_sufficient;
static uint64_t nodes;

/* Is the inclusive interval [lo,hi] entirely in S? */
static int has(int j,int lo,int hi) {
    const uint64_t *p=bits[j];
    int l=lo>>6,m=hi>>6;
    uint64_t left=~(uint64_t)0<<(lo&63),right=~(uint64_t)0>>(63-(hi&63));
    if(l==m)return !(~p[l]&left&right);
    if(~p[l]&left)return 0;
    for(int t=l+1;t<m;t++)if(~p[t])return 0;
    return !(~p[m]&right);
}

/* Test (1), using symmetry of the subset sums. */
static int sufficient(int j,int w,int low,int c) {
    int bound=w-low-(k-1)/2+1-c;
    if(bound<0||w<k-3)return 0;
    int a=bound/3;
    if(2*a>w-k+3)a=(w-k+3)/2;
    return has(j,a,w/2);
}

static int includes(int j,int w,int value) {
    return value>=0&&value<=w&&(bits[j][value/64]>>(value%64)&1);
}

/* The pivot may take either of its prices at a given distance. */
static int misses_at_some_pivot(int j,int w,int low) {
    for(int e=1;e<=(k-1)/2;e++) {
        int miss=1;
        for(int power=4;power<=low+w+k;power*=2) {
            if(includes(j,w,power-low-e-1)||includes(j,w,power-low-(k-e)-1)){
                miss=0;break;
            }
        }
        if(miss)return 1;
    }
    return 0;
}

/* Add an odd gain g, using a fresh bit set at depth j+1. */
static void add(int j,int w,int g) {
    const uint64_t *p=bits[j];
    uint64_t *dest=bits[j+1];
    int last=w>>6,a=g>>6,c=g&63;
    assert(c!=0 && last+a+1<WORDS && j<LIMIT);
    memset(dest,0,(((w+g)>>6)+1)*sizeof(*dest));
    for(int i=0;i<=last;i++){
        dest[i]|=p[i];
        dest[i+a]|=p[i]<<c;
        dest[i+a+1]|=p[i]>>(64-c);
    }
}

/* Enumerate all multiplicities for the largest unused distance.
   j is current size, F the remaining number of distinct letters allowed
   full_blocks+1 times, i the number of distances still to process. */
static void visit(int i,int j,int F,int w,int low) {
    if(spoiled)return;
    ++nodes;
    if(q-j>i*full_blocks+(i<F?i:F))return;
    if(j==q) {
        if(sufficient(j,w,low,budget))return;
        all_sufficient=0;
        if(misses_at_some_pivot(j,w,low))spoiled=1;
        return;
    }
    assert(i>0);
    /* Early positive certificate for all leaves still below this node. */
    if(j&&sufficient(j,w,low,budget-lower_delta[i][q-j][F]))return;
    int a=d[i-1],g=k-2*a;
    int cap=full_blocks+(F>0);
    if(cap>q-j)cap=q-j;
    for(int u=0;u<cap;u++)add(j+u,w+u*g,g);
    /* Descending order keeps all shorter prefixes intact. */
    for(int u=cap;u>=0&&!spoiled;u--)
        visit(i-1,j+u,F-(u>full_blocks),w+u*g,low+(a+1)*u);
}

static void check_row(void){
    int delta=0;
    budget=0;
    for(int i=b-1;i>=b-r;--i){
        int x=k-1-3*d[i];
        delta+=x;
        if(x<0)budget-=x;
    }
    assert(delta>=0);
    if(k>=71)assert(budget==0);
    nodes=0;
    int lost=0;
    printf("%d %d %d ",k,b,r);
    if(k>=71)printf("distinct");
    else printf("spoiled");
    for(q=(k>=71?r:2);q<=LIMIT;q++) {
        full_blocks=q/r;
        extra=q%r;
        /* Fill from largest distances for the least possible extra delta. */
        for(int i=1;i<=b;i++)for(int F=0;F<=extra;F++){
            int sum=0,step=0;
            for(int t=i;t>=1&&step<q;t--){
                int cap=full_blocks+(t>i-F);
                for(int z=0;z<cap&&step<q;z++)
                    lower_delta[i][++step][F]=sum+=k-1-3*d[t-1];
            }
        }
        all_sufficient=1;
        spoiled=0;
        visit(b,0,extra,0,0);
        if(k>=71)assert(all_sufficient && q==r);
        if(spoiled){printf(" %d",q);++lost;}
        if(all_sufficient)break;
    }
    assert(q<=LIMIT);
    /* For the direct test, pessimistically allow all q from 2 to r-1. */
    if(k>=71)lost=r-2;
    assert(lost<2*(b-r+1));
    printf(" | sufficient %d blocked-at-most %d exits %d nodes %llu\n",
           q,lost,2*(b-r+1),(unsigned long long)nodes);
}

int main(void){
    bits[0][0]=1;
    for(int target=23;target<=239;target+=2){
        assert(scanf("%d%d%d",&k,&r,&b)==3);
        assert(k==target&&r>=2&&r<=b&&b<=ALPHABET);
        for(int i=0;i<b;i++){
            assert(scanf("%d",&d[i])==1);
            assert(d[i]>0&&2*d[i]<k&&(!i||d[i-1]<d[i]));
        }
        check_row();
    }
    assert(scanf("%d",&k)==EOF);
    puts("109 rows passed");
    return 0;
}
