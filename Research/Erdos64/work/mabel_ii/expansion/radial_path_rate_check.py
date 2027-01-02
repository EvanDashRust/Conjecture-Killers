"""Arithmetic and actual simple path checks for the two-scale transfer."""
from collections import Counter
from fractions import Fraction
import itertools
import random

import networkx as nx


C = Counter()
rng = random.Random(870)


def append(path, piece):
    if path:
        assert path[-1] == piece[0]
        path.extend(piece[1:])
    else:
        path.extend(piece)


def ladder(trial):
    # A selected matched group on one longest path.
    n = rng.randrange(6, 11)
    m = rng.randrange(n*4, n*6)
    x = sorted(rng.sample(range(1, 2*n), n))
    z = sorted(rng.sample(range(m+2, m+2*n+2), n), reverse=True)
    length = z[0]+2
    G = nx.path_graph(length+1)
    p = [rng.randrange(3, min(14, zz-xx)) for xx,zz in zip(x,z)]
    rungs = []
    for i in range(n):
        rung = [x[i]]+[(i,v) for v in range(1, p[i])]+[z[i]]
        nx.add_path(G, rung)
        rungs.append(rung)
    zigzag = []
    for i in range(n):
        if i:
            rail = list(range(zigzag[-1], (z[i]-1 if i%2 else x[i]+1),
                              -1 if i%2 else 1))
            append(zigzag, rail)
        append(zigzag, rungs[i][::-1] if i%2 else rungs[i])
    assert nx.is_simple_path(G, zigzag)
    assert len(zigzag)-1 >= n * min(p)
    C["simple zigzags"] += 1
    if trial < 30:
        T = max(len(path)-1 for path in nx.all_simple_paths(
            G, zigzag[0], zigzag[-1]))
        assert T >= len(zigzag)-1
        assert length == max(len(path)-1 for path in nx.all_simple_paths(G, 0, length))
        C["longest passage checks"] += 1
    savings = [zz-xx-pp for xx, zz, pp in zip(x,z,p)]

    def gain(i,j):
        return 2*(z[i]-x[j])-savings[i]-savings[j]

    def detour(i,j):
        trail = rungs[i][:]
        append(trail, list(range(z[i],z[j]-1,-1)))
        append(trail, rungs[j][::-1])
        assert nx.is_simple_path(G, trail)
        assert len(trail)-1 == x[j]-x[i]+gain(i,j)
        return trail

    for i,j,k in itertools.combinations(range(n), 3):
        assert gain(i,j)+gain(j,k)-gain(i,k) == 2*p[j]
        assert -savings[j]-gain(i,j) == savings[i]-2*z[i]+2*x[j]
        C["three-row gain identities"] += 1
    y = -1
    station = n-1
    G.add_edge(x[station], y)
    possible = list(range(0, station-1,2))
    for bits in itertools.product(range(2), repeat=len(possible)):
        path = [0]
        worth = 0
        for i, bit in zip(possible, bits):
            if bit:
                append(path, list(range(path[-1],x[i]+1)))
                append(path, detour(i,i+1))
                worth += gain(i,i+1)
        append(path, list(range(path[-1],x[station]+1)))
        path.append(y)
        assert nx.is_simple_path(G, path)
        assert len(path)-1 == x[station]+1+worth
        C["independent end accesses"] += 1


def physical_chain():
    # Five honest pieces joined at a common pole or by a fixed path.
    y = -1
    G = nx.Graph()
    positions, transits, left, right = [], [], [], []
    joins = []
    start = 0
    for i in range(5):
        length = rng.randrange(8,16)
        station = rng.randrange(2, length-1)
        positions.append(start)
        rail = list(range(start, start+length+1))
        nx.add_path(G,rail)
        path = [start]+[(i,v) for v in range(1,rng.randrange(3,length))]+[start+length]
        nx.add_path(G,path)
        transits.append([rail, path])
        arm = [rail[station]]+[("arm",i,v) for v in range(rng.randrange(4))]+[y]
        nx.add_path(G,arm)
        left.append(rail[:station]+arm)
        right.append(rail[:station:-1]+arm)
        bridge = rng.randrange(4)
        joins.append(list(range(rail[-1],rail[-1]+bridge+1)))
        nx.add_path(G,joins[-1])
        start = joins[-1][-1]
    for i,j in itertools.combinations(range(5),2):
        for opts in itertools.product(range(2),repeat=j-i-1):
            cycle = right[i][::-1]
            price = (positions[j]-positions[i]+len(right[i])-1
                     -(len(transits[i][0])-1)+len(left[j])-1)
            append(cycle,joins[i])
            for k,bit in enumerate(opts,i+1):
                append(cycle,transits[k][bit])
                append(cycle,joins[k])
                price += len(transits[k][bit])-len(transits[k][0])
            append(cycle,left[j])
            assert cycle[0] == cycle[-1] == y
            assert nx.is_simple_path(G,cycle[:-1])
            assert len(cycle)-1 == price
            C["single physical price cycles"] += 1


def collision():
    records = list(itertools.product(range(120),[1,2,4,8,16]))
    U = 128

    def images(site,price):
        return {site+price,site-price+U}

    for first,second in itertools.combinations(records,2):
        i,p = first
        j,t = second
        if images(i,p) & images(j,t):
            charge = p+t+j-i
            assert charge >= 4 and charge & (charge-1) == 0
            C["two-image collisions"] += 1
        assert len(images(i,p)|images(j,t)) >= 3
        C["paired-offer image bounds"] += 1


def signed_gaps():
    for cap in range(5,18):
        for start in range(1,cap):
            for trial in range(20):
                b = rng.randrange(cap,1000)
                candidates = sorted({0} | set(rng.sample(range(1,b+1),
                                                          min(b,rng.randrange(1,6)))))
                signed = {x+y+z-w for x,y,z,w in itertools.product(candidates,repeat=4)}
                if any(start <= 2*abs(u-v) <= cap
                       for u,v in itertools.combinations(signed,2)):
                    continue
                assert len(signed) <= (1+8*b//cap)*((start+1)//2)
                C["signed-list bounds"] += 1


def exponents():
    for delta in [Fraction(1,j) for j in range(2,32)]:
        p = 1/(1-delta)
        assert p/(p+1) == 1/(2-delta)
        for j in range(1,31):
            q = 1+(1-Fraction(1,2**j))*p
            sigma = (1+p-q)*(1-delta)/4
            theta = min(Fraction(1,10**7),sigma/5000)
            r0 = 1-1000*theta
            r1 = 1-30*theta
            kappa = theta/4
            # Cost of a disjoint family of at most h paths divided by threshold.
            assert q*(1-delta)+delta-(1-sigma) < 1-sigma
            assert r0 > 1-sigma
            assert 1-sigma + 3*theta < 1
            assert 5*theta+3*kappa+r0 < r1
            assert 3*theta+r1 < 5*theta+r1 < 1
            assert (1-delta) < 1/(q-1)
            C["rational exponent choices"] += 1


if __name__ == "__main__":
    for index in range(300):
        ladder(index)
        physical_chain()
    collision()
    signed_gaps()
    exponents()
    for key in sorted(C):
        print(key,C[key])
    print("All checks passed")
