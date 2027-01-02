"""Finite checks of the two five-station counts. Python 3.12 or later."""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx

rng = Random(20270102)
seen = Counter()


def offsets(positions, suffix):
    a,b,c,d,e = positions
    if suffix:
        assert d-c <= b-a and c-b <= e-d
        cycle = [a,b,d,e,c]
        prices = {a:a-b-c+d,b:c-d,c:b-d,d:b-c,e:c+d-b-e}
        assert max(prices.values()) <= 0
    else:
        cycle = [a,b,c,d,e]
        prices = {a:a-b+c-d,b:d-c,c:b-d,d:c-b,e:b-c+d-e}
    assert all(abs(t) <= e-a for t in prices.values())
    pairs = []
    for i,j in zip(cycle, cycle[1:]+cycle[:1]):
        assert prices[i]+prices[j] == -abs(j-i)
        if suffix:
            assert min(prices[i], prices[j]) >= -abs(j-i)
        pairs.append((i,j,prices[i]))
    return pairs


for S in combinations(range(17),5):
    a,b,c,d,e = S
    for suffix in range(2):
        if suffix and (d-c > b-a or c-b > e-d):
            continue
        pairs = offsets(S,suffix)
        assert len(set(pairs)) == 5
        for occ in product(range(2),repeat=5):
            available = dict(zip(S,occ))
            if any(available[i] and available[j] for i,j,_ in pairs):
                continue
            assert any(not (available[i] or available[j]) for i,j,_ in pairs)
            seen["independent bit patterns"] += 1
        seen["suffix quintuples" if suffix else "ordered quintuples"] += 1


def trial(S,B,C,D,suffix):
    a,e = min(S),max(S)
    r = len(B)
    assert r == len(D) and len(C)==(r if suffix else 1)
    R = e-a+2
    U = set()
    counted = Counter()
    bag = []
    for b,c,d in product(B,C,D):
        queries = offsets([a,b,c,d,e],suffix)
        for i,j,x in queries:
            U.add((i,R+x))
            U.add((j,R-x-abs(i-j)))
            counted[i,j,x] += 1
        bag.append(queries)
    assert len(bag) == r**(2+suffix)
    for (i,j,x),n in counted.items():
        if suffix:
            assert n <= (1 if i in B and j in D else r)
        else:
            assert n <= (r if i==e and j==a else 1)
        seen["multiplicity tests"] += 1
    # Build a random maximal feasible price set for every site.
    def window(t):
        if suffix:
            return R-t, R
        return 1,2*R-1-t
    A = {i:set() for i in S}
    choices = [(i,x) for i in S for x in range(1,2*R)]
    rng.shuffle(choices)
    for i,x in choices:
        if all(2*R-x-abs(i-j) not in A[j] for j in S if i!=j):
            A[i].add(x)
    deficit = {}
    for i,j in combinations(S,2):
        t = j-i
        u,v = window(t)
        assert u+v == 2*R-t
        paid = sum(x not in A[i] and 2*R-t-x not in A[j] for x in range(u,v+1))
        assert paid == v-u+1-sum(u<=x<=v for x in A[i])-sum(u<=x<=v for x in A[j])
        deficit[i,j] = deficit[j,i] = paid
        seen["exact reflected intervals"] += 1
    assert 5*max(deficit.values())>=r
    if suffix:
        charge = r*sum(deficit[a,b] for b in B) + r*sum(deficit[d,e] for d in D)
        charge += sum(deficit[b,d] for b,d in product(B,D))
        charge += r*sum(deficit[e,c]+deficit[c,a] for c in C)
    else:
        c, = C
        charge = sum(deficit[a,b]+deficit[b,c] for b in B)
        charge += sum(deficit[c,d]+deficit[d,e] for d in D)+r*deficit[e,a]
    missing = sum(R+x not in A[i] and R-x-abs(i-j) not in A[j]
                  for queries in bag for i,j,x in queries)
    assert len(bag) <= missing <= charge <= 5*len(bag)*max(deficit.values())//r
    seen["finite prefix and suffix bills"] += 1


for r in range(1,13):
    for _ in range(5):
        S = sorted(rng.sample(range(2,4*r+12),2*r+3))
        trial(S,S[1:1+r],S[1+r:2+r],S[2+r:-1],0)
        middle = sorted(rng.sample(range(5*r,10*r),3*r))
        trial([0]+middle+[15*r],middle[:r],middle[r:2*r],middle[2*r:],1)

# Verify that any available edge at the target yields an actual physical cycle.
for S in combinations(range(8),5):
    pairs = offsets(S,False)
    for i,j,x in pairs:
        R = 16
        a = R+x
        b = R-x-abs(i-j)
        G = nx.path_graph(8)
        left = [i]+[("l",k) for k in range(a-1)]+["q"]
        right = [j]+[("r",k) for k in range(b-1)]+["q"]
        nx.add_path(G,left)
        nx.add_path(G,right)
        cyc = list(range(min(i,j),max(i,j)+1))
        if j<i:
            left,right = right,left
        cyc += right[1:]+left[-2:0:-1]
        assert len(set(cyc)) == len(cyc) == 2*R
        assert all(G.has_edge(u,v) for u,v in zip(cyc,cyc[1:]+cyc[:1]))
        seen["physical cycle lifts"] += 1

for name in sorted(seen):
    print(name,seen[name])
