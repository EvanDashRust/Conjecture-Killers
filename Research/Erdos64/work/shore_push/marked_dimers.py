"""Test the conformal two-mate criterion on punctures of the Heawood graph."""
from collections import Counter
from itertools import combinations
from functools import cache
from pathlib import Path
import json
from odd_toggle import circuits


def test():
    m=7
    base={(i,m+(i+j)%m) for i in range(m) for j in (0,1,3)}
    counts=Counter()
    sample=None
    for deleted in combinations(sorted(base),3):
        xp=tuple(x for x,_ in deleted)
        yp=tuple(y for _,y in deleted)
        if len(set(xp))<3 or len(set(yp))<3:continue
        adj=[set() for i in range(2*m)]
        for x,y in base-set(deleted):
            adj[x].add(y);adj[y].add(x)
        @cache
        def pm(left,right):
            if not left:return int(right==0)
            b=left&-left;x=b.bit_length()-1
            return sum(pm(left^b,right^(1<<y)) for y in adj[x] if right>>y&1)
        A=(1<<m)-1; B=A<<m
        if not pm(A,B):continue
        for x0 in xp:
            for y0 in yp:
                ex=tuple(sorted(set(xp)-{x0}))
                ey=tuple(sorted(set(yp)-{y0}))
                if not pm(A^sum(1<<v for v in ex),B^sum(1<<v for v in ey)):continue
                g=[set(row) for row in adj]
                for x,y in [ex,ey]:g[x].add(y);g[y].add(x)
                es,cs=circuits(g)
                both=1<<es.index(ex)|1<<es.index(ey)
                if any(e.bit_count()==4 for e in cs):continue
                targets=[(edges,sites) for edges,sites in cs.items()
                         if edges&both==both and edges.bit_count() in (4,8)]
                nice=[e for e,s in targets if pm(A&~s,B&~s)]
                counts[bool(targets),bool(nice)]+=1
                if targets and not nice and sample is None:
                    sample=dict(deleted=deleted,xmate=ex,ymate=ey,exposed=(x0,y0),
                                edges=es,all_dyadic_mate_cycles=[e for e,_ in targets],
                                full_matchings=pm(A,B),
                                partial_matchings=pm(A^sum(1<<v for v in ex),B^sum(1<<v for v in ey)))
                    print('first obstruction',sample,flush=True)
                    return sample,counts
    return sample,counts


if __name__=='__main__':
    sample,counts=test()
    print('stopped at first obstruction or exhausted',counts)
    if sample:
        Path(__file__).with_suffix('.json').write_text(json.dumps(sample,indent=1))
