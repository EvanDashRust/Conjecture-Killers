/* Connected one-root cubic graph census in breadth-first discovery order.
   Compile as a shared library and call census() from the Python driver.
   Vertex 0 has prescribed degree 2; all others have degree 3. Each processed
   vertex adjoins an increasing list of older, unfilled discoveries followed
   by consecutive new vertices. Every rooted connected graph has this order,
   even when several orderings produce the same graph. */
typedef unsigned long long bits;
typedef struct {
    bits visits, assignments, complete, cuts[6], budget;
    bits adj[64];
    int degree[64], n, mask, stopped;
    int witness[128];
} Census;

static int bitindex(bits value) { return __builtin_ctzll(value); }
static int has_bad_path(Census *s, int a, int b, bits used, int depth, int maxdepth) {
    bits options = s->adj[a] & ~used;
    bits target = 1ull << b;
    if (options & target) {
        int length = depth+2;
        if ((length & (length-1)) == 0 && (s->mask & length)) {
            ++s->cuts[bitindex(length)];
            return 1;
        }
        options ^= target;
    }
    if (depth+2 >= maxdepth) return 0;
    while (options) {
        bits option = options & -options;
        options ^= option;
        if (has_bad_path(s,bitindex(option),b,used | option,depth+1,maxdepth))
            return 1;
    }
    return 0;
}
static void toggle(Census *s, int a, int b, int increment) {
    s->adj[a] ^= 1ull << b;
    s->adj[b] ^= 1ull << a;
    s->degree[a] += increment;
    s->degree[b] += increment;
}
static void vertices(Census *s, int active, int known);
static void neighbors(Census *s, int active, int known, int least, int remaining) {
    if (s->stopped) return;
    if (remaining == 0) {
        vertices(s,active+1,known);
        return;
    }
    if (known+remaining <= s->n) {
        for (int i=0;i<remaining;++i) toggle(s,active,known+i,1);
        vertices(s,active+1,known+remaining);
        for (int i=0;i<remaining;++i) toggle(s,active,known+i,-1);
    }
    int maxdepth = 0;
    for (int d=4;d<=known;d*=2) if (s->mask & d) maxdepth=d;
    for (int v=least;v<known && !s->stopped;++v) {
        if (s->degree[v]>=3 || (s->adj[active] & (1ull<<v))) continue;
        if (maxdepth && has_bad_path(s,active,v,1ull<<active,0,maxdepth)) continue;
        toggle(s,active,v,1);
        neighbors(s,active,known,v+1,remaining-1);
        toggle(s,active,v,-1);
    }
}
static void vertices(Census *s, int active, int known) {
    if (s->stopped) return;
    if (++s->visits > s->budget) { s->stopped=1; return; }
    while (active < known && s->degree[active]==(active ? 3:2)) ++active;
    if (active==known) {
        if (known==s->n) {
            ++s->complete;
            int w=0;
            for (int i=0;i<known;++i) for(int j=0;j<i;++j) if(s->adj[i]&(1ull<<j))
                s->witness[w++]=i*64+j;
        }
        return;
    }
    neighbors(s,active,known,active+1,(active ? 3:2)-s->degree[active]);
}
__declspec(dllexport) void census(Census *s) { vertices(s,0,1); }
