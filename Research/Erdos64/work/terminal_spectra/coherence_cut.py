"""Verify the two-edge cuts and local dyadic witness in the actual calibration shore."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def main():
    data=json.loads((HERE/'coherence_test.json').read_text())
    restored=sorted(tuple(e) for e in data['edges']+data['removed'])
    edgevol={(p,q+28):pow(2,i,373) for i,(p,q) in enumerate(restored)}
    remaining=[(p,q+28) for p,q in data['edges']]
    G=[[] for _ in range(56)]
    for u,v in remaining:
        G[u].append((v,edgevol[u,v]))
        G[v].append((u,-edgevol[u,v]))
    hist=Counter()
    for k in range(3):
        for F in combinations(remaining,k):
            cut=set(F)
            used=set()
            sizes=[]
            for root in range(56):
                if root in used:
                    continue
                pot={root:0}
                todo=[root]
                nonzero=False
                for v in todo:
                    for w,z in G[v]:
                        if tuple(sorted((v,w))) in cut:
                            continue
                        x=(pot[v]+z)%373
                        if w in pot:
                            nonzero |= (x!=pot[w])
                        else:
                            pot[w]=x
                            todo.append(w)
                assert len(pot)==1 or nonzero
                sizes.append(len(pot))
                used.update(pot)
            hist[k,tuple(sorted(sizes))]+=1
    a=[0,40,9,37,27,48]
    b=[1,33,17,53,8,41]
    stem=[37,13,33]
    assert not set(a)&set(b) and stem[1] not in a+b
    def voltage(c):
        return sum(next(z for w,z in G[u] if w==v) for u,v in zip(c,c[1:]+c[:1]))%373
    assert all(any(w==v for w,z in G[u]) for u,v in zip(stem,stem[1:]))
    x,y=voltage(a),voltage(b)
    assert x and y and (x-y)%373 and (x+y)%373
    out=dict(cuts={str(k):v for k,v in hist.items()},hexagons=[a,b],stem=stem,voltages=[x,y])
    (HERE/'coherence_cut.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out)


if __name__=='__main__':
    main()
