"""Orientability of the family of all physical dyadics in a fixed graph."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from tangled_patches import code_graph


def dyadic_cycles(adj):
    for length in (1<<j for j in range(2,len(adj).bit_length())):
        for s,neighbors in enumerate(adj):
            path=[s]
            def extend(v,seen):
                if len(path)==length:
                    if s in adj[v] and path[1]<v:
                        yield tuple(path)
                    return
                for w in adj[v]:
                    if w>s and w not in seen:
                        path.append(w)
                        yield from extend(w,seen|{w})
                        path.pop()
            yield from extend(s,{s})


def orient(adj):
    # A signed equality is imposed between the reference edge and every
    # edge on each circuit. An inconsistent equality already rules it out.
    edges=sorted((v,w) for v,neighbors in enumerate(adj) for w in neighbors if v<w)
    eid={e:i for i,e in enumerate(edges)}
    root=list(range(len(edges))); tag=[0]*len(edges)
    seen=0
    for cycle in dyadic_cycles(adj):
        seen+=1
        reference=eid[tuple(sorted(cycle[:2]))]
        for v,w in zip(cycle,cycle[1:]+cycle[:1]):
            e=eid[tuple(sorted((v,w)))]
            a,b=root[reference],root[e]
            shift=(v>w)^(cycle[0]>cycle[1])^tag[e]^tag[reference]
            if a==b:
                if shift:
                    return None,seen
                continue
            for i,k in enumerate(root):
                if k==b:
                    root[i]=a;tag[i]^=shift
    return [(w,v) if tag[i] else (v,w) for i,(v,w) in enumerate(edges)],seen


def connected(adj,removed):
    remain=set(range(len(adj)))-set(removed)
    stack=[remain.pop()]
    while stack:
        for w in adj[stack.pop()]&remain:
            remain.remove(w);stack.append(w)
    return not remain


if __name__=='__main__':
    base=Path(__file__).resolve().parents[1]/'reviewer'
    for n in range(4,18,2):
        data=(base/f'cub{n:02}.g6').read_text().splitlines()
        cnt=Counter();samples={}
        for raw in data:
            adj=code_graph(raw)
            sol,num=orient(adj)
            if sol is None:
                cnt['inconsistent']+=1
                continue
            assert num>0
            k=next((t for t in (1,2) if any(not connected(adj,U)
                         for U in combinations(range(n),t))),3)
            cnt[k]+=1;samples.setdefault(k,(raw,num,sol))
        print(n,len(data),dict(cnt),{k:s[:2] for k,s in samples.items()},flush=True)
