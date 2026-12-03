"""Independent enumeration by assigning actual input rails to the three odd theta arms."""
from itertools import combinations, permutations, product
from pathlib import Path
from collections import Counter
from bundle_grammar import records

def distribute(pool):
    for size in (1,2,3):
        for order in permutations(pool,size):
            for a in range(size+1):
                for b in range(size-a+1):
                    c=size-a-b
                    if min(a,b,c):
                        continue
                    yield (order[:a],order[a:a+b],order[a+b:])

def theoretical():
    types=set()
    for A in distribute((0,1,2)):
        for B in distribute((3,4,5)):
            arm=tuple(sorted(zip(A,B)))
            lengths=[1+2*(len(a)+len(b)) for a,b in arm]
            if lengths.count(1)>1:
                continue
            if any(u+v in (4,8,16,32) for u,v in combinations(lengths,2)):
                continue
            types.add(arm)
    return types

def decode(edges, exits,old):
    adj={}
    for u,v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    inner = {v:next(iter(adj[t])) for v,t in exits.items()}
    for v,t in exits.items():
        adj[inner[v]].remove(t)
        del adj[t]
    roots=[v for v,nb in adj.items() if len(nb)==3]
    assert len(roots)==2
    rootA,rootB = roots
    if (set(adj[rootB])&old) & {0,1,2}:
        rootA,rootB=rootB,rootA
    assert (set(adj[rootA])&old)&{0,1,2}
    arms=[]
    for w in adj[rootA]:
        path=[rootA,w]
        while w!=rootB:
            w, = adj[w]-{path[-2]}
            path.append(w)
        A=tuple(v for v in path if v in old and v<3)
        B=tuple(v for v in reversed(path) if v in old and v>=3)
        expected=[rootA]
        for v in A:
            expected.extend([v,inner[v]])
        for v in B[::-1]:
            expected.extend([inner[v],v])
        expected.append(rootB)
        assert path==expected
        arms.append((A,B))
    return tuple(sorted(arms))

if __name__=="__main__":
    constructions=list(records(7))
    actual=[decode(E,outs,set(outs)) for t,flips,E,outs in constructions if t>1]
    assert len(actual)==len(set(actual))
    assert set(actual)==theoretical()
    counts=Counter(tuple(sorted(1+2*(len(a)+len(b)) for a,b in arm)) for arm in actual)
    print("407 labeled jobs include 9 pair moves, 2 hexagons and",len(actual),"triple bundles.")
    print("Independent theta-arm counts",sorted(counts.items()))
