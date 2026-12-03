from itertools import combinations, combinations_with_replacement, product
from functools import reduce
from math import gcd
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'parity'))
from rung_paths import findcycle

def parts(total,n):
    if n==1:
        yield (total,);return
    for x in range(total+1):
        for tail in parts(total-x,n-1):yield (x,)+tail

def append_edge(g,u,v):
    g[u]|=1<<v;g[v]|=1<<u

def new(g):
    g.append(0);return len(g)-1

def subdivide(b,edges,subdivisions):
    g=[0]*b
    for (u,v),s in zip(edges,subdivisions):
        for _ in range(s):
            w=new(g);append_edge(g,u,w);u=w
        if g[u]>>v&1:return None
        append_edge(g,u,v)
    return g

def no_cut(g):
    full=(1<<len(g))-1
    for u in range(len(g)):
        avail=full^(1<<u); seen=todo=avail&-avail
        while todo:
            pt=todo&-todo;todo^=pt
            adj=g[pt.bit_length()-1]&avail&~seen
            seen|=adj;todo|=adj
        if seen!=avail:return False
    return True

def all_cycle_divisor(g):
    return reduce(gcd,[k for k in range(3,len(g)+1) if findcycle(g,k)])

def end_witness(g):
    for c in range(len(g)):
        marked=[i for i,nbr in enumerate(g) if nbr.bit_count()==2 and i!=c]
        for cols in product(range(2),repeat=len(marked)):
            h=list(g);a=new(h);b=new(h);leaf=new(h)
            append_edge(h,a,leaf);append_edge(h,b,leaf)
            for i,col in zip(marked,cols):append_edge(h,i,a+col)
            if not findcycle(h,4) and not findcycle(h,8):
                return c,dict(zip(marked,cols))
    return None

if __name__=='__main__':
    for b in (2,3,4):
        unique=set();bad=set()
        usable=0
        for t in range((3*b+1)//2,b+3):
            for edges in combinations_with_replacement(combinations(range(b),2),t):
                ds=[sum(v in e for e in edges) for v in range(b)]
                if min(ds)<3:continue
                for s in range(t+3,b+6):
                    for lens in parts(s,t):
                        if any(edges[i]==edges[i+1] and lens[i]>lens[i+1] for i in range(t-1)):continue
                        g=subdivide(b,edges,lens)
                        if not g or not no_cut(g) or findcycle(g,4) or findcycle(g,8):continue
                        q=all_cycle_divisor(g)
                        if q in (1,2,4):continue
                        key=(edges,lens);unique.add(key)
                        w=end_witness(g)
                        if w is not None:print('witness',b,edges,lens,w,flush=True);bad.add(key)
        print('order of kernel',b,'eligible',len(unique),'survives',len(bad),flush=True)
