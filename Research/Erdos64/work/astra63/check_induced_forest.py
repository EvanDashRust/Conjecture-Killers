"""Independent count by enumerating induced forests and selected paths."""
from itertools import combinations, product
from collections import Counter
from check_forest_turns import data, tables, power

assert __debug__
tallies = Counter()


def test(n, edges, complete=True):
    graph = [set() for _ in range(n)]
    for x,y in edges:
        graph[x].add(y)
        graph[y].add(x)
    if max(map(len,graph))>3:
        return
    weighted = [(x,y,1) for x,y in edges]
    _, info, counts = tables(n,weighted)
    left = Counter()
    for h in range(len(counts)):
        left[info[h][0]] += counts[h]
    labels = [k for k in range(1<<n) if k.bit_count()%2==0 and
              all(len(graph[i])<=2 for i in range(n) if k>>i & 1)]
    if not complete:
        labels = [0]+[k for k in labels if k.bit_count()==2][:2]
    dyadic_free = left[0] == 1
    right = Counter()
    maximizing = -1
    largest_fail = -1
    long_count = blocked_long = 0

    def choices(v, available):
        path = [v]

        def extend():
            if len(path)>=2 and power(len(path)+2):
                yield tuple(path)
            for w in graph[path[-1]] & available:
                if w not in path:
                    path.append(w)
                    yield from extend()
                    path.pop()

        yield from extend()

    # Pick the lowest remaining vertex. Either place it in I, or choose
    # a whole path containing it (possibly strictly in the interior).
    catalog = [[] for _ in range(n)]
    all_v = set(range(n))
    for v in range(n):
        for p in choices(v,all_v):
            if p[0]<p[-1]:
                catalog[min(p)].append(p)

    def solve(I,paths):
        nonlocal maximizing, largest_fail, long_count, blocked_long
        _,_,_,isforest,roots = data(n,[e for e in weighted
                                        if e[0] in I and e[1] in I])
        if not isforest:
            return
        sites = [x for p in paths for x in (p[0],p[-1])]
        inside = {i for p in paths for i in p[1:-1]}
        for A in labels:
            if any(A>>i & 1 for i in inside):
                continue
            sending = [x for x in sites if not A>>x & 1]
            y = 0
            for x in I:
                if A>>x & 1:
                    y ^= 1 << roots[x]
            lists = [graph[x]&I for x in sending]
            # Verify the cancellation of ambiguous arrivals.
            forks = [tuple(roots[x] for x in h)+(1,) for h in lists
                     if len(h) == 2]
            fork_forest = data(n,forks)[3]
            accepted = 0
            for links in product(*lists):
                parity = y
                for z in links:
                    parity ^= 1 << roots[z]
                if parity:
                    continue
                accepted += 1
                if A or not dyadic_free:
                    continue
                maximizing = max(maximizing,len(I))
                mapping = dict(zip(sending,links))
                projected = set()
                for p in paths:
                    h = len(p)//2
                    a,b = p[h-1],p[h]
                    E = I|{a,b}
                    if data(n,[e for e in weighted if e[0] in E and e[1] in E])[3]:
                        largest_fail = max(largest_fail,len(I))
                        continue
                    if h==1:
                        for v in p:
                            if len(graph[v]&I)==2:
                                item = (2,tuple(sorted(graph[v]&I)))
                                assert item not in projected
                                projected.add(item)
                    else:
                        blocked_long += 1
                        x, = graph[a]&I
                        z, = graph[b]&I
                        assert roots[x] == roots[z]
                        for end, contact in ((p[0],x),(p[-1],z)):
                            assert mapping[end] != contact
                            assert power(h+1)
                            item = (h+1,tuple(sorted((mapping[end],contact))))
                            assert item not in projected
                            projected.add(item)
                long_count += int(any(len(p)>2 for p in paths))
            assert fork_forest or accepted%2==0
            if fork_forest:
                assert accepted <= 1
            right[A] += accepted

    def generate(available,I,paths):
        if not available:
            solve(I,paths)
            return
        v = min(available)
        generate(available-{v},I|{v},paths)
        for p in catalog[v]:
            if set(p) <= available:
                generate(available-set(p),I,paths+[p])

    generate(all_v,set(),[])
    for A in labels:
        assert left[A]%2 == right[A]%2, (n,edges,A,left[A],right[A])
    if dyadic_free:
        assert 0 <= maximizing and largest_fail < maximizing
        tallies["maximality graphs"] += 1
    tallies["terminal tests"] += len(labels)
    tallies["raw induced choices"] += sum(right.values())
    tallies["blocked long incidences"] += blocked_long
    if not complete:
        print("fixture", n,len(edges),"closed counts", left[0],right[0],
              "max I", maximizing,"long choices",long_count,"blocked",blocked_long)


def main():
    for n in range(1,6):
        pairs = list(combinations(range(n),2))
        for h in range(1<<len(pairs)):
            test(n,[e for i,e in enumerate(pairs) if h>>i&1])
    for mask in (380208,439472):
        test(7,[e for i,e in enumerate(combinations(range(7),2)) if mask>>i&1],
             False)
    test(8,[(i,i^(1<<j)) for i in range(8) for j in range(3)
            if i<(i^(1<<j))],False)
    test(12,[(i,(i+1)%9) for i in range(9)] +
         [(3,9),(9,10),(10,11),(11,4)],False)
    print(sorted(tallies.items()))
    print("OK")


if __name__=="__main__":
    main()
