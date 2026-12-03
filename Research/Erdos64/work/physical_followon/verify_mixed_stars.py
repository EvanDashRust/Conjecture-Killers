"""Verify normalized two-block ear tables using literal private neighbors and simple lifted paths."""
from collections import Counter
from itertools import permutations, product, combinations
from pathlib import Path
import json


def base(kind):
    if kind == "hex":
        return ([(i,(i+1)%6) for i in range(6)], ((0,2,4),(0,1,3)), [0,1]*3)
    return ([(i,6) for i in range(3)] + [(i,i+3) for i in range(3)] +
            [(i+3,7) for i in range(3)], ((0,1,2),(0,1,5)), [0]*3+[1]*3+[1,0])


def neighbor_models(allowed):
    options = {0:{},1:{}}
    for kind in allowed:
        edges,orientations,colors = base(kind)
        adj = [set() for _ in colors]
        for v,w in edges:
            adj[v].add(w)
            adj[w].add(v)
        for ports in orientations:
            for p,m in product(ports,set(range(6))-set(ports)):
                lengths = set()
                def walk(v,seen):
                    if v == m:
                        lengths.add(len(seen)+1)  # internal edges plus the two joins
                        return
                    for w in adj[v]-seen:
                        walk(w,seen|{w})
                walk(p,{p})
                required_central_xor = 1 ^ colors[p] ^ colors[m]
                options[required_central_xor].setdefault(tuple(sorted(lengths)),(kind,p,m))
    return options


def search_physical(edges,mates,stops=(4,8,16)):
    # Orient one of the two used mates, enter its second endpoint, and close
    # using the second chosen mate and ordinary physical edges exclusively.
    n = max(max(e) for e in edges+mates)+1
    adj = [set() for _ in range(n)]
    for x,y in edges:
        adj[x].add(y)
        adj[y].add(x)
    for (a,b),(c,d) in combinations(mates,2):
        def visit(v,seen,hit):
            if v == a:
                return hit and len(seen) in stops
            if len(seen) == max(stops):
                return False
            extra = {d} if v==c else {c} if v==d else set()
            for w in (adj[v] | extra) - seen:
                if visit(w,seen|{w}, hit or w in extra):
                    return True
            return False
        if visit(b,{b},False):
            return True
    return False


def check(kind,allowed):
    opts = neighbor_models(allowed)
    original,orientations,colors = base(kind)
    survivors = set()
    total = 0
    for B in orientations:
        for M in permutations(set(range(6))-set(B)):
            menus = []
            for p,m in zip(B,M):
                row = dict(opts[colors[p]^colors[m]])
                if colors[p] != colors[m] and (p,m) not in original and (m,p) not in original:
                    row[2,] = None
                menus.append(row)
            for mix in product(*menus):
                if mix.count((2,))>1:
                    continue
                total += 1
                edges = list(original)
                mates = []
                nxt = len(colors)
                for p,m,row,spectrum in zip(B,M,menus,mix):
                    if spectrum == (2,):
                        edges.append((p,nxt))
                        mates.append((m,nxt))
                        nxt += 1
                    else:
                        nb,u,v = row[spectrum]
                        nb_edges,_,nb_colors = base(nb)
                        edges.extend((nxt+x,nxt+y) for x,y in nb_edges)
                        edges.append((p,nxt+u))
                        mates.append((m,nxt+v))
                        nxt += len(nb_colors)
                if not search_physical(edges,mates):
                    survivors.add((B,M,mix))
    return total,survivors


if __name__ == "__main__":
    source = json.loads((Path(__file__).parent/"mixed_stars.json").read_text())
    for kind in ("hex","theta"):
        for allowed in (("theta","hex"),("theta",)):
            total,survivors = check(kind,allowed)
            reported = source[str((kind,"hex" in allowed))]
            expected = {(tuple(r["b"]),tuple(r["p"]),tuple(map(tuple,r["S"])))
                        for r in reported["survive"]}
            assert total == reported["configurations"] and survivors == expected
            assert all(mix.count((5,)) >= 2 for b,p,mix in survivors)
            print(kind,allowed,total,len(survivors))
