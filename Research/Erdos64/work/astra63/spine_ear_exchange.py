"""Exhaust the single-ear exchange rules on minimal topological models for width four."""
from itertools import combinations
from collections import Counter
from minimal_width_ears import models,width_ok

def run():
    count=Counter()
    for index,(n,E) in enumerate(models(True)):
        deg=[sum(u in e for e in E) for u in range(n)]
        cubic=max(deg)==3
        for e in E:
            for w in set(range(n))-set(e):
                base=[l for l in E if l!=e]
                bag=base+[(e[0],n),(e[1],n),(w,n)]
                assert any(not width_ok(n+1,[k for k in bag if k!=g]) for g in base)
                count["arm and other branch"]+=1
        for e,f in combinations(E,2):
            base=[l for l in E if l not in (e,f)]
            legs=[(e[0],n),(e[1],n),(f[0],n+1),(f[1],n+1)]
            full=base+legs+[(n,n+1)]
            if set(e)&set(f):
                v,=set(e)&set(f)
                assert all(not width_ok(n+2,[t for t in full if t!=g]) for g in legs if g[0]==v)
                count["incident arms"]+=1
                continue
            replaceable=[g for g in base if not width_ok(n+2,[t for t in full if t!=g])]
            assert replaceable
            count["disjoint arms"]+=1
            if not cubic or any(not width_ok(n+2,[t for t in full if t!=g]) for g in legs):continue
            if len({v for edge in replaceable for v in edge})==2*len(replaceable):
                assert 2*len(replaceable)==n
                assert n==8 or (n,E)==models_prism()
                count["exceptional matching on "+str(n)]+=1
    print(dict(count))
def models_prism():
    E=[(5*j+i,5*j+(i+1)%5) for i in range(5) for j in range(2)]+[(i,5+i) for i in range(5)]
    return 10,tuple(sorted(tuple(sorted(e)) for e in E))
if __name__=="__main__":
    run()
