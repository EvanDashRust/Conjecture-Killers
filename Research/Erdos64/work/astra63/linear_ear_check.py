"""Explicit endpoint search for linear_ear_signatures.md. Standard library.
P has vertices 0 through m. Every forward ear has p private edges, internal
vertices disjoint. Simple path DFS uses their weighted suppressions exactly.
"""
from itertools import product
from math import gcd, factorial
import argparse

def savings(m, arcs):
    adj=[[] for _ in range(m+1)]
    for x,y,p in arcs+[(i,i+1,1) for i in range(m)]:
        adj[x].append((y,p))
        adj[y].append((x,p))
    out=set()
    def dfs(x,seen,c):
        if x==m:
            out.add(m-c)
            return
        for y,p in adj[x]:
            if not seen>>y&1:
                dfs(y,seen|1<<y,c+p)
    dfs(0,1,0)
    return out

def check(m,p):
    total=valid=0
    best=[(0,1,())]*4
    for targets in product(*[[-1]+list(range(i+p+1,m+1)) for i in range(m-p)]):
        total+=1
        arcs=[(i,j,p) for i,j in enumerate(targets) if j>0]
        e=len(arcs)
        if not e:
            continue
        K=savings(m,arcs)
        if min(K)<0:
            continue
        valid+=1
        twice={x+y for x in K for y in K}
        trip={x+y for x in twice for y in K}
        g=gcd(*K)
        costs=[len(K)-1,len(twice)-1,len(trip)-1,max(K)//g]
        assert e<=4096*costs[2] and e<=512*costs[3]
        for c in range(m):
            cross=[(x,y) for x,y,_ in arcs if x<=c<y]
            a=set()
            b=set()
            while cross:
                r=max(y for x,y in cross)
                t=max(i for i,(_,y) in enumerate(cross) if y==r)
                for x,y in cross[:t+1]:
                    if y==r:
                        v=y-x-p
                        assert v in K and v not in a
                        a.add(v)
                    else:
                        v=2*(r-x)-4*p
                        assert v in trip and v not in b
                        b.add(v)
                cross=cross[t+1:]
        for i,value in enumerate(costs):
            if e*best[i][1]>best[i][0]*value:
                best[i]=e,value,(arcs,sorted(K))
    assert total==factorial(m-p+1)
    print("m",m,"p",p,"families incl empty",total,"valid nonempty",valid,
          "max ratios for K 2K 3K normalized-width",
          [f"{a}/{b}" for a,b,_ in best])
    if valid:
        print("worst single-menu example",best[0][-1])

def nested(r):
    m=4*r+3
    arcs=[(2*i,4*r-2*i+3,4*(r-i)+2) for i in range(r)]
    assert savings(m,arcs)=={0,1}
    adj=[[] for _ in range(m+1)]
    for x,y,p in arcs+[(i,i+1,1) for i in range(m)]:
        adj[x].append((y,p))
        adj[y].append((x,p))
    lengths=set()
    for start in range(m):
        def dfs(x,seen,c):
            for y,p in adj[x]:
                if y==start and seen.bit_count()>=3:
                    lengths.add(c+p)
                if y>start and not seen>>y&1:
                    dfs(y,seen|1<<y,c+p)
        dfs(start,1<<start,0)
    expected={2*p+1 for _,_,p in arcs}|{2*p for _,_,p in arcs[:-1]}
    assert lengths==expected and all(v&(v-1) for v in lengths)
    print("nested",r,"K=[0,1]","cycle lengths",sorted(lengths))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--m",type=int,default=8)
    a=parser.parse_args()
    for p in range(1,a.m):
        check(a.m,p)
    for r in (2,5,10):
        nested(r)
