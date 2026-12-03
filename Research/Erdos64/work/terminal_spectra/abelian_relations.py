"""Exact integral search on the C8 and length-32 rectangle obstructions."""
from collections import Counter
from functools import cache
from pathlib import Path
import json
from heawood_rectangles import configurations

HERE = Path(__file__).resolve().parent


def hnf(rows):
    a=[list(v) for v in rows if any(v)]
    r=0
    for j in range(8):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None:
            continue
        a[r],a[pivot]=a[pivot],a[r]
        for i in range(r+1,len(a)):
            while a[i][j]:
                q=a[r][j]//a[i][j]
                a[r],a[i]=a[i],[x-q*y for x,y in zip(a[r],a[i])]
        if a[r][j]<0:
            a[r]=[-x for x in a[r]]
        for i in range(r):
            q=a[i][j]//a[r][j]
            a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        r+=1
    return tuple(tuple(row) for row in a[:r])


def reduce_row(row,basis):
    out=list(row)
    for v in basis:
        j=next(i for i,x in enumerate(v) if x)
        q=out[j]//v[j]
        out=[x-q*y for x,y in zip(out,v)]
    return tuple(out)


def solve():
    data=configurations()
    vectors=data['vectors']
    small=[tuple(v) for v,c in zip(vectors,data['cycles']) if len(c)==8]
    def equations(a,b):
        return (tuple(a),tuple(b),tuple(x-y for x,y in zip(a,b)),tuple(x+y for x,y in zip(a,b)))
    pairs=sorted({(i,j) for i,j,_ in data['configurations']})
    options=[equations(vectors[i],vectors[j]) for i,j in pairs]
    stats=Counter()
    examples=[]
    nodes={}
    @cache
    def traverse(basis):
        stats['nodes']+=1
        hit=next((i for i,v in enumerate(small) if not any(reduce_row(v,basis))),None)
        if hit is not None:
            stats['forced_C8']+=1
            nodes[basis]={'zero_eight':hit}
            return
        best=None
        best_index=None
        for ix,clause in enumerate(options):
            residual={reduce_row(v,basis) for v in clause}
            if any(not any(w) for w in residual):
                continue
            next_nodes=sorted({hnf((*basis,w)) for w in residual})
            if best is None or len(next_nodes)<len(best):
                best=next_nodes
                best_index=ix
                if len(best)==1:
                    break
        if best is None:
            stats['surviving_quotients']+=1
            examples.append(basis)
            nodes[basis]={'refine':True}
        else:
            nodes[basis]=dict(pair=pairs[best_index],
                children=[hnf((*basis,v)) for v in options[best_index]])
            for node in best:
                traverse(node)
    traverse(())
    print(dict(stats), 'example',examples[:1],flush=True)
    (HERE/'abelian_relations.json').write_text(json.dumps(dict(counts=stats,examples=examples),
        separators=(',',':'))+'\n')
    order=list(nodes)
    ids={b:i for i,b in enumerate(order)}
    proof=[]
    for b in order:
        step=dict(nodes[b])
        if 'children' in step:
            step['children']=[ids[ch] for ch in step['children']]
        proof.append(dict(basis=b,**step))
    (HERE/'abelian_proof_dag.json').write_text(json.dumps(dict(root=ids[()],nodes=proof),
        separators=(',',':'))+'\n')


if __name__ == '__main__':
    solve()
