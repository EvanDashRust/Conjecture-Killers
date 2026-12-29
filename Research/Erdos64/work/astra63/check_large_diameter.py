"""Independent direct replay of the three-strand construction in LargeDiameter.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def one_chain(rng, k, count):
    # Occurrences of each main color supply one residual cycle. Interior events
    # include repeated visits to positions shared by the main rail and the tours.
    events = []
    for j in range(k):
        events.append(j)
        if j:
            events.append(j-1)
    events.append(k-1)
    for j in range(k):
        for _ in range(rng.randrange(3)):
            idx = [i for i,v in enumerate(events) if v == j]
            events.insert(rng.randint(min(idx)+1, max(idx)), j)
    for j in range(k, k+4):
        for _ in range(rng.randrange(2,5)):
            events.insert(rng.randrange(1,len(events)),j)

    n = len(events)
    tip = {}
    ends = []
    price = []
    turn = defaultdict(lambda:rng.randint(1,21))
    incident = defaultdict(set)

    def edge(x,y,w):
        i = len(ends)
        ends.append((x,y))
        incident[x].add(i)
        incident[y].add(i)
        price.append(w)
        return i

    def meet(v,x,y):
        assert x != y and {x,y} <= incident[v]
        return turn[v,min(x,y),max(x,y)]

    A = [edge(i,i+1,rng.randint(100,200)) for i in range(n-1)]
    coord = [0]
    for e in A:
        coord.append(coord[-1]+price[e]+21)

    def directed(es, s):
        out = []
        for e in es:
            a,b = ends[e]
            assert s in (a,b)
            t = b if s == a else a
            out.append((s,t,e))
            s = t
        return out

    def reverse(P):
        return [(b,a,e) for a,b,e in reversed(P)]

    def rail(a,b):
        return directed(A[a:b],a) if a <= b else reverse(directed(A[b:a],b))

    def cost(T):
        assert len(T) == len({e for a,b,e in T})
        val = 0
        for i,(a,b,e) in enumerate(T):
            x,y,f = T[i-1]
            assert y == a
            val += price[e]+meet(a,f,e)
        return val

    arcs = []
    tour = []
    w = []
    for j in range(k+4):
        sites = [i for i,x in enumerate(events) if x == j]
        a,b = min(sites),max(sites)
        tip[j] = a,b
        rng.shuffle(sites)
        t = sites.index(a)
        sites = sites[t:] + sites[:t]
        es = [edge(x,y,abs(coord[x]-coord[y])+rng.randint(100,200))
              for x,y in zip(sites, sites[1:]+sites[:1])]
        trail = directed(es, a)
        idx = sites.index(b)
        arcs.append((trail[:idx],reverse(trail[idx:])))
        tour.append(trail)
        w.append(cost(trail))
    assert all(len(z) <= 4 for z in incident.values())

    def check(flips):
        # Each layer is indexed by its three logical positions. Track position
        # permutations only, then assemble the actual edge paths separately.
        slots = [0,1,2]
        layers = [[],[],[]]
        after = [[],[],[]]
        for i in range(k):
            a,b = tip[i]
            l = tip[i-1][1] if i else a
            r = tip[i+1][0] if i+1 < k else b
            assert a <= l < r <= b
            paths = [arcs[i][0], arcs[i][1], rail(l,r)]
            for j in range(3):
                layers[j].append(paths[slots[j]])
                after[j].append([])
            if i+1 < k:
                pivot = flips[i]
                after[slots.index(pivot)][i] = rail(b,r)
                slots = [0 if t == 2 else 1 if t == pivot else 2 for t in slots]
        used = [e for bank in (layers,after) for path in bank
                for part in path for a,b,e in part]
        assert Counter(used) == Counter(A+[e for T in tour[:k] for a,b,e in T])
        count["chain orientations"] += 1

        for j1,j2 in combinations(range(3),2):
            bills = [0]*k
            for j in (j1,j2):
                prev = None
                for i in range(k):
                    for a,b,e in layers[j][i] + after[j][i]:
                        bills[i] += price[e]
                        if prev is not None:
                            x,y,f,h = prev
                            assert a == y
                            bills[h] += meet(a,f,e)
                        prev = a,b,e,i
            assert all(0 < d <= 10*s for d,s in zip(bills,w))
            for p in range(k):
                for q in range(p,k):
                    def take(j):
                        a,b = tip[p][0],tip[q][1]
                        start = layers[j][p][0][0]
                        finish = layers[j][q][-1][1]
                        segment = rail(a,start)
                        for i in range(p,q+1):
                            segment += layers[j][i]
                            if i < q:
                                segment += after[j][i]
                        return segment + rail(finish,b)
                    T = take(j1) + reverse(take(j2))
                    R = cost(T)
                    err = abs(R - sum(bills[p:q+1]))
                    assert err <= 10*(w[p]+w[q])
                    count["closed subchains"] += 1
                    for h in range(k,k+4):
                        vset = {a for a,b,e in T}
                        seen = [a for a,b,e in tour[h] if a in vset]
                        if not seen:
                            continue
                        join = rng.choice(seen)
                        pos = next(i for i,(a,b,e) in enumerate(T) if a == join)
                        pos1 = next(i for i,(a,b,e) in enumerate(tour[h]) if a == join)
                        T = T[:pos] + tour[h][pos1:] + tour[h][:pos1] + T[pos:]
                        up = cost(T)
                        assert w[h] <= 2*(up-R) <= 4*w[h]
                        R = up
                        count["whole tour insertions"] += 1

    for flips in product((0,1), repeat=k-1):
        check(flips)


if __name__ == '__main__':
    rng = Random(64886301)
    count = Counter()
    for k in range(1,7):
        for _ in range(5):
            one_chain(rng, k, count)
    for k,v in count.items():
        print(k,v)
