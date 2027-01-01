"""Checks of the short-exit pair argument, the mixed countermodel and the
announced exponent arithmetic. Uses independent vertex-simple cycle tests.
"""
from itertools import combinations, product
from random import Random

import networkx as nx


def reserved_ends():
    # Enumerate the two available exits at each of two neighboring stations.
    # Give each of six labels a concrete alternative. All choices between
    # stations are independent, never the two alternatives of one station.
    selected = 0
    tests = 0
    for u,v in product(combinations(range(6),2),repeat=2):
        choices = [(i,j) for i in u for j in v if i!=j]
        assert len(choices)>=2
        for i,j in choices:
            assert i in u and j in v and i!=j
            selected+=1
        tests+=1
    print("Two-exit pairs",tests,"legal oriented assignments",selected)


def pairing_circuits():
    rng = Random(3891551)
    trials = lifts = doubles = 0
    for _ in range(600):
        # Private turned records with disjoint starts and some zero stems.
        n = rng.randrange(2,8)
        k = rng.randrange(3,12)
        choices = list(range(n))
        paths = []
        terminals = nx.MultiGraph()
        for i in range(k):
            s = sorted(rng.sample(choices,2))
            t = sorted(rng.sample(choices,2))
            first,last = rng.choice([(x,y) for x in s for y in t if x!=y])
            terminals.add_edge(first,last,key=i)
            paths.append([first]+[(i,j) for j in range(rng.randrange(5,12))]+[last])
        assert all(s[0]!=s[-1] for s in paths)
        trials+=1
        for c in nx.simple_cycles(terminals):
            ids = []
            for u,v in zip(c,c[1:]+c[:1]):
                ids.append(next(j for j in terminals[u][v].keys() if j not in ids))
            g = nx.Graph()
            flags = set()
            for j in ids:
                p = paths[j]
                nx.add_path(g,p)
                flags.add(frozenset(p[1:3]))
                flags.add(frozenset(p[-3:-1]))
            assert len(ids)>=2 and len(flags)==2*len(ids)
            assert nx.is_connected(g) and all(d==2 for _,d in g.degree())
            assert all(g.has_edge(*tuple(e)) for e in flags)
            if len(ids)==2:
                doubles+=1
            lifts+=1
    assert doubles>0
    print("Paired projections",trials,"actual circuit lifts",lifts,
          "including double edges",doubles)


def pow2(x):
    return 1 << (x-1).bit_length()


def contains_power(a,b):
    return pow2(a)<=b


def two_hubs():
    tested = mixed = sums = 0
    for m in [10,12,14,18,20,24,30,42]:
        y,z = m,m+1
        g = nx.cycle_graph(m)
        for i in range(m):
            g.add_edge(i,m+i%2)
        assert nx.node_connectivity(g)==3
        opened = g.copy()
        opened.remove_edge(m-1,0)
        assert max(nx.core_number(opened).values())==2
        shapes = set()
        for c in nx.simple_cycles(g):
            a = 2*int(y in c)
            b = 2*int(z in c)
            steps = sum(u<m and v<m for u,v in zip(c,c[1:]+c[:1]))
            assert len(c)==steps+a+b
            shapes.add((a,b,steps))
            tested+=1
            if a==b==2:
                mixed+=1
        assert (2,2,2) in shapes
        q = pow2(m*m)
        h = q//2-2*m
        p = m*q+h
        r = pow2(16*m*p)
        k = r//2-4*p
        assert h>=1 and k>=1 and 2*h+m<q and 2*k+2*p+m<r
        for a,b,steps in shapes:
            # Each period is an entire interval. Sum the interval endpoints
            # exactly over *all* combinations of period numbers.
            for i in range(a,m*a+1):
                for j in range(b,m*b+1):
                    small = steps+i*q+j*r
                    assert not contains_power(small,small+a*h+b*k)
                    sums+=1
    print("Two-hub skeletons 8, circuits",tested,"using both hubs",mixed,
          "complete interval sums",sums)


def stage_bounds():
    # Base-two version with L=2^j. Test one concrete induction comparison
    # by integer exponents, including the boundary before the final call.
    cases = 0
    for d,j in product(range(2,12),range(14,24)):
        L = 2**j
        log_lambda = j*(10+2*d)
        rounds = L//(30*log_lambda)
        assert rounds>0
        for k in (0,max(0,rounds-1),rounds):
            log_r = L//2-4*k*log_lambda
            assert 3*log_r>=L
            assert (log_r-3*log_lambda-3)*4 >= L
            assert (log_r-2*log_lambda-1)>2*j
        assert log_lambda>=2*j+3
        # At least L^2 / (240 log Lambda) logarithmic gain.
        assert rounds*L//4*240*log_lambda>=L**2
        cases+=1
    print("Integer exponent checks",cases)


if __name__=="__main__":
    assert __debug__
    reserved_ends()
    pairing_circuits()
    two_hubs()
    stage_bounds()
