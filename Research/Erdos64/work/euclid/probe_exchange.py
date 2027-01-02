"""Search for an outside-visiting path broken into several excursions."""
from itertools import combinations, permutations
import z3


def probe(order, a, b):
    n = len(order)-1
    # A finite combinatorial certificate for every order, independent of Z3.
    # X contains each Q step entering/leaving the middle P sites. Every such
    # step skips one marked P edge, keeping the other. In the reverse
    # substitution every marked P edge skips at least one of the X steps.
    # Thus taking the cheapest X step gives a contradiction in either case.
    cross = {i for i,(u,v) in enumerate(zip(order,order[1:]))
             if (a<u<=b) != (a<v<=b)}
    assert cross
    for i in cross:
        u,v=sorted(order[i:i+2])
        assert (u<=a<v)+(u<=b<v)==1
    for j in (a,b):
        u,v=sorted((order.index(j),order.index(j+1)))
        assert cross.intersection(range(u,v))
    edges = [(i, i+1) for i in range(n)]+list(zip(order,order[1:]))
    adj = [[] for _ in order]
    for i,(x,y) in enumerate(edges):
        adj[x].append((y,i))
        adj[y].append((x,i))
    w = [z3.Int('w'+str(i)) for i in range(2*n)]
    p = sum(w[:n])
    s = z3.Solver()
    s.add(*[x>0 for x in w],sum(w[n:]) < p)
    def dfs(v,mask,used):
        if v == n:
            if ((1<<a)|(1<<b)) & mask and mask != (1<<n)-1:
                s.add(sum(w[i] for i in range(2*n) if (1<<i)&mask)>=p)
            return
        for u,e in adj[v]:
            if u not in used:dfs(u,mask|1<<e,used|{u})
    dfs(0,0,{0})
    result = s.check()
    assert result != z3.unknown
    if result == z3.sat:
        return order,a,b,[s.model()[x].as_long() for x in w]


if __name__ == '__main__':
    for n in range(2,6):
        for perm in permutations(range(1,n)):
            for i,j in combinations(range(n),2):
                ans=probe([0]+list(perm)+[n],i,j)
                if ans:
                    raise AssertionError(ans)
        print(n,'none',flush=True)
