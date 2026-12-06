"""Independently enumerate every cycle and exhibit the carving in both spoke witnesses."""
import ast
from collections import Counter
from functools import lru_cache
from pathlib import Path

def exact_cycles(adj):
    hist=Counter()
    for s in range(len(adj)):
        def walk(path):
            for v in adj[path[-1]]:
                if v==s and len(path)>=3 and path[1]<path[-1]:
                    hist[len(path)]+=1
                elif v>s and v not in path:
                    walk(path+[v])
        walk([s])
    return hist

def test(filename):
    raw=next(s[11:] for s in Path(__file__).with_name(filename).read_text().splitlines() if s.startswith('sharp case '))
    alpha,n,d,tips,edges,idx=ast.literal_eval(raw)
    root=n
    adj=[set() for _ in range(n+1)]
    for a,b in [*edges,*((u,root) for u in tips)]:
        assert a!=b and b not in adj[a]
        adj[a].add(b); adj[b].add(a)
    assert min(map(len,adj))>=3 and len(adj[root])==d
    physical=exact_cycles(adj)
    subset=frozenset(tips[i] for i in idx)
    @lru_cache(None)
    def layout(mask):
        if sum(weight for u in range(n) if mask>>u&1
               for weight in [sum(v==root or not(mask>>v&1) for v in adj[u])])>8: return None
        if mask.bit_count()==1:return (mask.bit_length()-1,)
        a=mask-1&mask
        while a:
            b=mask^a
            if a<b and (p:=layout(a)) is not None and (q:=layout(b)) is not None:
                return (p,q)
            a=(a-1)&mask
    carving=layout((1<<n)-1)
    assert carving is not None and n<=15
    for u in set(tips)-subset:
        adj[u].remove(root);adj[root].remove(u)
    retained=exact_cycles(adj)
    assert any(physical[k] for k in (4,8,16))
    assert all(retained[k]==0 for k in (4,8,16))
    assert len(subset)==alpha
    print(filename,'retained spokes',sorted(subset),'all cycle counts',dict(sorted(physical.items())),
          'retained cycle counts',dict(sorted(retained.items())),'carving (root omitted)',carving)

if __name__=='__main__':
    test('ordinary15_roots.log');test('ordinary15_apex.log')
