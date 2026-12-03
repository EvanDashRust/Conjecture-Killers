"""Independent exhaustive checks for the Pósa rotation and heptagon barriers."""
from collections import deque
from itertools import combinations

from rotations import gadget, doubled, three_connected, dyadic


def all_rooted_hamilton(g, v):
    n = len(g)
    def dfs(path, used):
        if len(path) == n:
            yield tuple(path)
        else:
            for y in g[path[-1]] - used:
                yield from dfs(path+[y], used|{y})
    return dfs([v], {v})


def turn(p, g):
    """One rotation at the last vertex; also list every two-end-chord cycle."""
    positions = [i for i,x in enumerate(p[:-1]) if x in g[p[-1]]]
    lengths = {j-i+2 for i,j in combinations(positions,2)}
    paths = [p[:i+1] + p[-1:i:-1] for i in positions if i < len(p)-2]
    return paths, lengths


def audit(g, p):
    assert set(p) == set(range(len(g))) and len(p) == len(g)
    assert all(b in g[a] for a,b in zip(p,p[1:]))
    seen, todo, spectrum = {p}, deque([p]), set()
    while todo:
        q=todo.popleft()
        right, right_lengths=turn(q,g)
        left, left_lengths=turn(q[::-1],g)
        spectrum.update(left_lengths | right_lengths)
        for new in right + [s[::-1] for s in left]:
            if new not in seen:
                seen.add(new)
                todo.append(new)
    return seen,spectrum


def witness(g):
    def dfs(p, n):
        if len(p)==n:
            return p if p[0] in g[p[-1]] else ()
        for v in sorted(g[p[-1]]):
            if v>p[0] and v not in p:
                answer=dfs(p+(v,),n)
                if answer:
                    return answer
    for n in range(4,len(g)+1):
        if dyadic(n):
            for v in range(len(g)):
                cycle=dfs((v,),n)
                if cycle:
                    return cycle


def rotation_data(n, matching, cuts):
    one,p=gadget(n,matching,cuts)
    size=len(one)
    g=doubled(one)
    q=p[::-1]+tuple(size+x for x in p)
    assert all(len(ns)==3 for ns in g)
    seen,spectrum=audit(g,q)
    real=witness(g)
    all_root=list(all_rooted_hamilton(one,p[0]))
    all_root_lengths=set().union(*(turn(r,one)[1] for r in all_root))
    hamilton_cycle=next((r for r in all_rooted_hamilton(g,0) if 0 in g[r[-1]]),None)
    return dict(order=len(g), rooted_hamilton_paths=len(all_root),all_root_spectrum=sorted(all_root_lengths),
                rotation_states=len(seen), rotation_spectrum=sorted(spectrum),
                three_connected=three_connected(g), dyadic_cycle=real,
                hamilton_cycle=hamilton_cycle)


def heptagon_quotient():
    s=[1,2,4,8,16,32,64]
    g=[{127+(i+t)%127 for t in s} for i in range(127)]
    g += [{(j-t)%127 for t in s} for j in range(127)]
    assert all(len(ns)==7 for ns in g)
    max_common=max(len(g[i]&g[j]) for i,j in combinations(range(len(g)),2))
    return len(g),max_common


if __name__=="__main__":
    for args in [(10,[(0,2),(1,5),(3,6),(4,8),(7,9)],()),
                 (8,[(0,4),(1,6),(2,5),(3,7)],(2,5)),
                 (18,[(12,17),(4,15),(8,5),(2,13),(1,9),(14,11),(3,16),(0,7),(6,10)],(2,5,9))]:
        print(rotation_data(*args))
    print("heptagon quotient order and maximum common neighbors",heptagon_quotient())
