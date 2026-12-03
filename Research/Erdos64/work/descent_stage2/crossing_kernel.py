"""Test exact transfer on the full crossing graph of a triangle/square-free cubic input.

Pick the first small cyclic lift of K4 in the indicated order that is nonbipartite,
has girth at least seven and no C8. Then solve its actual maximum cut. Reconstruct
the cubic weighted kernel, check the port inequality and save positive and negative
transfer witnesses. This targets the new reduction only.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations
import json
from pathlib import Path
import sys
from verify_realization import example_cycle, colorable
from weighted_series import cycles, dyadic

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'constructions'/'rotation_deps'))
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2


def get_graph():
    edge=[(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)]
    # Enumerate simple nonbacktracking base words of length <=8 only up to their
    # voltage: a lifted closing word may revisit a BASE vertex. For girth and C8
    # we first rule out all cyclically reduced words of lengths 3..6,8. This is a
    # sufficient screen. The accepted physical graph is independently rechecked.
    oriented=defaultdict(list)
    for i,(u,v) in enumerate(edge):
        oriented[u].append((v,i,1));oriented[v].append((u,i,-1))
    forms=set()
    for start in range(4):
        def rec(v,prev,first,depth,total):
            if v==start and depth in (3,4,5,6,8) and first!=prev:forms.add(total)
            if depth==8:return
            for w,i,sgn in oriented[v]:
                if w!=prev:
                    t=list(total)
                    if i>=3:t[i-3]+=sgn
                    rec(w,v,w if depth==0 else first,depth+1,tuple(t))
        rec(start,None,None,0,(0,0,0))
    for prime in (5,7,11,13,17,19,23,29,31):
        for b in range(prime):
            for c in range(prime):
                if any((x+b*y+c*z)%prime==0 for x,y,z in forms):continue
                shifts=[0,0,0,1,b,c];n=4*prime
                adj=[set() for _ in range(n)]
                for i,(u,v) in enumerate(edge):
                    for j in range(prime):
                        a=u*prime+j; k=v*prime+(j+shifts[i])%prime
                        adj[a].add(k);adj[k].add(a)
                assert not colorable(dict(enumerate(adj))) and all(len(r)==3 for r in adj)
                assert not any(example_cycle(adj,k) for k in (3,4,5,6,8))
                return adj,prime,shifts
    raise RuntimeError('bounded catalogue found no example')


def maximum(adj):
    f=WCNF();f.append([1]);edges=[]
    for u,row in enumerate(adj):
        for v in sorted(row):
            if v<=u:continue
            f.append([u+1,v+1],weight=1);f.append([-u-1,-v-1],weight=1);edges.append((u,v))
    with RC2(f,solver='cadical195') as s:
        model=s.compute();color=[x>0 for x in model[:len(adj)]];cost=s.cost
    assert cost==sum(color[u]==color[v] for u,v in edges)
    return color,cost,edges


def smooth(adj,color):
    circ=[{w for w in ns if color[w]!=color[v]} for v,ns in enumerate(adj)]
    U={v for v,ns in enumerate(circ) if len(ns)==3};M={u:next(iter(adj[u]-circ[u])) for u in range(len(adj)) if u not in U}
    assert all(len(circ[u]-U)<=1 for u in M)
    R=[]
    for v in sorted(U):
        for w in sorted(circ[v]):
            path=[v,w]
            while w not in U:
                w,=circ[w]-{path[-2]};path.append(w)
            if v<w:R.append(path)
    assert len({(p[0],p[-1]) for p in R})==len(R) and all(2<=len(p)<=4 for p in R)
    assert len(R)*2==3*len(U)
    inner=[v for p in R for v in p[1:-1]];assert set(inner)==M.keys() and len(inner)==len(set(inner))
    return R,M


def main():
    adj,prime,volts=get_graph();print('candidate size',len(adj),'voltage',prime,volts,flush=True)
    color,cost,edges=maximum(adj);R,M=smooth(adj,color);U=set(range(len(adj)))-M.keys()
    arms=Counter(len(p)-1 for p in R);mixed=sum(len(adj[v]&U) in (1,2) for v in U)
    assert arms[3]<=mixed<=2*arms[1]
    print('maximum cut monochromatic edges',cost,'cubic core order',len(U),'route counts',dict(arms),'mixed branches',mixed,flush=True)
    # The test is existential, so stop as soon as all requested types are seen.
    wanted={'miss','dyadic','long_excess'};answers={};examined=0
    for C in cycles(R):
        examined+=1;s=len(C);p=sum((list(r[:-1]) for j,r in C),[]);w=len(p)
        assert len(set(p))==w and all(y in adj[x] for x,y in zip(p,p[1:]+p[:1])) and w%2==0
        categories=[]
        if dyadic(s):categories.append('dyadic' if dyadic(w) else 'miss')
        if w>2*s:categories.append('long_excess')
        for cat in categories:answers.setdefault(cat,{'macro':s,'physical_length':w,'physical_vertices':p})
        if set(answers)==wanted or examined>=50000:break
    ans={'prime':prime,'shifts':volts,'edges':edges,'color':color,'mono':cost,'routes':R,'examples':answers,'examined':examined}
    (HERE/'crossing_kernel.json').write_text(json.dumps(ans,indent=1)+'\n')
    print('examples (macro,physical)',{k:(v['macro'],v['physical_length']) for k,v in answers.items()},'circuits examined',examined)


if __name__=='__main__':main()
