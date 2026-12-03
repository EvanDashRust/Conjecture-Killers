"""Cubic subdivisions selected simultaneously from the two active layers."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent


def components(adj):
    left = set(adj)
    while left:
        start = min(left)
        left.remove(start)
        part = [start]
        for u in part:
            for v in adj[u]:
                if v in left:
                    left.remove(v)
                    part.append(v)
        yield part


def rim_data(d):
    cols = d["cols"]
    m = len(cols)
    X = {x for x, a in enumerate(d["xlabels"]) if a in (1, 2, 5, 6)}
    Y = {m+y for y, a in enumerate(d["ylabels"]) if a in (1, 2, 5, 6)}
    adj = {u: set() for u in range(2*m)}
    for x, ys in enumerate(cols):
        for y in ys:
            adj[x].add(m+y)
            adj[m+y].add(x)
    for u in (0,m):
        adj[u].add(u+1)
        adj[u+1].add(u)
    active = X | Y
    rims = []
    for part in components({u: adj[u] & active for u in active}):
        ring = [min(part)]
        while len(ring) < len(part):
            ring.append(min((adj[ring[-1]] & active) - set(ring)))
        assert ring[-1] in adj[ring[0]] and ring[0] in X
        rims.append(ring)
    def chords(side):
        D = {}
        for u in side:
            mid, = adj[u] - active
            if mid in (0,1,m,m+1):
                first = m if mid >= m else 0
                partner = 2*first + 1 - mid
                z, = (adj[partner] & side)
                D[u] = [u,mid,partner,z]
            else:
                z, = (adj[mid] & side)-{u}
                D[u] = [u,mid,z]
        assert all(D[p[-1]]==p[::-1] for p in D.values())
        return D
    return rims, chords(X), chords(Y), adj


def coloring(adj):
    color = {}
    for part in components(adj):
        color[part[0]] = 0
        for u in part:
            for v in adj[u]:
                if v in color and color[v] == color[u]:
                    return None
                color[v] = 1-color[u]
    return color


def base(rims, bits, cx, cy):
    vertical, other = {}, {}
    for ring, bit in zip(rims, bits):
        for i in range(0,len(ring),2):
            vertical[ring[i]] = ring[(i+1-2*bit)%len(ring)]
            other[ring[i]] = ring[(i-1+2*bit)%len(ring)]
    rev = {y:x for x,y in vertical.items()}
    perm = {x:rev[y] for x,y in other.items()}
    match = [[cx[x][-1],rev[cy[y][-1]]] for x,y in sorted(vertical.items())]
    union = dict(zip(sorted(vertical),match))
    return vertical, perm, list(components(union))


def routes(vertical, perm, cx, cy, phase):
    paths = []
    for x, z in perm.items():
        path = ([vertical[x]] if phase[x] else []) + [x,vertical[z]] + ([] if phase[z] else [z])
        paths.append((x,z,path))
    rev = {y:x for x,y in vertical.items()}
    for x,y in vertical.items():
        path = cy[y] if phase[x] else cx[x]
        z = rev[path[-1]] if phase[x] else path[-1]
        if x<z:
            paths.append((x,z,path))
    return paths


def audit(d):
    rims, cx, cy, physical = rim_data(d)
    profiles = Counter()
    detail = []
    for bits in product(range(2),repeat=len(rims)):
        vertical, perm, parts = base(rims,bits,cx,cy)
        record = dict(vertical=list(bits),components=sorted(map(len,parts)), phases=0,
                      ordinary_small_boundaries=[])
        for word in range(1,(1<<len(parts))-1):
            phase = {x:(word>>i)&1 for i,part in enumerate(parts) for x in part}
            links = routes(vertical,perm,cx,cy,phase)
            branches = {vertical[x] if phase[x] else x for x in vertical}
            interiors = [u for _,_,p in links for u in p[1:-1]]
            assert len(interiors)==len(set(interiors)) and branches.isdisjoint(interiors)
            assert all(v in physical[u] for _,_,p in links for u,v in zip(p,p[1:]))
            assert all(p[0]==(vertical[x] if phase[x] else x) and
                       p[-1]==(vertical[z] if phase[z] else z) for x,z,p in links)
            boundary = [(x,z,len(p)-1) for x,z,p in links if phase[x]!=phase[z]]
            assert sum(w-2 for _,_,w in boundary)==0
            long = sum(len(p)==4 for x,z,p in links if phase[x]==phase[z])
            simple = len({tuple(sorted([x,z])) for x,z,p in links})==len(links)
            assert all(x!=z for x,z,p in links)
            record["phases"]+=1
            profiles[(len(boundary),long,simple)]+=1
            if long or not simple or len(boundary)>4:
                continue
            same = {x:set() for x in phase}
            for x,z,_ in links:
                if phase[x]==phase[z]:
                    same[x].add(z)
                    same[z].add(x)
            col = coloring(same)
            parity = None
            if col is not None:
                # Components can be flipped independently. Test all assignments
                # to the boundary endpoints' components.
                com = {v:i for i,part in enumerate(components(same)) for v in part}
                ids = sorted({com[x] for x,z,w in boundary}|{com[z] for x,z,w in boundary})
                for flips in product(range(2),repeat=len(ids)):
                    f = dict(zip(ids,flips))
                    signs = [(w,col[x]^col[z]^f[com[x]]^f[com[z]]) for x,z,w in boundary]
                    if len(boundary)<4 or len(set(signs))==4:
                        parity = True
                        break
            record["ordinary_small_boundaries"].append(dict(word=word,cut=boundary,
                                                            bipartite=col is not None,
                                                            balanced_even=bool(parity)))
        detail.append(record)
    return dict(rim_lengths=list(map(len,rims)), detail=detail,
                profiles=[[*key,v] for key,v in sorted(profiles.items())])


if __name__=="__main__":
    for name in sys.argv[1:]:
        print(json.dumps(dict(source=name,**audit(json.loads((HERE/name).read_text())))),flush=True)
