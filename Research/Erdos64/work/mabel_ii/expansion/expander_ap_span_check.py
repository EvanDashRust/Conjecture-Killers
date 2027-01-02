"""Finite checks for expander_ap_span.md. Run python -B expander_ap_span_check.py."""
from itertools import combinations
from random import Random


def comparisons():
    rng = Random(281195)
    U = 64
    tests = extra = same = 0
    for _ in range(1000):
        sites = list(range(120))
        rng.shuffle(sites)
        entries = {}
        for t in range(60):
            x,v = sites[2*t:2*t+2]
            p = 1 << rng.randrange(4)
            a = 1 << rng.randrange(4)
            items = [(v+a,v,a,None), (v-a+U,v,a,None)]
            if p<=abs(x-v):
                items.append((x+p if x<v else x-p+U,x,p,v))
            for b,i,w,z in items:
                entries.setdefault(b,[]).append((i,w,z,t))
        for group in entries.values():
            for (i,u,c,owner),(j,w,d,other) in combinations(sorted(group),2):
                assert i<j and owner!=other
                assert c is None or not i<=c<=j
                assert d is None or not i<=d<=j
                price = u+j-i+w
                assert price in (2*u,2*w,U)
                tests += 1
                extra += c is not None or d is not None
                same += c is not None and d is not None
    return tests,extra,same


def conflicts():
    rng = Random(699113)
    trials = sparse = 0
    for n in range(2,45):
        for _ in range(25):
            graph = [set() for _ in range(n)]
            for i in range(n):
                for __ in range(2):
                    j = rng.randrange(n)
                    if i!=j:
                        graph[i].add(j)
                        graph[j].add(i)
            live = set(range(n))
            order = []
            while live:
                v = min(live,key=lambda w:len(live&graph[w]))
                assert len(live & graph[v])<=4
                live.remove(v)
                order.append(v)
            colors = {}
            for v in reversed(order):
                used = {colors[w] for w in graph[v] if w in colors}
                colors[v] = min(set(range(5))-used)
            chosen = max(([v for v in colors if colors[v]==c]
                          for c in range(5)),key=len)
            assert len(chosen)*5>=n
            assert all(j not in graph[i] for i,j in combinations(chosen,2))
            sparse += len(chosen)
            trials += 1
    return trials,sparse


if __name__ == '__main__':
    print('all, one or more extras, two extras', *comparisons())
    print('conflict lists, independent passages', *conflicts())
