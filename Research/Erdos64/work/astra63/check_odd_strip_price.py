"""Exhaustive bit selections on small logical rims with shared links."""
from random import Random
from itertools import product


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def line(row):
    return {edge(u, v) for u, v in zip(row, row[1:])}


def groups(edges):
    # Extract simple cycles.  Shared hubs need no special treatment.
    E = set(edges)
    while E:
        adj = {}
        for x, y in E:
            adj.setdefault(x, set()).add(y)
            adj.setdefault(y, set()).add(x)
        assert all(len(z) % 2 == 0 for z in adj.values())
        w = [min(adj)]
        while True:
            z = min(adj[w[-1]] - set(w[-2:-1]))
            if z in w:
                q = line(w[w.index(z):] + [z])
                assert len(q) >= 3
                E -= q
                yield q
                break
            w.append(z)


def trial(rng, p):
    word = list(range(p))*2
    rng.shuffle(word)
    size = [rng.randint(3, 9) for _ in range(p)]
    rails = [[] for _ in range(p)]
    free, C = [], []
    for i in word:
        free.append(len(C))
        C.append(len(C))
        part = list(range(len(C), len(C)+size[i]))
        C.extend(part)
        rails[i].append(part[::-1] if rails[i] else part)
    rings = []
    for i, (x, y) in enumerate(rails):
        a = rng.choice([v for v in free if x[-1] < v < y[-1]])
        b = rng.choice([v for v in free if not x[-1] < v < y[-1]])
        # All witnesses can reuse the same central hub and its edges.
        l, r = sorted((a, b))
        rings.append(line([*C[l:r+1], len(C), l]))
    weights = [rng.randint(1,100) for _ in range(p)]
    total, tested = 0, 0
    for select in product((False,True), repeat=p):
        E = set()
        for bit, w in zip(select, rings):
            if bit:
                E ^= w
        compulsory = []
        for i,(x,y) in enumerate(rails):
            for r in (x,y):
                assert E & line(r) in (set(), line(r))
            if bool(E & line(x)) == bool(E & line(y)):
                continue
            if not E & line(x):
                x,y = y,x
            total += weights[i]
            test = [x[0]]
            for j in range(size[i]):
                if j:
                    test.append(x[j] if j%2==0 else y[j])
                if j < size[i]//2*2:
                    test.append(y[j] if j%2==0 else x[j])
            assert test[-1]==x[-1] and len(test)==len(set(test))
            E -= line(x)
            assert not (E & line(test))
            E |= line(test)
            compulsory.append(line(test))
        cycles=list(groups(E))
        for z in compulsory:
            assert sum(z<=q for q in cycles)==1
            tested+=1
    assert 2*total==(1<<p)*sum(weights)
    return tested


def tiling(rng):
    num = 0
    for k in range(2,30):
        for _ in range(100):
            n=2*k+1
            x=list(range(n))
            y=list(range(2*n,n,-1))
            for z,lo in ((n, k+1), (2*n+1,0)):
                left=x[lo:lo+k]
                right=y[lo:lo+k]
                def side(v):
                    assert v not in left+right
                    return left[-1]<v<right[-1]
                assert side(x[k])==side(y[k])!=side(z)
                num+=1
    return num


if __name__=="__main__":
    rng=Random(32611)
    tally=sum(trial(rng,p) for p in range(1,7) for _ in range(25))
    print("Forced whole zigzags in simple circuits",tally)
    print("Middle-link side tests",tiling(rng))
