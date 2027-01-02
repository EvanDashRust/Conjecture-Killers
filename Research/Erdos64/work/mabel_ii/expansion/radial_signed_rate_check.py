"""Independent finite tests for signed-distance scaling and the ladder restriction."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import math
import random
import networkx as nx

rng = random.Random(872)
counts = Counter()


def rate_checks():
    for j in range(1,40):
        for d in (Fraction(1,j+1), 1-Fraction(1,j+1)):
            p = 1/(1-d)
            a = 1/(1+p)
            assert p/(1+p) == 1/(2-d)
            assert (2*(1-a)-1)/(2*(1-a)) == d/2
            for k in range(2,20):
                e = min(Fraction(1,10000), a/1000,
                        (Fraction(1,2)-a)/200)/k
                beta = 1-a-100*e
                u = a+20*e
                assert beta > Fraction(1,2)
                assert u*(1+e) < 1-beta
                assert p*u*(1-e) > beta + 2*e*u
                assert u*(1-e) + beta*d > beta+2*e*u
                assert (math.ceil(p+3)-1)*u > beta
                assert (1-e)*(1+e/100) < 1
                assert beta < p/(p+1)
                counts["rational margin tests"] += 1


def interpolation():
    # Normalized nonnegative menus containing zero and generating the integers.
    for _ in range(300):
        B = rng.randrange(3,14)
        lists = []
        for _ in range(12):
            words = set(rng.sample(range(2,B+1), rng.randrange(1,B)))
            words.add(0)
            if math.gcd(*words) != 1:
                words.add(1)
            lists.append(words)
        q = rng.randrange(2,8*B+1)
        X = {0}
        for A in lists:
            K = {x-y for x in A for y in A}
            D = {(x+y+z)%q for x in K for y in K for z in K}
            Y = {(x+y)%q for x in X for y in A}
            if 2*len(X) <= q:
                assert 60*(len(Y)-len(X)) >= min(len(X),len(D))
                counts["residue growth steps"] += 1
            X = Y
        side = []
        for group in [lists[::2],lists[1::2]]:
            X = {0}
            for A in group:
                m = max(A)
                Y = {x+y for x in X for y in A}
                if len({x%m for x in X}) == m:
                    assert len(Y)-len(X) >= m
                    counts["interpolation width steps"] += 1
                X = Y
            side.append(X)
        U,V = side
        defects = max(U)+max(V)+2-len(U)-len(V)
        if min(max(U),max(V)) > defects:
            sums = {x+y for x in U for y in V}
            assert all(x in sums for x in range(defects,max(U)+max(V)-defects+1))
            counts["actual sum intervals"] += 1


def attach(route, piece):
    if route:
        assert piece[0] == route[-1]
        route += piece[1:]
    else:
        route += piece


def check_chain():
    # One last label per rung is a folded stale rail contact. Its only
    # eligible arm has price three, so all powered ends restore to y.
    rows = rng.randrange(6,11)
    base = nx.path_graph(10*rows+2)
    y = -1
    stale = 0
    raw = []
    for i in range(rows):
        x = 1+3*i
        w = 10*rows-3*i
        rung = [x,(i,0),(i,1),(i,2),w]
        nx.add_path(base,rung)
        true_arm = [(i,1),(i,3),y]
        old_arm = [(i,0),(i,4),(i,5),stale]
        nx.add_path(base,true_arm)
        nx.add_path(base,old_arm)
        F = nx.Graph()
        for path in [rung,true_arm,old_arm[:-1]+[y]]:
            nx.add_path(F,path)
        for route in nx.all_simple_paths(nx.subgraph_view(
                F,filter_node=lambda u: u!=y),x,w):
            for vertex in route:
                for arm in nx.all_simple_paths(F,vertex,y):
                    if set(arm[1:]) & set(route):
                        continue
                    price = len(arm)-1
                    if price & (price-1):
                        counts["nonpower stale approaches"] += 1
                        continue
                    assert arm == true_arm
                    counts["powered restored approaches"] += 1
        raw.append((rung,true_arm))
    indices = sorted(rng.sample(range(rows),rng.randrange(4,rows+1)))
    Q = []
    starts = []
    for j,i in enumerate(indices):
        step,arm = raw[i]
        if j%2:
            step = step[::-1]
        if j:
            direction = 1 if step[0]>Q[-1] else -1
            attach(Q,list(range(Q[-1],step[0]+direction,direction)))
        attach(Q,step)
        starts.append((len(Q)-3,arm))
    assert nx.is_simple_path(base,Q)
    counts["selected-row zigzags"] += 1
    for (j,arm1),(k,arm2) in combinations(starts,2):
        cycle = arm1[::-1]
        attach(cycle,Q[j:k+1])
        attach(cycle,arm2)
        assert cycle[0] == cycle[-1] == y
        assert nx.is_simple_path(base,cycle[:-1])
        assert stale not in cycle
        counts["cycles at a single true label"] += 1


if __name__ == "__main__":
    rate_checks()
    interpolation()
    for _ in range(250):
        check_chain()
    for k in sorted(counts):
        print(k,counts[k])
    print("All checks passed")
