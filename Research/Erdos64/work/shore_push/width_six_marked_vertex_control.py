"""Exact 17-vertex obstruction to raising the marked vertex's carving width."""

from collections import Counter
from itertools import combinations


LEFT=((0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1))
RIGHT=tuple((a+7,b+7) for a,b in LEFT)+((10,14),(14,15),(15,13))
BODY=LEFT+RIGHT+((3,11),(5,15))
ROOT=16
FULL=BODY+tuple((v,ROOT) for v in (2,4,6,9,12,14))


def cover(edges,n):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        assert v not in adj[u] and u!=v
        adj[u].add(v);adj[v].add(u)
    return adj


def connected(adj,allowed):
    if not allowed:
        return True
    seen={next(iter(allowed))}; todo=list(seen)
    while todo:
        new=(adj[todo.pop()] & allowed)-seen
        todo.extend(new);seen.update(new)
    return seen==allowed


def all_cycles(adj):
    counts=Counter()
    def walk(path):
        for w in adj[path[-1]]:
            if w==path[0] and len(path)>2 and path[1]<path[-1]:
                counts[len(path)]+=1
            elif w>path[0] and w not in path:
                walk(path+(w,))
    for i in range(len(adj)):
        walk((i,))
    return counts


def donor(offset,ear):
    v=[j+offset for j in range(9)]
    tree=((((v[0],v[2]),v[1]),(v[3],v[4])),(v[5],v[6]))
    return (tree,(v[7],v[8])) if ear else tree


def main():
    adj=cover(FULL,17)
    assert Counter(map(len,adj))=={3:16,6:1}
    assert all(connected(adj,set(range(17))-set(s)) for s in combinations(range(17),2))
    hist=all_cycles(adj)
    without=all_cycles(cover(BODY,16))
    assert 3 not in hist and all(k not in without for k in (4,8,16))
    cuts=[]
    def cut(tree):
        if isinstance(tree,int):
            sites={tree}
        else:
            a,b=map(cut,tree)
            assert not (a&b)
            sites=a|b
        size=sum((u in sites)!=(v in sites) for u,v in FULL)
        if size:
            cuts.append((sites,size))
        return sites
    assert cut((ROOT,(donor(0,False),donor(7,True))))==set(range(17))
    assert max(size for s,size in cuts)==6
    assert all(size<=5 for s,size in cuts if s not in ({ROOT},set(range(16))))
    print('order 17, size',len(FULL),'minimum degree 3, simple triangle-free, 3-connected')
    print('carving width 6; cuts away from the marked singleton edge at most 5')
    print('physical dyadic counts',[(d,hist[d]) for d in (4,8,16)])
    print('all lengths after deleting vertex 16',dict(sorted(without.items())))


if __name__=='__main__':
    main()
