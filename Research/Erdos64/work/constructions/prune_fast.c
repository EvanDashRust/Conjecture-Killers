/* Appended to upstream geng.c, see build_pruner.py for toolchain. */
#ifndef PORTS
#define PORTS 3
#endif
static setword endpoints6(graph*g,int v,setword visited,int remaining) {
    setword ns=g[v]&~visited;
    if (remaining==1)return ns;
    setword result=0;
    while (ns) {
        int w=FIRSTBITNZ(ns);ns ^= bit[w];
        result |= endpoints6(g,w,visited|bit[w],remaining-1);
    }
    return result;
}
static int extendable(graph*g,int n,int total) {
    int t=total-n,shortfall=0;
    for(int u=0;u<n;++u) {
        int d=POPCOUNT(g[u]);
        if(d+t<2)return 0;
        if(d<3)shortfall+=3-d;
    }
    return shortfall<=PORTS+t*geng_maxdeg;
}
static int reaches_target(graph *g,int v,setword seen,setword targets,int remain) {
    setword ns=g[v]&~seen;
    if(remain==1)return (ns&targets)!=0;
    while(ns) {
        int w=FIRSTBITNZ(ns);ns^=bit[w];
        if(reaches_target(g,w,seen|bit[w],targets,remain-1))return 1;
    }
    return 0;
}
int prune_gadgets(graph*g,int n,int total) {
    if(!extendable(g,n,total))return 1;
    if(n<16)return 0;
    int top=n-1;
    setword nbr=g[top];
    while(nbr) {
        int a=FIRSTBITNZ(nbr);nbr^=bit[a];
        if(nbr && reaches_target(g,a,bit[top]|bit[a],nbr,14))return 1;
    }
    return 0;
}
static void makecustom(graph*g,xword*h,int n) {
    makefgraph(g,h,n);
    if(n<7)return;
    for(int i=0;i<n;++i) {
        setword ends=endpoints6(g,i,bit[i],6);
        while(ends) {
            int j=FIRSTBITNZ(ends);ends^=bit[j];
            h[i]|=XBIT(j);
        }
    }
}
