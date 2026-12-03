"""Does two-sided vertex labeling by Fano lines force a common incidence pairing?"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import random
from fano_palette_barrier import pivots

HERE=Path(__file__).resolve().parent


def dot(p,q):
    return (p&q).bit_count()%2


def shift(q):
    return ((q<<1)&7)|(q>>2)


def main():
    sheets=4
    for seed in range(10000):
        rng=random.Random(seed)
        edges=[]
        for p in range(1,8):
            for q in range(1,8):
                layers=[i for i in range(sheets) if not dot(p,q if i<2 else shift(q))]
                perm=layers[:]
                rng.shuffle(perm)
                edges.extend(((p-1)*sheets+i,(q-1)*sheets+j) for i,j in zip(layers,perm))
        n=7*sheets
        cols=[[] for _ in range(n)]
        rows=[[] for _ in range(n)]
        for p,q in edges:
            cols[q].append(p)
            rows[p].append(q)
        if any(len(set(x)&set(y))>=2 for x,y in combinations(cols,2)):
            continue
        if len(pivots(cols))!=n-3:
            continue
        removed=[next((p,q) for p,q in edges if p//sheets==a-1 and q//sheets==b-1)
                 for a,b in ((1,2),(2,4),(4,1))]
        badcols={q for p,q in removed}
        badrows={p for p,q in removed}
        assert len(pivots([col for q,col in enumerate(cols) if q not in badcols]))==n-3
        assert len(pivots([row for p,row in enumerate(rows) if p not in badrows]))==n-3
        kept=[(p,q) for p,q in edges if (p,q) not in removed]
        flags=sorted({(1+p//sheets,1+q//sheets) for p,q in kept})
        kernel=[J for J in range(512) if all(
            sum((J>>(3*i+j))&1 for i in range(3) for j in range(3) if p>>i&1 and q>>j&1)%2==0
            for p,q in flags)]
        assert kernel==[0]
        # Concrete internal crossing C8 makes the logical scope reproducible.
        adj=[[] for _ in range(2*n)]
        for p,q in kept:
            adj[p].append(n+q)
            adj[n+q].append(p)
        def octagon(path):
            if len(path)==8:
                return path if path[0] in adj[path[-1]] else None
            for v in adj[path[-1]]:
                if v>path[0] and v not in path:
                    found=octagon(path+[v])
                    if found:
                        return found
        witness=next(c for v in range(2*n) if (c:=octagon([v])))
        result=dict(seed=seed,sheets=sheets,regular_rank=n-3,edges=kept,removed=removed,
                    flags=flags,kernel=kernel,octagon=witness)
        (HERE/'coherence_test.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
        print('seed',seed,'rank',n-3,'flags',len(flags),'kernel',kernel,'C8',witness)
        return
    raise AssertionError('No example within specified limit')


if __name__=='__main__':
    main()
