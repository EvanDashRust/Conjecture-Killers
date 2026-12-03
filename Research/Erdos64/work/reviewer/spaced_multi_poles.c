/* Adapted from ../structural/2026-11-28_root_seed.c. The second
   degree-two vertex is chosen when it becomes active. */
/* Exhaustive catalogue of rooted cubic completions from a ring. The first
   vertex is the unique prescribed degree-two vertex. All other vertices
   have degree three. Newly discovered neighbors receive consecutive labels.
   At most one representative of currently indistinguishable open twins
   is needed for a choice of a neighbor of the active vertex. */
typedef unsigned long long bits;
typedef struct {
    bits visits, complete, budget, lengths, rootForbidden, adj[64];
    int degree[64], n, seed, triangle, stopped, secondRoot;
    int witness[128], depth[64], minDistance, ports;
} Census;

static void (*emit)(int,bits*);
__declspec(dllexport) void set_emit(void (*fn)(int,bits*)){emit=fn;}
static int idx(bits b) { return __builtin_ctzll(b); }
static int target(Census *s, int v) {
    return (v==0 || (s->triangle==2 && v==s->seed-1)) ? 2 : 3;
}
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
static void vertices(Census *s,int active,int known);
static void neighbors(Census *s,int active,int known,int low,int remaining) {
    if(s->stopped) return;
    if(!remaining){ vertices(s,active+1,known); return; }
    if(known+remaining<=s->n) {
        for(int i=0;i<remaining;++i){s->depth[known+i]=s->depth[active]+1;toggle(s,active,known+i,1);}
        vertices(s,active+1,known+remaining);
        for(int i=0;i<remaining;++i) toggle(s,active,known+i,-1);
    }
    bits valid=0;
    for(int v=low; v<known; ++v)
        if(s->degree[v]<target(s,v) && !(s->adj[active]&(1ull<<v))) valid|=1ull<<v;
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
        for(bits old=tested;old;old&=old-1) if(s->adj[v]==s->adj[idx(old)] && target(s,v)==target(s,idx(old))){duplicate=1;break;}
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
    if(s->ports>1 && s->depth[known-1]<s->minDistance && s->n-known<s->minDistance-s->depth[known-1]+s->ports-2)return;
    while(active<known && s->degree[active]==target(s,active)) ++active;
    if(active==known) {
        if(known==s->n && s->secondRoot==s->ports-1) {
            ++s->complete; if(emit) emit(known,s->adj);
            int w=0;
            for(int i=0;i<known;++i) for(int j=0;j<i;++j)
                if(s->adj[i]&(1ull<<j)) s->witness[w++]=64*i+j;
        }
        return;
    }
    if(active && s->depth[active]>=s->minDistance && s->secondRoot<s->ports-1 && s->degree[active]<=2) {
        ++s->secondRoot;
        neighbors(s,active,known,active+1,2-s->degree[active]);
        --s->secondRoot;
    }
    neighbors(s,active,known,active+1,target(s,active)-s->degree[active]);
}
__declspec(dllexport) void census(Census *s) {
    if(s->triangle==2) {
        s->secondRoot=s->seed-1;
        for(int i=1;i<s->seed;++i) toggle(s,i-1,i,1);
    } else if(s->seed>1) {
        for(int i=0;i<s->seed;++i) toggle(s,i,(i+1)%s->seed,1);
        if(s->triangle) toggle(s,1,s->seed-1,1);
    }
    vertices(s,0,s->seed);
}
