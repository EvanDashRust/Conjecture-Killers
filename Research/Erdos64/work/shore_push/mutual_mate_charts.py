"""Test two-direction marked charts using fundamental-cycle signatures."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from second_mate_charts import BASE, covered, sites, unpack
from second_mate_color import build, coloring, circuit, suppressed


def signatures(g):
    order=len(g)
    edges=[(u,v) for u,x in enumerate(g) for v in sites(x) if u<v]
    index={e:i for i,e in enumerate(edges)}
    tree={0:0}
    queue=[0]
    parent={}
    for u in queue:
        for v in sites(g[u]):
            if v not in tree:
                i=index[tuple(sorted((u,v)))]
                tree[v]=tree[u]^(1<<i)
                parent[v]=i
                queue.append(v)
    if len(tree)!=order:return None
    non_tree=set(range(len(edges)))-set(parent.values())
    sig=[0]*len(edges)
    all_edges=0
    for k,i in enumerate(sorted(non_tree)):
        u,v=edges[i]
        cycle=tree[u]^tree[v]^(1<<i)
        for j in sites(cycle):sig[j]|=1<<k
        if cycle.bit_count()%2:all_edges|=1<<k
    if 0 in sig or len(sig)!=len(set(sig)):return None
    by_sig={v:i for i,v in enumerate(sig)}
    pairs=defaultdict(list)
    eligible=set(range(len(edges)))
    for i,j in combinations(range(len(edges)),2):
        key=sig[i]^sig[j]
        pairs[key].append((i,j))
        k=by_sig.get(key,-1)
        if k>j and not set(edges[i])&set(edges[j])&set(edges[k]):
            eligible.difference_update((i,j,k))
    return edges,pairs,all_edges,eligible


def candidates(g,data):
    edges,pairs,total,eligible=data
    mono=[tuple(p) for p in pairs.get(total,())]
    for key,p in tuple(pairs.items()):
        other=key^total
        if other not in pairs:continue
        for (i,j),(k,l) in product(p,pairs[other]):
            if j<k:
                mono.append((i,j,k,l))
    for selected in mono:
        colors=coloring(g,{edges[i] for i in selected})
        assert colors is not None
        sides=[[i for i in selected if colors[edges[i][0]]==c] for c in (0,1)]
        if len(sides[0])!=len(sides[1]):continue
        for e,f in product(*sides):
            if e not in eligible or f not in eligible:continue
            if any(g[a]&g[b] for a,b in (edges[e],edges[f])):continue
            marks=tuple(i for i in selected if i not in (e,f))
            yield e,f,marks


def scan(n):
    counts=Counter()
    example={}
    for token in (BASE/f"cub{n:02}.g6").read_bytes().splitlines():
        g=unpack(token)
        data=signatures(g)
        if not data:continue
        edges=data[0]
        access={}
        for e,f,marks in candidates(g,data):
            counts["signed_choices"]+=1
            for r in (e,f):
                if r not in access:
                    acc=covered(g,edges,edges[r])
                    assert acc is not None
                    access[r]=acc[0]|acc[1]|acc[2]|acc[3]
            if access[e]>>f&1 or access[f]>>e&1:continue
            counts["mutual_failure"]+=1
            choices=[tuple(edges[m] for m in marks)] if marks else [(a,a) for a in edges
                                                                      if a not in (edges[e],edges[f])]
            for choice in choices:
                B=build(g,edges[e],edges[f],choice)
                if not suppressed(B):continue
                counts["valid_core"]+=1
                ex=dict(g6=token.decode(),mates=[edges[e],edges[f]],subdivisions=choice)
                example.setdefault("valid_core",ex)
                if all(circuit(B,1<<i) is None for i in range(2,len(B).bit_length())):
                    counts["hard"]+=1
                    example.setdefault("hard",ex)
    print(json.dumps(dict(n=n,counts=dict(counts),examples=example)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("orders",nargs="+",type=int)
    for n in p.parse_args().orders:scan(n)
