"""Finite local checks for the linear terminal argument.

We test modular bin multiplicity, narrow-prefix exposure and absolute
change arithmetic. These checks do not assert a bound at a concrete N.
"""
from itertools import combinations, product
from math import gcd
from random import Random


def check_bins():
    checks = 0
    for g in range(2, 125):
        g0 = g // gcd(g, 2)
        w = (g + 7)//8
        for a in range(0, w):
            for j in range(a+1, w):
                for k in range(j+1, w):
                    for b in range(g, g+w):
                        # The first of the three sources uses a,b.
                        # Each subsequent one can reach strictly past b.
                        assert a < j < b and a < k < b
                        assert (b-j) % g0 or (b-k) % g0
                        checks += 1
    return checks


def path_lengths(b, supports):
    # Weighted stars added to a line 0,...,b. Each star contains a
    # single internal branch point with private legs to its contacts.
    graph = [[] for i in range(1+b+len(supports))]
    def edge(x, y, w):
        graph[x].append((y,w))
        graph[y].append((x,w))
    for i in range(b):
        edge(i, i+1, 1)
    for i, row in enumerate(supports):
        for x, w in row.items():
            edge(x, b+1+i, w)
    stack = [(0,1,0)]
    while stack:
        at, used, length = stack.pop()
        if at == b:
            yield length
            continue
        for x, w in graph[at]:
            if not (used >> x & 1):
                stack.append((x, used | (1 << x), length+w))


def check_prefixes():
    rng = Random(3601)
    valid = tested = exposed = 0
    for _ in range(25000):
        b = rng.randrange(4, 16)
        p = rng.randrange(2, b)
        # Force a genuine old-end bypass. Some have other internal
        # contacts, or reach beyond the proposed prefix as well.
        w = rng.randrange(1,p)
        root = {0:w, p:p-w}
        for _ in range(rng.randrange(3)):
            v = rng.randrange(1,b+1)
            if v != p:
                root[v] = rng.randrange(1,4)
        supports = [root]
        for _ in range(rng.randrange(4)):
            x,y = sorted(rng.sample(range(b+1), 2))
            if x+1==y:
                continue
            d = rng.randrange(2, y-x+1)
            c = rng.randrange(1,d)
            supports.append({x:c, y:d-c})
        costs = set(path_lengths(b, supports))
        if max(costs) != b:
            continue
        valid += 1
        s = b-min(costs)
        # Force the short-contact bound for every prefix from the left,
        # not just for the initially selected chord.
        for i,C in enumerate(supports):
            if 0 not in C:
                continue
            for t in C:
                if not 0 < t < b:
                    continue
                tested += 1
                own = {a for a in C if 0 < a < t}
                assert len(own) <= 3*s
                exposed += len(own)
                for j,R in enumerate(supports):
                    if j != i and max(R)>t:
                        assert all(t-a <= s for a in R if 0<a<t)
    return valid, tested, exposed


def check_contact_indices():
    count = 0
    for S in range(3, 20):
        for delta in range(1, S):
            b = S-delta
            approaches = [(j,i,w) for i in range(1,b) for j in range(1,S)
                          for w in range(1,delta//2+1) if w<=j-i<=delta-w]
            for (j,i,w), (jj,ii,ww) in combinations(approaches, 2):
                if j == jj:
                    assert (j-i != jj-ii) or i==ii
                elif abs(i-ii)+w+ww <= abs(j-jj):
                    assert ((j-i)-(jj-ii))*(j-jj)>0
                count += 1
    return count


def check_prices():
    count = 0
    for b in range(1,32):
        for p,u in product(range(1, 100), range(100)):
            if 8*p < b:
                continue
            fixed = p/200
            diameter = fixed + max(0, u-b)
            top = p+u
            assert diameter*1800 >= top-1e-8
            for span in (1,top//2+1,top,2*top,3*top):
                assert max(abs(span-top),abs(span-top+diameter))*7200 >= span-1e-8
            count+=1
    return count


def check_signed_gains():
    # Nonconstant through lengths nested along a fair-side selection.
    count=0
    for jumps in product(range(1, 4), repeat=6):
        x=[0]
        y=[50]
        for u,v in zip(jumps[0::2], jumps[1::2]):
            x.append(x[-1]+u)
            y.append(y[-1]-v)
        for drops in product(range(4),repeat=3):
            err = [sum(drops[i:]) for i in range(4)]
            M = [b-a+d for a,b,d in zip(x,y,err)]
            G = []
            for i,j in ((0,1),(2,3)):
                val = M[i]+M[j]+y[i]-y[j]-x[j]+x[i]
                assert val == 2*(y[i]-x[j])+err[i]+err[j]
                G.append(val)
            assert 0 < G[0]-G[1] <= 2*(M[0]-M[3])
            count+=1
    return count


if __name__=="__main__":
    print("modular_bin_triples", check_bins())
    print("valid_stars_prefixes_extra_contacts", *check_prefixes())
    print("intermediate_label_indices", check_contact_indices())
    print("spoke_diameters", check_prices())
    print("nonconstant_nested_gains", check_signed_gains())
