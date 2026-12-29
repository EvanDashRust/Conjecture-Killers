"""Complement distance and bridge checks in Eulerian flexible path models."""
from itertools import permutations
from collections import Counter,deque


def shortest(adj,start,banned):
    q = deque([start])
    back = {start: (None,None)}
    while q:
        x = q.popleft()
        for e,v in adj[x]:
            if v not in back and e not in banned:
                back[v] = x,e
                q.append(v)
    return back


def trail(back,v):
    path = [v]
    seq = []
    while back[v][0] is not None:
        v,e = back[v]
        path.append(v)
        seq.append(e)
    return path,seq


def check(order,out):
    n = len(order)
    pairs = list(zip(range(n-1),range(1,n)))+list(zip(order,order[1:]))
    a = [[] for x in range(n)]
    for j,(x,y) in enumerate(pairs):
        a[x].append((j,y))
        a[y].append((j,x))
    assert all(len(l) in (2,4) for l in a)
    tables = [shortest(a,i,set()) for i in range(n)]
    d = max(len(trail(tab,i)[1]) for tab in tables for i in tab)
    for root,back in enumerate(tables):
        tree = {root}
        s = set()
        for x,(_,e) in list(back.items())[1:]:
            tree.add(x)
            s.add(e)
            u,v = pairs[e]
            q = shortest(a,u,s)
            if v not in q:
                other = set(range(n))-set(q)
                cut = {j for j,(i,k) in enumerate(pairs) if (i in other)!=(k in other)}
                assert cut<=s and e in cut and len(cut)%2==0
                out["bridge steps"]+=1
                continue
            out["detour steps"]+=1
            path,edges = trail(q,v)
            assert set(edges).isdisjoint(s)
            new = []
            for i,z in enumerate(path):
                tree_path,approach = trail(back,z)
                last = next(j for j,y in enumerate(tree_path) if y in tree)
                hits = [j for j in range(last+1) if tree_path[j] in path]
                j = max(hits)
                idx = path.index(tree_path[j])
                assert abs(i-idx)<=d
                assert not (set(approach[j:last]) & (s|set(edges)))
                new.append(idx)
                out["last exits"]+=1
            for i,k in enumerate(new):
                conn = shortest(a,path[k],set(edges))
                for j in new[i+1:]:
                    assert path[j] in conn and len(trail(conn,path[j])[1])<=4*d
                    out["closure pairs"]+=1
    out["orders"]+=1


if __name__=="__main__":
    assert __debug__
    out = Counter()
    for n in range(2,9):
        for p in permutations(range(1,n-1)):
            check((0,)+p+(n-1,),out)
    for k,v in out.items():
        print(k,v)
