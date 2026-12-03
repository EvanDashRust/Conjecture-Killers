/* A second forbidden-path checker. For an added edge u-v and forbidden
   cycle length q, enumerate half paths totaling q-1 from u and from v.
   A pair gives a simple path precisely when their common vertex set is
   the single endpoint at which they meet. Called by root_fast_build.py. */
static bits prefixMask[65537];
static int previousPrefix[65537], firstPrefix[64], prefixCount;

static void prefixes(Census *s, int a, bits used, int steps) {
    if (!steps) {
        ++prefixCount;
        prefixMask[prefixCount]=used;
        previousPrefix[prefixCount]=firstPrefix[a];
        firstPrefix[a]=prefixCount;
        return;
    }
    bits next=s->adj[a] & ~used;
    while(next){
        bits v=next&-next;
        next^=v;
        prefixes(s,idx(v),used|v,steps-1);
    }
}

static int matches(Census *s,int a,bits used,int steps,int needRoot) {
    if(!steps) {
        bits intersection=1ull<<a;
        for(int i=firstPrefix[a];i;i=previousPrefix[i]) {
            if((used & prefixMask[i])!=intersection)continue;
            if(!needRoot || ((used|prefixMask[i])&1))return 1;
        }
        return 0;
    }
    bits next=s->adj[a] & ~used;
    while(next) {
        bits v=next&-next;
        next^=v;
        if(matches(s,idx(v),used|v,steps-1,needRoot))return 1;
    }
    return 0;
}

static bits compatibleEndpoints(Census *s,int a,bits valid,bits lengths,bits rooted) {
    for(bits all=lengths|rooted;all && valid;all&=all-1) {
        int q=idx(all), p=q-1;
        if(q<12) {
            bits ordinary=lengths & (1ull<<q), marked=rooted & (1ull<<q);
            endpoints(s,a,1ull<<a,0,q,&valid,ordinary,marked);
            continue;
        }
        for(int i=0;i<64;++i)firstPrefix[i]=0;
        prefixCount=0;
        prefixes(s,a,1ull<<a,p/2);
        if(!prefixCount)continue;
        for(bits remain=valid;remain;remain&=remain-1) {
            bits v=remain&-remain;
            if(matches(s,idx(v),v,p-p/2,!(lengths&(1ull<<q)))) valid^=v;
        }
    }
    return valid;
}
