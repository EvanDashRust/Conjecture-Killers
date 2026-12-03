"""Solver-free short-cylinder verification, independent of the winding DP.
Large cylinders already contradict the finite forbidden-factor language.
For each remaining legal small word, physically subdivide its actual core,
check bipartiteness, and seek a literal simple dyadic cycle by DFS.
"""
import json
from itertools import product
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent


def check(w,twist):
    k=len(w)
    graph=[set() for _ in range(2*k)]
    def route(a,b,t):
        for _ in range(t-1):
            x=len(graph)
            graph.append({a})
            graph[a].add(x)
            a=x
        assert a!=b and b not in graph[a]
        graph[a].add(b)
        graph[b].add(a)
    for i,(r,a,b) in enumerate(w):
        j=(i+1)%k
        s=int(twist and j==0)
        route(2*i,2*i+1,r)
        route(2*i,2*j+s,a)
        route(2*i+1,2*j+1-s,b)
    color={0:0}
    q=[0]
    for v in q:
        for u in graph[v]:
            if u in color and color[u]==color[v]:return 'not_bipartite'
            if u not in color:
                q.append(u)
                color[u]=color[v]^1
    for length in (4,8,16,32,64):
        if length>len(graph):break
        for start in range(len(graph)):
            def find(v,seen,n):
                if n==length:return start in graph[v]
                return any(find(u,seen|{u},n+1) for u in graph[v] if u>start and u not in seen)
            if find(start,{start},1):return str(length)
    raise AssertionError((w,twist))


def run():
    forbidden={tuple(map(tuple,w)) for w in json.loads((ROOT/'long_strip_language.json').read_text())['minimal_rejected']}
    letters=list(product((1,2,3),repeat=3))
    result=[]
    for k in range(2,8):
        counts=Counter()
        def visit(w):
            if any(w[j:] in forbidden for j in range(len(w))):return
            if len(w)==k:
                for tw in (False,True):
                    if k==2 and not tw:continue
                    across=tuple((r,b,a) for r,a,b in w) if tw else w
                    z=w+across
                    if (sum(w[-1])+across[0][0])%2:continue
                    if any(z[i:i+t] in forbidden for i in range(k) for t in range(2,k+1)):continue
                    counts[str(tw)+','+check(w,tw)]+=1
                return
            for l in letters:
                if not w or (sum(w[-1])+l[0])%2==0:visit(w+(l,))
        visit(())
        result.append(dict(k=k,physical_classification=counts))
        print(k,dict(counts),flush=True)
    (ROOT/'review'/'closure_verification.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__=='__main__':
    assert __debug__
    run()
