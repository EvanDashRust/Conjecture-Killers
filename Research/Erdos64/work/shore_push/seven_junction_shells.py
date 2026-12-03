"""Strict-order reconnections after one puncture in each of two collared donors."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
import subprocess
from tangled_patches import code_graph,nauty


def square(g):
    return any(len(g[i]&g[j])>=2 for i,j in combinations(range(len(g)),2))


def check_shell(g):
    n=len(g)
    @cache
    def paths(i,j):
        def search(v,mask):
            if v==j:
                yield mask
                return
            for w in g[v]:
                if not mask>>w&1:
                    yield from search(w,mask|(1<<w))
        return tuple(search(i,1<<i))
    @cache
    def two(u,v,x,y):
        options=set()
        for a,b in ((x,y),(y,x)):
            for p in paths(u,a):
                for q in paths(v,b):
                    if not p&q:
                        options.add(p.bit_count()+q.bit_count()-2)
        return options
    # Each donor's three tips must be distinct: a same-side fusion already
    # closes a private dyadic path of that side. Even if other tips fuse the
    # same witness works, since its strict interior avoids those tips.
    placements=[]
    for a,b in combinations(range(n),2):
        if any(p.bit_count()-1 in (0,1,4,5) for p in paths(a,b)):continue
        for s in range(n):
            if s in (a,b) or paths(a,s) or paths(b,s):continue
            mask=(1<<a)|(1<<b)|(1<<s)
            placements.append((mask,((a,b),(a,s),(b,s))))
    counts=Counter()
    for P,rows in placements:
        for Q,cols in placements:
            count=[((P>>v)&1)+((Q>>v)&1) for v in range(n)]
            if any(len(g[v])+2*count[v]<3 for v in range(n)):continue
            counts['eligible after local tests']+=1
            # Every edge of an inclusion-minimal shell has a tight end.
            if any(len(g[v])+2*count[v]>3 and len(g[w])+2*count[w]>3
                   for v in range(n) for w in g[v] if w>v):continue
            counts['edge minimal']+=1
            def witness():
                for i,(u,v) in enumerate(rows):
                    for j,(x,y) in enumerate(cols):
                        lengths=two(u,v,x,y)
                        if i==j==0:
                            if any(h<=2 for h in lengths):return 'short/short'
                        elif min(i,j)==0:
                            if lengths:return 'short/long'
                        elif any(h<=3 for h in lengths):return 'long/long'
            why=witness()
            if why is None:
                print('surviving shell',g,rows,cols,flush=True)
                return None
            counts[why]+=1
    return counts


if __name__=='__main__':
    for n in range(3,8):
        summary=Counter()
        candidates=subprocess.check_output(nauty()+['-q',str(n)]).splitlines()
        for raw in candidates:
            g=code_graph(raw.decode())
            if square(g):continue
            summary['C4-free']+=1
            row=check_shell(g)
            if row is None:raise SystemExit(1)
            summary.update(row)
        print(n,len(candidates),dict(summary),flush=True)
