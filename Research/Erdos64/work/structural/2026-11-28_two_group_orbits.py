"""Classify small cubic quotients under arbitrary finite two-group actions.

This computes necessary patterns for a dyadic-free original graph. The
classes in the quotient are vertex orbits. Each adjacency either is a
perfect matching or consists of two-edge stars; an internal adjacency
is a perfect matching. A span of orbit classes whose selected relations
give degree two and total weight a power of two already yields a physical
dyadic cycle, regardless of identifications in the group action.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
import sys

base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'constructions'))
from fused import code_graph,dyadic


def powers(a):return a>0 and a&(a-1)==0


def feasible(adj):
    n=len(adj)
    order=[0]
    for v in order:
        for w in sorted(adj[v]):
            if w not in order:order.append(w)
    ex=[None]*n
    ex[0]=0
    def ext(k):
        if k==n:
            m=min(ex)
            z=tuple(a-m for a in ex)
            sizes=tuple(1<<a for a in z)
            extra=tuple(3-sum(max(1,sizes[w]//sizes[v]) for w in row) for v,row in enumerate(adj))
            if all(a in (0,1) for a in extra): yield z,sizes,extra
            return
        u=order[k]
        neigh=[ex[v] for v in adj[u] if ex[v] is not None]
        for a in range(max(neigh)-1,min(neigh)+2):
            ex[u]=a
            ok=True
            for v in {u}|adj[u]:
                if ex[v] is None:continue
                known=[ex[w] for w in adj[v] if ex[w] is not None]
                degree=len(adj[v])+sum(z>ex[v] for z in known)
                if degree>3 or (degree<2 and len(known)==len(adj[v])):
                    ok=False;break
            if ok:yield from ext(k+1)
        ex[u]=None
    yield from ext(1)


def viable_path(adj,sizes,extra):
    for first in range(len(adj)):
        def extend(path):
            last=path[-1]
            if len(path)>1:
                terms=[]
                for i,v in enumerate(path):
                    neighbors=path[max(0,i-1):i]+path[i+1:i+2]
                    degree=sum(max(1,sizes[w]//sizes[v]) for w in neighbors)
                    if i in (0,len(path)-1):degree+=int(degree==1 and extra[v]==1)
                    terms.append(degree)
                if all(degree==2 for degree in terms) and powers(sum(sizes[v] for v in path)):
                    return path
            for w in adj[last]:
                if w not in path:
                    win=extend(path+[w])
                    if win:return win
        ans=extend([first])
        if ans:return ans


def census(n):
    stats=Counter();exs=[]
    path=base/'constructions'/f'graph{n}c.g6'
    if n<10:src=path.read_text().splitlines() if path.exists() else ['A_'] if n==2 else []
    else:
        root='/tmp/erdos64-reviewer/tool/usr'
        proc=subprocess.Popen(['wsl.exe','-d','TheoremFactory-Checker','--','env',
            f'LD_LIBRARY_PATH={root}/lib/x86_64-linux-gnu:{root}/lib',
            f'{root}/bin/nauty-geng','-qcfD3',str(n)],stdout=subprocess.PIPE,text=True)
        src=proc.stdout
    for code in src:
        code=code.strip()
        g=code_graph(code)
        if max(map(len,g))>3 or min(map(len,g))==0:continue
        if dyadic(g):continue
        stats['Q']+=1
        for z,sz,ex in feasible(g):
            stats['fac']+=1
            if viable_path(g,sz,ex):continue
            stats['open']+=1
            if len(exs)<12:exs.append((code,z,ex))
    if n>=10:assert proc.wait()==0
    return dict(stats),exs


if __name__=='__main__':
    for s in sys.argv[1:]:
        print(s,census(int(s)),flush=True)
