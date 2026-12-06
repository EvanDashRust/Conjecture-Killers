"""Mixed unit hexagon ring spin formula checked against actual elementary cycles."""

from collections import Counter


def signature(k):
    balanced = {0, 3, 6}
    c = [int(i not in balanced) for i in range(k)]
    return balanced, c


def realize(k, balanced, c):
    adj = [set() for _ in range(2*k)]
    def edge(u,v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    for i in range(k):
        edge(2*i,2*i+1)
    for i in range(k):
        nxt = (i+1) % k
        for x in (0,1):
            a,b = 2*i+x, 2*nxt+(x^c[nxt])
            length = 2 if i in balanced else 1+2*x
            for _ in range(length-1):
                w = len(adj)
                adj.append(set())
                edge(a,w)
                a = w
            edge(a,b)
    return adj


def cycle_hist(adj):
    hist = Counter()
    for start in range(len(adj)):
        def visit(v, mask, length):
            for w in adj[v]:
                if w == start and length >= 3:
                    hist[length] += 1
                elif w > start and not (mask >> w & 1):
                    visit(w,mask | 1 << w,length+1)
        visit(start,1 << start,1)
    assert all(n % 2 == 0 for n in hist.values())
    return Counter({k:n//2 for k,n in hist.items()})


def spin_hist(k, balanced, c):
    # An ordinary fixed start/finish spin transfer counts even very large rings.
    hist = Counter()
    for first in (0,1):
        menus = {(first,2 if 0 in balanced else 1+2*first):1}
        for i in range(1,k):
            nxt = Counter()
            for (old,cost),count in menus.items():
                for bit in (0,1):
                    length = 2 if i in balanced else 1+2*bit
                    nxt[bit,cost+length+(old^bit^c[i])] += count
            menus = nxt
        for (last,cost),count in menus.items():
            hist[cost+(last^first^c[0])] += count
    return hist


def extrema(k, balanced, c):
    types = [i not in balanced for i in range(k)]
    if all(not t for t in types):
        parity = sum(c) % 2
        return 2*k+parity,3*k-((k-parity) % 2)
    first = types.index(True)
    groups, parity = [], 0
    for j in range(1,k+1):
        i = (first+j) % k
        parity += c[i]
        if types[i]:
            groups.append((j-sum(l for l,_ in groups),parity % 2))
            parity = 0
    # For groups of length 1 (two adjacent U sites) the discrepancy is fixed.
    z = len(balanced)
    small = k+z+sum(p for _,p in groups)
    big = 3*k-z+sum(l-((l-p) % 2) if l>1 else p for l,p in groups)
    return small,big


def theta_chain(b, protected=None):
    """Physical theta(3,3,3)'s glued at consecutive middle unit edges."""
    adj = [set() for _ in range(2*(b+1))]
    def edge(u,v):
        assert v != u and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    for j in range(b+1):
        edge(2*j,2*j+1)
    for j in range(b):
        p,q,h,z = range(len(adj),len(adj)+4)
        adj.extend(set() for _ in range(4))
        for end in (2*j,2*j+2):
            edge(p,end)
            edge(q,end+1)
        if j != protected:
            edge(p,h)
            edge(h,z)
            edge(z,q)
    return adj


def simple_path_lengths(adj,s,t):
    seen = set()
    def dfs(v,mask,d):
        if v == t:
            seen.add(d)
            return
        for w in adj[v]:
            if not mask >> w & 1:
                dfs(w,mask | 1 << w,d+1)
    dfs(s,1<<s,0)
    return seen


def small_mixed_extrema():
    trials = filled = 0
    for k in range(3,7):
        for mask in range(1<<k):
            balanced = {i for i in range(k) if mask >> i & 1}
            adjacent = any((i+1)%k in balanced for i in balanced)
            for signature_mask in range(1<<k):
                c = [(signature_mask>>i) & 1 for i in range(k)]
                hist = spin_hist(k,balanced,c)
                lo,hi = extrema(k,balanced,c)
                assert (min(hist),max(hist)) == (lo,hi)
                trials += 1
                if adjacent:
                    assert set(hist) == set(range(lo,hi+1,2))
                    filled += 1
    print('all labelled mixed words/orders 3..6:',trials,'exact extrema;',filled,'adjacent-balanced interval checks')


def main():
    for k in (9,17,33,65):
        balanced,c = signature(k)
        hist = spin_hist(k,balanced,c)
        assert (min(hist),max(hist)) == extrema(k,balanced,c) == (2*k,4*k-6)
        assert all(n & (n-1) for n in hist)
        assert sum(hist.values()) == 2**k
        if k == 9:
            complete = hist.copy()
            for j in range(1,k):
                complete[4*j+2] += k
            if sum(c) % 2:
                complete[4*k] += 1
            graph = realize(k,balanced,c)
            assert cycle_hist(graph) == complete
            print("direct 36-vertex physical ring cycles",sorted(complete.items()))
        print("rings",k,"unbalanced turns",k-3,"exact winding min/max",min(hist),max(hist))
    for b in range(1,21):
        for s in (0,1):
            values = {2*b+3*t+u for t in range(b+1) for u in range(b+2)
                      if (t+u) % 2 == s}
            assert values == set(range(2*b+s,6*b+s+1,2))
    print("theta runs through 20 checked with both external phases")
    for b in range(1,6):
        for protected in [None,*range(b)]:
            g = theta_chain(b,protected)
            for s in (0,1):
                tmax = b - int(protected is not None)
                true = simple_path_lengths(g,0,2*b+s)
                predicted = {2*b+3*t+u for t in range(tmax+1) for u in range(b+2) if (t+u)%2 == s}
                assert true == predicted, (b,s,protected,true,predicted)
                assert set(range(2*b+s,2*b+s+4*tmax+1,2)) <= true
    print('physical DFS on all theta-runs of 1..5 cells, both tip phases, with/without any single third-arm deletion: passed')
    small_mixed_extrema()


if __name__ == "__main__":
    main()
