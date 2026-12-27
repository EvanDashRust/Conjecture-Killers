"""Local and constructive checks of hexagon_fan.md. Python 3.10+."""
from itertools import product
from random import Random
from collections import Counter


def distance(i,j):
    return min((j-i)%6,(i-j)%6)


def hit(word):
    levels = {0}
    for t in word:
        levels = {x+d for x in levels for d in (t+1,7-t)}
    for d in sorted(levels):
        if d>=4 and d&(d-1)==0:
            return d
    return None


def test_gaps():
    misses = set()
    for h in range(3,31):
        for start in range(2):
            alt = [1+(start+i)%2 for i in range(h-1)]
            for x in range(1,4):
                w = alt+[x]
                if w.count(2)%2==0:
                    assert hit(w)
            for k in range(3):
                g = h-2-k
                if g<1:
                    continue
                for tail in product((1,2),repeat=k):
                    for x,y in product(range(1,4),repeat=2):
                        w = alt[:g-1]+[x,2,y]+list(tail)
                        assert len(w)==h and 2*(w.count(2)+2*w.count(3))<=h+10
                        if not w.count(2)%2 and not hit(w):
                            misses.add((k,g))
    assert misses == {(0,1),(0,4),(0,10),(1,3),(1,9),(2,2),(2,8)}
    print("Two-return gaps",sorted(misses))
    for a,b in product(range(6),repeat=2):
        assert (1+distance(a,b))%2==(1+a+b)%2
    for j in (1,2):
        for i in range(6):
            assert distance((i-j)%6,(i+j)%6)==2
    print("Bit rule and paired exits OK")


def bipartite():
    miss = {(i,j) for i,j in product(range(1,4),repeat=2)
            if (i+j)%2==0 and not hit([i,j])}
    assert miss=={(1,3),(3,1)}
    hist = Counter()
    sites = tuple(range(6))
    for m in range(64):
        banned = [i for i in sites if m>>i&1]
        if any((i+1)%6 in banned for i in banned):
            continue
        a = max(v.bit_count() for v in range(64)
                if all(i in banned or not (v>>i&1 and v>>((i+1)%6)&1) for i in sites))
        exceptional = len(banned)==2 and (banned[1]-banned[0])==3
        assert a==3+exceptional
        hist[a]+=1
    print("Independent arrival costs",sorted(hist.items()))


def instances(n,rng):
    offsets = rng.sample(range(1,(n+1)//2),3)
    edge = {i:sorted({(i+s*d)%n for d in offsets for s in (-1,1)}) for i in range(n)}
    for neighbors in edge.values():
        assert len(neighbors)==6
        rng.shuffle(neighbors)
    return edge


def witness(edge,c):
    assert len(set(c))==len(c)
    angles = []
    for i,x in enumerate(c):
        u = edge[x].index(c[i-1])
        v = edge[x].index(c[(i+1)%len(c)])
        angles.append((u,v))
    w = [distance(u,v) for u,v in angles]
    D = hit(w)
    if not D:
        return None
    stages = {0:[]}
    for x,(u,v) in zip(c,angles):
        stages = {len(a)+k:a+[(x,(u+step*r)%6) for r in range(k)]
                  for a in stages.values() for step in (-1,1) for k in [1+((v-u)*step)%6]}
    a = stages[D]
    assert D==len(a)==len(set(a))
    for i,(x,u) in enumerate(a):
        y,v = a[i-1]
        if x==y:
            assert distance(u,v)==1
        else:
            assert edge[x][u]==y and edge[y][v]==x
    return D


def exits(edge,path,turn):
    v = path[-1]
    f = edge[v].index(path[-2])
    return [edge[v][(f+s*turn)%6] for s in (-1,1)]


def find(edge,turn):
    path = [0,edge[0][0]]
    while True:
        leaves = []
        for y in exits(edge,path,turn):
            if y in path:
                leaves.append((path.index(y),None))
            else:
                z = exits(edge,path+[y],3-turn)
                if not all(x in path for x in z):
                    path.append(y)
                    turn = 3-turn
                    break
                leaves.extend((path.index(x),y) for x in z)
        else:
            break
    assert len(leaves) in (3,4)
    for i,x in leaves:
        result = witness(edge,path[i:]+([] if x is None else [x]))
        if result:
            return "one",result
    for i,x in leaves:
        for j,y in leaves:
            if i>=j:
                continue
            stem = [x] if x==y else [z for z in (y,path[-1],x) if z is not None]
            result = witness(edge,path[i:j+1]+stem)
            if result:
                return "two",result
    raise AssertionError((path,leaves))


if __name__ == "__main__":
    test_gaps()
    bipartite()
    rng = Random(6406)
    hist = Counter()
    for n in (7,8,9,13,20,47,73,136):
        for _ in range(250):
            q = instances(n,rng)
            for turn in (1,2):
                hist[find(q,turn)] += 1
    print("Verified physical witnesses",sorted(hist.items()))
