"""Check the physical reciprocal decompositions and arc statistics in a fixed donor."""

from collections import Counter
import json
from pathlib import Path
import sys


def pairs(neighbors, chosen):
    return {w for v in chosen for w in neighbors[v]}


def inspect(file):
    d = json.loads(file.read_text())
    cols, xl, yl = d['cols'], d['xlabels'], d['ylabels']
    rows = [[] for _ in yl]
    for x, ys in enumerate(cols):
        for y in ys:
            rows[y].append(x)
    size = len(cols)
    nb = [[size+y for y in ys] for ys in cols] + rows
    groups = [0 if lab in (1, 2) else 1 if lab in (5, 6) else
              2 if lab in (4, 7) else 3 for lab in xl+yl]
    A, B, C = [{v for v,g in enumerate(groups) if g==i} for i in range(3)]
    anchors = {}
    for i,x in enumerate(sorted(v for v in A if v<size)):
        y, = A.intersection(nb[x])
        anchors[x] = anchors[y] = i
    K = len(anchors)//2
    summary = {}
    for title, group, rem in [('AC', C,3), ('AB',B,1)]:
        pool = A|group
        adj = {v:pool.intersection(nb[v]) for v in pool}
        marks = set()
        for v, w in adj.items():
            if len(w)==1 or (len(w)==2 and len({groups[x] for x in w})==1):
                marks.add(v)
        assert len(marks)==4
        used = set()
        paths = []
        for u in marks:
            for v in adj[u]:
                if frozenset((u,v)) in used:
                    continue
                length, p, q = 0,u,v
                while True:
                    used.add(frozenset((p,q))); length += 1
                    if q in marks: break
                    w, = adj[q]-{p};p,q=q,w
                assert length%4==rem and (u<size)!=(q<size)
                paths.append(length)
        assert len(paths)==(3 if title=='AC' else 4)
        residual = {v for v in pool if adj[v] and all(frozenset((v,z)) not in used for z in adj[v])}
        rings=[]
        while residual:
            start=residual.pop();p=start;q=next(iter(adj[start]));length=1
            while q!=start:
                residual.remove(q);w,=adj[q]-{p};p,q=q,w;length+=1
            assert length%4==0
            rings.append(length)
        summary[title] = (sorted(paths),sorted(rings))
    eligible = {v for v in B|C if len(A.intersection(nb[v]))==1}
    mid_anchor = {v:anchors[next(iter(A.intersection(nb[v])))] for v in eligible}
    arcs = [(mid_anchor[y],mid_anchor[x]) for y in eligible if y>=size for x in nb[y] if x in eligible]
    marked = {v for v in B if len(B.intersection(nb[v]))==2}
    t = sum(len(marked.intersection(nb[v])) for v in marked if v<size)
    assert len(arcs)==4*K-11+t
    for left in [set(range(size)),set(range(size,2*size))]:
        middles = (A | eligible) & left
        branches = eligible-left
        links = [tuple(branches.intersection(nb[m])) for m in middles if len(branches.intersection(nb[m]))==2]
        assert all({groups[a],groups[b]}=={1,2} for a,b in links)
        d0=sum(not branches.intersection(nb[m]) for m in eligible&left)
        d1=sum(len(branches.intersection(nb[m]))==1 for m in eligible&left)
        assert 2*d0+d1==7-t and 3*len(branches)-2*len(links)==2+2*(d0+d1)
    print(file.name,'K',K,summary,'arcs',len(arcs),'t',t,
          'parallel pairs',sum(k*(k-1)//2 for k in Counter(arcs).values()))


if __name__=='__main__':
    for name in sys.argv[1:]:
        inspect(Path(name))
