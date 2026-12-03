/* Exhaustive catalogue of rooted cubic completions from a ring. The first
   vertex is the unique prescribed degree-two vertex. All other vertices
   have degree three. Newly discovered neighbors receive consecutive labels.
   At most one representative of currently indistinguishable open twins
   is needed for a choice of a neighbor of the active vertex. */
typedef unsigned long long bits;
typedef struct {
    bits visits, complete, budget, lengths, rootForbidden, adj[64];
    int degree[64], n, seed, triangle, stopped;
    int witness[128];
} Census;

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
/* Variable-order heuristic and a necessary forward degree check. Relabeling
   two not-yet-processed vertices is undone before restoring a search branch. */
static void swaplabels(Census *s,int a,int b,int known) {
    if(a==b)return;
    bits mb=(1ull<<a)|(1ull<<b);
    for(int j=0;j<known;++j) if(((s->adj[j]>>a)^(s->adj[j]>>b))&1) s->adj[j]^=mb;
    bits t=s->adj[a];s->adj[a]=s->adj[b];s->adj[b]=t;
    int d=s->degree[a];s->degree[a]=s->degree[b];s->degree[b]=d;
}
static int mostConstrained(Census *s,int active,int known){
    bits open=0;
    for(int w=active;w<known;w++)if(s->degree[w]<3)open|=1ull<<w;
    int best=active,bestScore=100000,unused=s->n-known;
    for(bits ws=open;ws;ws&=ws-1){
        int w=idx(ws),need=3-s->degree[w];
        bits good=open & ~(s->adj[w]|(1ull<<w));
        if(s->lengths&(1ull<<4)){
            for(bits xs=s->adj[w];xs;xs&=xs-1){
                int x=idx(xs);
                for(bits ys=s->adj[x]&~(1ull<<w);ys;ys&=ys-1) good&=~s->adj[idx(ys)];
            }
        }
        int k=__builtin_popcountll(good);
        if(k+unused<need)return -1;
        int score=0;
        if(need<=unused)score++;
        if(need>=1 && need-1<=unused)score+=k;
        if(need>=2 && need-2<=unused)score+=k*(k-1)/2;
        if(need>=3 && need-3<=unused)score+=k*(k-1)*(k-2)/6;
        if(score<bestScore){bestScore=score;best=w;}
    }
    return best;
}

static void vertices(Census *s,int active,int known);
static void neighbors(Census *s,int active,int known,int low,int remaining) {
    if(s->stopped) return;
    if(!remaining){ vertices(s,active+1,known); return; }
    if(known+remaining<=s->n) {
        for(int i=0;i<remaining;++i) toggle(s,active,known+i,1);
        vertices(s,active+1,known+remaining);
        for(int i=0;i<remaining;++i) toggle(s,active,known+i,-1);
    }
    bits valid=0;
    for(int v=low; v<known; ++v)
        if(s->degree[v]<3 && !(s->adj[active]&(1ull<<v))) valid|=1ull<<v;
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
    while(active<known && s->degree[active]==(active?3:2)) ++active;
    if(active==known) {
        if(known==s->n) {
            ++s->complete;
            int w=0;
            for(int i=0;i<known;++i) for(int j=0;j<i;++j)
                if(s->adj[i]&(1ull<<j)) s->witness[w++]=64*i+j;
        }
        return;
    }
    
    int w=active ? mostConstrained(s,active,known) : active;
    if(w < 0) return;
    swaplabels(s,active,w,known);
    neighbors(s,active,known,active+1,(active?3:2)-s->degree[active]);
    swaplabels(s,active,w,known);

}
__declspec(dllexport) void census(Census *s) {
    if(s->seed>1) {
        for(int i=0;i<s->seed;++i) toggle(s,i,(i+1)%s->seed,1);
        if(s->triangle) toggle(s,1,s->seed-1,1);
    }
    vertices(s,0,s->seed);
}
