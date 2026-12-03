/* Compiled at the end of the upstream geng.c file with
   -DPREPRUNE=prune_gadgets -DWORDSIZE=32 -DMAXN=32.
   Each noninitial prefix was already tested. Only cycles through its
   newest vertex can first appear in the current prefix. */
#ifndef PORTS
#define PORTS 3
#endif
static int closes_new(graph *g, int here, setword visited,
                      setword endings, int remaining) {
    if (remaining == 1) return (g[here] & endings & ~visited) != 0;
    setword options=g[here] & ~visited;
    while (options) {
        int w=FIRSTBITNZ(options);
        options^=bit[w];
        if (closes_new(g,w,visited|bit[w],endings,remaining-1)) return 1;
    }
    return 0;
}

int prune_gadgets(graph *g,int n,int maxn) {
    int top=n-1, t=maxn-n, shortfall=0, potential=0;
    for (int u=0;u<n;++u) {
        int d=POPCOUNT(g[u]);
        if (d+t<2) return 1;
        if (d<3)shortfall+=3-d;
    }
    if (shortfall>PORTS+t*geng_maxdeg) return 1;
    if (n<8 || POPCOUNT(g[top])<2) return 0;
    setword starts=g[top];
    while (starts) {
        int a=FIRSTBITNZ(starts);
        starts^=bit[a];
        if (!starts) break;
        for (int length=8;length<=n;length*=2) {
            if (closes_new(g,a,bit[a]|bit[top],starts,length-2)) return 1;
        }
    }
    return 0;
}
