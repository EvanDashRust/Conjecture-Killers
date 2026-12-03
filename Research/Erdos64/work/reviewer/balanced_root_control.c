/* Exhaustive catalogue of rooted cubic completions from a ring. The first
   vertex is the unique prescribed degree-two vertex. All other vertices
   have degree three. Newly discovered neighbors receive consecutive labels.
   At most one representative of currently indistinguishable open twins
   is needed for a choice of a neighbor of the active vertex. */
typedef unsigned long long bits;
typedef struct {
    bits visits, complete, budget, lengths, rootForbidden, adj[64];
    int degree[64], n, seed, triangle, stopped, excess;
    int witness[128];
} Census;

static void (*emit)(int,bits*);
__declspec(dllexport) void set_emit(void (*fn)(int,bits*)){emit=fn;}
static int idx(bits b) { return __builtin_ctzll(b); }
static void toggle(Census *s, int a, int b, int inc) {
    s->adj[a]^=1ull<<b; s->adj[b]^=1ull<<a;
    s->degree[a]+=inc; s->degree[b]+=inc;
}

/* Enumerate simple paths from a; a new edge to endpoint b creates a
   forbidden cycle iff this path to b is exactly one edge shorter. */
static void endpoints(Census *s, int u, bits used, int edges, int cap,
                      bits *eligible, bits lengths, bits rootForbidden) {
    bits next=s->adj[u] & ~used;
    int newLength=edges+2;
    if ((lengths >> newLength) & 1) *eligible &= ~next;
    if ((rootForbidden >> newLength) & 1) {
        if (used & 1) *eligible &= ~next;
        else *eligible &= ~(next & 1);
    }
    if (!*eligible || newLength>=cap) return;
    while (next && *eligible) {
        bits v=next&-next;
        next^=v;
        endpoints(s,idx(v),used|v,edges+1,cap,eligible,lengths,rootForbidden);
    }
}

static int can_high(Census *s, int v) {
    if (!v || (s->adj[v] & 1)) return 0;
    for (bits b=s->adj[v]; b; b&=b-1) if (s->degree[idx(b)]>3) return 0;
    return 1;
}
static int excess_used(Census *s, int known) {
    int cost=0;
    for (int v=1;v<known;++v) if (s->degree[v]>3) cost+=s->degree[v]-3;
    return cost;
}
static void vertices(Census *s,int active,int known);
static void neighbors(Census *s,int active,int known,int low,int remaining) {
    if(s->stopped) return;
    
    int target=s->degree[active]+remaining;
    int reserve=excess_used(s,known)+(target>3?target-3:0)-(s->degree[active]>3?s->degree[active]-3:0);
    if(reserve>s->excess) return;
    if(!remaining){ vertices(s,active+1,known); return; }
    if(known+remaining<=s->n) {
        for(int i=0;i<remaining;++i) toggle(s,active,known+i,1);
        vertices(s,active+1,known+remaining);
        for(int i=0;i<remaining;++i) toggle(s,active,known+i,-1);
    }
    bits valid=0;
    for(int v=low; v<known; ++v)
        if((s->degree[v]<3 || (active && target<=3 && reserve<s->excess && can_high(s,v))) && !(s->adj[active]&(1ull<<v))) valid|=1ull<<v;
    bits atMostKnown=(1ull<<(known+1))-1;
    bits lengths=s->lengths&atMostKnown, rooted=s->rootForbidden&atMostKnown;
    if(valid && (lengths|rooted)) {
        int cap=63-__builtin_clzll(lengths|rooted);
        endpoints(s,active,1ull<<active,0,cap,&valid,lengths,rooted);
    }
    bits tested=0;
    while(valid && !s->stopped) {
        bits b=valid&-valid;
        int v=idx(b);
        valid^=b;
        int duplicate=0;
        for(bits old=tested;old;old&=old-1) if(s->adj[v]==s->adj[idx(old)]){duplicate=1;break;}
        if(duplicate) continue;
        tested|=b;
        toggle(s,active,v,1);
        neighbors(s,active,known,v+1,remaining-1);
        toggle(s,active,v,-1);
    }
}
static void vertices(Census *s,int active,int known) {
    if(s->stopped) return;
    if(++s->visits > s->budget) {s->stopped=1;return;}
    
    if(active==known) {
        if(known==s->n) {
            ++s->complete; if(emit) emit(known,s->adj);
            int w=0;
            for(int i=0;i<known;++i) for(int j=0;j<i;++j)
                if(s->adj[i]&(1ull<<j)) s->witness[w++]=64*i+j;
        }
        return;
    }
    
    int deg=s->degree[active],cost=excess_used(s,known);
    if(cost>s->excess) return;
    int lower=active?3:2,upper=lower;
    if(active && can_high(s,active)) upper=(deg>3?deg:3)+s->excess-cost;
    if(deg>lower) lower=deg;
    if(upper>s->n-1) upper=s->n-1;
    for(int target=lower;target<=upper;++target)
        neighbors(s,active,known,active+1,target-deg);
}
__declspec(dllexport) void census(Census *s) {
    if(s->seed>1) {
        for(int i=0;i<s->seed;++i) toggle(s,i,(i+1)%s->seed,1);
        if(s->triangle) toggle(s,1,s->seed-1,1);
    }
    vertices(s,0,s->seed);
}
