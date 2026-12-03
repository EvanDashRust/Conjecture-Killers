"""Independent exact cover of short port subtrees on deterministically grown trees."""

from itertools import combinations
from functools import lru_cache
from random import Random
import json


def instance(seed, leaves):
    rng = Random(seed)
    edges = [(0, 1)]
    for _ in range(leaves-2):
        u,v = edges.pop(rng.randrange(len(edges)))
        i = max(u,v,max((max(e) for e in edges),default=0))+1
        edges.extend([(u,i),(v,i),(i,i+1)])
    return edges


def covers(edges,D):
    adj = {}
    for u,v in edges:
        adj.setdefault(u,[]).append(v)
        adj.setdefault(v,[]).append(u)
    leaves = [u for u in adj if len(adj[u])==1]
    paths = {}
    for u in leaves:
        stack = [(u,-1,1<<u)]
        while stack:
            v,p,mask = stack.pop()
            paths[u,v] = mask
            stack.extend((w,v,mask|(1<<w)) for w in adj[v] if w!=p)
    good = [u for u in leaves if any(v!=u and paths[u,v].bit_count()-1<=D for v in leaves)]
    def test(bound):
        options={v:[] for v in good}
        for k in (2,3):
            for part in combinations(good,k):
                masks=[paths[u,v] for u,v in combinations(part,2)]
                if max(m.bit_count()-1 for m in masks)>bound:
                    continue
                used=0
                for mask in masks:
                    used |= mask
                leafmask=sum(1<<v for v in part)
                for v in part:
                    options[v].append((leafmask,used))
        @lru_cache(None)
        def visit(todo,used):
            if not todo:
                return True
            v=(todo & -todo).bit_length()-1
            return any(not used&mask and visit(todo^part,used|mask) for part,mask in options[v])
        return visit(sum(1<<v for v in good),0)
    return [test(factor*D) for factor in (1,2,3)]


if __name__ == "__main__":
    cases=0
    failure=[None,None,None]
    for seed in range(110):
        edges=instance(seed,8+seed%8)
        for D in (2,3,4,5):
            outcomes=covers(edges,D)
            cases+=1
            for i,ok in enumerate(outcomes):
                if not ok and failure[i] is None:
                    failure[i]=dict(seed=seed,D=D,edges=edges)
    assert failure[2] is None
    print(json.dumps(dict(cases=cases,first_failure_by_factor=failure),indent=2))
