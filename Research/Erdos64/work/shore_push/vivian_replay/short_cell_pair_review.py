"""Independent matchings, return paths, and meet-in-the-middle dyadic checks on all seam pairs."""

import json
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
from mixed_short_ports import graph6,lengths


def matches(g,ports):
    if not ports:
        yield ()
        return
    u=min(ports)
    for v in g[u]&ports:
        for rest in matches(g,ports-{u,v}):
            yield ((u,v),)+rest


def gluing(a,b,choice):
    n=a['n']
    labels=list(range(n+b['n']))
    for i,j,t in choice:
        for s in range(2):
            labels[n+b['seams'][j][s^t]]=a['seams'][i][s]
    g=[0]*len(labels)
    for cell,off in [(a,0),(b,n)]:
        for u,v in cell['edges']:
            x,y=labels[off+u],labels[off+v]
            assert x!=y
            g[x]|=1<<y
            g[y]|=1<<x
    shared={p for i,j,t in choice for p in a['seams'][i]}
    return g,shared


def ring_through(g,s,half):
    """A 2h-cycle is two internally vertex-disjoint h-paths with common ends."""
    ends={}
    todo=[(s,1<<s,0)]
    while todo:
        v,visited,d=todo.pop()
        if d==half:
            body=visited^(1<<s)^(1<<v)
            previous=ends.setdefault(v,[])
            if any(other&body==0 for other in previous):
                return True
            previous.append(body)
            continue
        choices=g[v]&~visited
        while choices:
            w=choices&-choices
            choices^=w
            todo.append((w.bit_length()-1,visited|w,d+1))
    return False


def main():
    root=Path(__file__).resolve().parents[1]
    def rows(name):
        return [json.loads(s) for s in (root/name).read_text(encoding='utf-8-sig').splitlines()]
    tiles=json.loads((root/'short_cell_tiles.json').read_text(encoding='utf-8-sig'))
    box=rows('short_corner_local_frontier.jsonl')
    print('viable level sizes',[len(r['cells']) for r in box])
    completed={}
    for layer in box:
        for word in layer['cells']:
            g=graph6(word)
            m=list(matches(g,{v for v in range(len(g)) if len(g[v])==2}))
            if m:
                completed[word]=m
    assert set(completed)=={a['word'] for a in tiles}
    for a in tiles:
        g=graph6(a['word'])
        assert {tuple(e) for e in a['edges']}=={(u,v) for u,ns in enumerate(g) for v in ns if u<v}
        assert tuple(map(tuple,a['seams'])) in completed[a['word']]
        assert len(completed[a['word']])==(2 if a['n']==6 else 1)
        for s,t in a['seams']:
            returns=lengths(g,s,t)-{1}
            if a['n']>8:
                assert 8 in returns
            if a['n']==14:
                assert 11 in returns
        mask=[sum(1<<v for v in ns) for ns in g]
        for target in [4,8,16]:
            assert not any(ring_through(mask,s,target//2) for s in range(len(g)))
    print('ten completed types, unique port matchings except the two rotations of H; single-seam return certificates passed')
    receipts=rows('short_cell_interfaces.jsonl')
    previous={(d['a'],d['b']):d for d in receipts}
    total=Counter()
    for ai,a in enumerate(tiles):
        for b in tiles[:ai+1]:
            count=Counter()
            raw=previous[a['word'],b['word']]
            m,n=len(a['seams']),len(b['seams'])
            for k in range(2,min(m,n)+1):
                for sel in combinations(range(m),k):
                    for order in permutations(range(n),k):
                        for tw in product(range(2),repeat=k):
                            choice=list(zip(sel,order,tw))
                            g,shared=gluing(a,b,choice)
                            dyadic=next((t for t in (4,8,16) if any(ring_through(g,s,t//2) for s in shared)),0)
                            if not dyadic:
                                assert b['n']==6 and a['n'] in (6,8)
                            count[str(dyadic)]+=1
            assert count==Counter(raw['count']),(a['word'],b['word'],count,raw['count'])
            total.update(count)
    print('binary half-path disjointness vs original DFS on every multi-interface:',dict(total))


if __name__=='__main__':
    main()
