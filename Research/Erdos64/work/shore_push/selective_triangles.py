"""Exact simple-cycle test for nonuniform triangle replacements."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from functools import cache
import sys
from odd_toggle import circuits
from tangled_patches import code_graph

PROBES={'triangle':'Bw','seven_a':'FANTO','seven_b':'FCS~?','fifteen':'N???GgIcAOEAIA`OGS?'}


@cache
def permitted(l):
    return tuple(not any(l+h<=p<=l+2*h for p in (1<<j for j in range(2,(3*l).bit_length())))
                 for h in range(l+1))


def expand(graph,mask):
    adj=[]; sockets={}
    for u,row in enumerate(graph):
        s=len(adj)
        if mask>>u&1:
            adj.extend(({s+1,s+2},{s,s+2},{s,s+1}))
            for i,v in enumerate(sorted(row)):
                sockets[u,v]=s+i
        else:
            adj.append(set())
            for v in row:sockets[u,v]=s
    for (u,v),w in sockets.items():
        adj[w].add(sockets[v,u])
    return adj


def menus(graph):
    sites=[v for v,row in enumerate(graph) if len(row)==2]
    res=[]
    for a,b in combinations(sites,2):
        lengths=set()
        def visit(v,seen):
            if v==b:
                lengths.add(seen.bit_count()-1);return
            for w in graph[v]:
                if not seen>>w&1:visit(w,seen|1<<w)
        visit(a,1<<a)
        res.append(sorted(lengths))
    return res


def all_masks(graph):
    n=len(graph)
    _,cycles=circuits(graph)
    tests=sorted({s for s in cycles.values()},key=int.bit_count)
    return [mask for mask in range(1<<n) if all(permitted(s.bit_count())[(s&mask).bit_count()] for s in tests)]


if __name__=='__main__':
    for name,code in PROBES.items():
        g=code_graph(code)
        good=all_masks(g)
        print(name,len(g),'survivors by starred sites',dict(Counter(m.bit_count() for m in good)),flush=True)
        for n in sorted(set(m.bit_count() for m in good)):
            m=next(x for x in good if x.bit_count()==n)
            new=expand(g,m)
            _,cs=circuits(new)
            assert all(k.bit_count()&(k.bit_count()-1) for k in cs)
            print('  mask',m,'order',len(new),'menus',menus(new),flush=True)
