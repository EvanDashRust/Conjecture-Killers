"""Cycle-space score controls, using simple cycle DFS then max disjoint packing.
Independent of the Gray-code searches that suggested the examples."""
from collections import Counter
from functools import lru_cache
from itertools import combinations

def score(n, edges, weight=None, deficiency=0):
    G = [set() for _ in range(n)]
    for x,y in edges:
        assert x!=y and x not in G[y]
        G[x].add(y)
        G[y].add(x)
    assert all(2<=len(A)<=3 for A in G)
    assert sum(3-len(A) for A in G)==deficiency
    weight = weight or {}
    def w(x,y):
        return weight.get(tuple(sorted([x,y])),1)
    C = set()
    def dfs(path,total):
        a,b = path[0],path[-1]
        for x in G[b]:
            if x == a and len(path)>=3 and path[1]<b:
                C.add((path,total+w(b,a)))
            if x>a and x not in path:
                dfs(path+(x,),total+w(b,x))
    for a in range(n):
        dfs((a,),0)
    by_first=[[] for _ in range(n)]
    for path,v in C:
        by_first[path[0]].append((sum(1<<x for x in path),v&-v))
    @lru_cache(None)
    def pack(left):
        if not left:
            return 0
        b = left & -left
        best = pack(left^b)
        for mask,weight in by_first[b.bit_length()-1]:
            if mask&left==mask:
                best = max(best,weight+pack(left^mask))
        return best
    L = Counter(v for p,v in C)
    M = pack((1<<n)-1)
    print(n,deficiency,sorted(L.items()),M)
    return M

def cycle(*vertices):
    return list(zip(vertices,vertices[1:]+vertices[:1]))

W = cycle(0,1,2)+cycle(3,4,5)+[(0,3),(1,4),(2,5)]
weights = {(3,4):3,(4,5):3,(3,5):3}
assert score(6,W,weights)==2
assert score(4,list(combinations(range(4),2)),{(1,3):4,(2,3):4})==2
port = [e for e in W if e!=(3,4)]+[(3,6),(6,4)]
cost = {(3,6):1,(4,6):2,(4,5):3,(3,5):3}
assert score(7,port,cost,1)==2

def shift(E,c):
    return [(x+c,y+c) for x,y in E]

T = cycle(0,1,2)+cycle(3,4,5)+[(0,3),(1,6),(6,4)]
assert score(7,T,deficiency=3)==2
D = T + shift(T,7) + [(2,9),(5,14),(14,12)]
assert score(15,D,deficiency=3)==4
E = [(6,3),(5,6),(1,2),(4,6),(5,2),(3,4),(5,1),(3,2),(4,0),(1,0)]
assert score(7,E,deficiency=1)==4
example = D+shift(E,15)+shift(E,22)+shift(E,29)+[(6,15),(13,22),(14,29)]
assert score(36,example)==16
for t in range(1,101):
    n = 15*t + 7*(t+2)
    mu = 4*(2*t+2)
    assert 3*mu>n and 2*mu<n and n==22*t+14
print("all checks passed")
