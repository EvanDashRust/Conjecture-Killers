"""Local finite controls for two_rail_tails and bounded_crossing_tripods."""
from itertools import combinations, permutations, product
from random import Random


def detours():
    tests = 0
    substitutions = 0
    for n in range(2, 8):
        for order in permutations(range(n)):
            # Closed two-interval objects, including boundary contacts.
            objects = []
            for a,b in combinations(range(n),2):
                c,d = sorted((order[a], order[b]))
                mask = ((1 << (b+1))-(1 << a)) | (((1 << (d+1))-(1 << c)) << n)
                objects.append((mask, a,b,c,d))
            tests += 1
            def descend(left,used,arcs):
                nonlocal substitutions
                for pos in range(left, len(objects)):
                    mask,a,b,c,d = objects[pos]
                    if used & mask:
                        continue
                    arcs[a] = b
                    path = [0]
                    rung_count = 0
                    while path[-1] != n-1:
                        i = path[-1]
                        if i in arcs:
                            j = arcs[i]
                            x,y = order[i],order[j]
                            step = 1 if x < y else -1
                            path.extend(range(n+x,n+y+step,step))
                            path.append(j)
                            rung_count += 2
                        else:
                            path.append(i+1)
                    assert rung_count == 2 * len(arcs)
                    assert len(set(path)) == len(path)
                    for u,v in zip(path,path[1:]):
                        if (u < n) == (v < n):
                            assert abs(u-v) == 1
                        else:
                            assert n+order[min(u,v)] == max(u,v)
                    substitutions += 1
                    descend(pos+1,used|mask,arcs)
                    del arcs[a]
            descend(0,0,{})
    print('rail permutations', tests, 'simultaneous detours', substitutions)


def components(graph, start, cut):
    keep = {start}
    for _ in range(len(graph)):
        nxt = keep.union(*(graph[v] for v in keep)) - cut
        if nxt == keep:
            return keep
        keep = nxt
    return keep


def rank():
    # Every graph contains a wheel. All centers are adjacent to one
    # prescribed foot, with a private old tail to another foot.
    rng = Random(538)
    cut_count = pairs = total = 0
    for _ in range(3500):
        old = []
        v = 1
        for i in range(rng.randrange(2,8)):
            w = v + rng.randrange(3,7)
            old.append(list(range(v,w)))
            v = w
        graph = [set() for _ in range(v)]
        def link(a,b):
            graph[a].add(b)
            graph[b].add(a)
        for x in range(1,v):
            link(x,0)
            link(x,1+x%(v-1))
        for _ in range(rng.randrange(v//2+1)):
            link(*rng.sample(range(v),2))
        A = {p[i] for p in old for i in (0,-1)}
        S = {0} | set(rng.sample(range(1,v),rng.randrange(3)))
        boundary = set().union(*(graph[z] for z in S)) - S
        lost = 0
        claimed = set()
        for path in old:
            if not set(path).isdisjoint(S):
                continue
            t,x,*tail = path
            blocked = []
            for y in tail:
                D = components(graph,x,S|{t,y})
                if D & A:
                    continue
                assert D & boundary
                assert claimed.isdisjoint(D)
                for other in old:
                    if other is path or not S.isdisjoint(other):
                        continue
                    assert set(other).isdisjoint(D)
                    pairs += 1
                blocked.append(D)
            if blocked:
                claimed.update(rng.choice(blocked))
                lost += 1
        assert lost <= len(boundary)
        total += lost
        cut_count += 1
    print("cuts", cut_count, "charged regions", total, "exclusion tests", pairs)


def triples():
    hits = 0
    for a,b in product(range(1,50), repeat=2):
        assert (1+a)+(1+b)-(a+b) == 2
        hits += 1
    rng = Random(34567)
    pairs = 0
    for _ in range(1000):
        size = rng.randrange(3,20)
        triples = [rng.sample(range(size),3) for _ in range(45)]
        B = max(sum(i in t for t in triples) for i in range(size))
        systems = []
        for i,t in enumerate(triples):
            for j,s in enumerate(triples):
                if i != j and len(set(t)&set(s)) >= 2:
                    systems.append(set(t+s))
                    break
        selected = 0
        used = set()
        for arc in systems:
            if arc.isdisjoint(used):
                selected += 1
                used.update(arc)
        assert len(systems) <= selected*6*B*(1+3*B)
        pairs += selected
    print('tripod identities', hits, 'disjoint pairs of triples', pairs)


if __name__ == '__main__':
    detours()
    rank()
    triples()
