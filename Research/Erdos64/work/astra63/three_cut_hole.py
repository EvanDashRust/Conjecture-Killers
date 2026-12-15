"""One uncontrolled three-edge-cut shore threaded through small cubic torsos."""
from itertools import permutations,product
from collections import Counter
from functools import cache
from three_cut_language import ATOMS,itineraries
from three_cut_independent import SPECTRA
from argparse import ArgumentParser
def menu(a,b): return ((1<<(b-a+1))-1)<<a
G=[tuple(sorted(menu(a,b) for a,b in s)) for s in SPECTRA]
COL=tuple(sorted({p for s in G for p in permutations(s)}))
LIMIT=(1<<33)-1
BAD=sum(1<<d for d in (4,8,16,32))
@cache
def add(a,b):
    ans=0
    while a:
        bit=a&-a
        ans|=b<<(bit.bit_length()-1)
        a-=bit
    return ans&LIMIT
@cache
def orient(s):return tuple(set(permutations(s)))
def dom(a,b):
    return any(all(x&y==x for x,y in zip(p,b)) for p in orient(a))
def templates():
    # Compute all torso assignments surviving WITHOUT using the exceptional child.
    nets={}
    for name,E in ATOMS.items():
        n=max(max(t) for t in E)+1
        for hole in range(1,n):
            traces=itineraries(E)
            nodes=sorted(set(range(1,n))-{hole})
            short=[(l,t) for root,l,t in traces if root is None and hole not in dict(t)]
            order=[]
            while len(order)<len(nodes):
                def score(x):
                    v=set(order+[x])
                    return sum(8**(-len(set(u for u,_ in turns)-v)) for _,turns in short)
                order.append(max((v for v in nodes if v not in order),key=score))
            group=[[] for _ in order]
            for l,t in short:group[max(order.index(u) for u,_ in t)].append((l,t))
            place={}
            def local(l,t):
                a=1<<l
                for u,k in t:
                    if u!=hole: a=add(a,place[u][k])
                return a
            def step(i):
                if i<len(order):
                    for m in COL:
                        place[order[i]]=m
                        if not any(local(l,t)&BAD for l,t in group[i]):step(i+1)
                    return
                # forbidden child lengths for internal cycles; outside rows indexed by (output,input or no use).
                ban=[0]*3; out=[[0]*4 for _ in range(3)]
                for root,l,t in traces:
                    half=local(l,t);which=dict(t).get(hole,3)
                    if root is None:
                        if which<3:
                            for d in (4,8,16,32):
                                for j in range(d+1):
                                    if half>>(d-j)&1:ban[which]|=1<<j
                    else:out[root][which]|=half
                key=tuple(ban),tuple(tuple(v) for v in out)
                nets.setdefault(key,(name,hole,tuple(sorted(place.items()))))
            step(0)
    return nets
def next_states(s,networks):
    for p in orient(s):
        for (ban,rows),example in networks.items():
            if any(x&y for x,y in zip(ban,p)):continue
            out=tuple(sorted(q[3]|add(q[0],p[0])|add(q[1],p[1])|add(q[2],p[2]) for q in rows))
            yield out,example
def run(depth):
    nets=templates();print("distinct transfer operators",len(nets),flush=True)
    current={(0,0,0)}
    for i in range(depth):
        nxt=set()
        for s in current:
            for x,_ in next_states(s,nets):
                if any(dom(p,x) for p in G[1:]):continue
                if any(dom(p,x) for p in nxt):continue
                nxt.difference_update([p for p in nxt if dom(x,p)])
                nxt.add(x)
        print("depth",i+1,"nonstandard minimum profiles",len(nxt),flush=True)
        if not nxt or nxt==current:break
        current=nxt
    for s in sorted(nxt)[:3]:print([[j for j in range(33) if x>>j&1] for x in s])
if __name__=="__main__":
    p=ArgumentParser();p.add_argument("--depth",type=int,default=16)
    run(p.parse_args().depth)
