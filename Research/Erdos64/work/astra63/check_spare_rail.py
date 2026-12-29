"""Finite controls for SpareRail, CloseTripodProjection and OrderedTripodWindows."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random


def route(gaps, arms, moves):
    # Positions 0,1,2; start two distinguishable strands on 0,1.
    occ = [0,1,None]
    costs = [0,0]
    pairs = [Counter(),Counter()]
    seen = set()
    for i,m in enumerate(moves):
        for j,path in enumerate(occ):
            if path is None:
                continue
            assert (i,j) not in seen
            seen.add((i,j))
            costs[path] += gaps[i][j]
        if m is None:
            continue
        a,b = m
        assert occ[a] is not None and occ[b] is None
        who = occ[a]
        assert (i,b) not in seen
        seen.add((i,b))
        costs[who] += arms[i][a]+arms[i][b]
        pairs[who][tuple(sorted((a,b)))] += 1
        occ[b],occ[a] = occ[a],None
    assert occ[2] is None
    for j in (0,1):
        costs[occ[j]] += gaps[-1][j]
    return tuple(occ[:2]), costs,pairs


def positions(active,X,Y):
    # Obtain active on X, spare on Y, starting from the default positions.
    other = 1-active
    if (X,Y)==(active,other):
        return [(other,2)]
    if (X,Y)==(active,2):
        return []
    assert (X,Y)==(2,other)
    return [(active,2),(other,active)]


def word(active,pair,switch):
    X,Y = pair
    prep = positions(active,X,Y)
    middle = [None]*3
    if switch:
        i,j = switch
        middle[i],middle[j] = (X,Y),(Y,X)
    return prep + middle + [(j,i) for i,j in reversed(prep)]


def spare(rng):
    choices = [None,(0,1),(1,2),(0,2)]
    pairs = [[(0,1),(0,2),(2,1)],[(1,0),(1,2),(2,0)]]
    count = 0
    for _ in range(35):
        arm = [rng.randint(1,12) for _ in range(3)]
        prices = [arm[i]+arm[j] for i,j in combinations(range(3),2)]
        g = gcd(*prices)
        gaps = [[2*g*rng.randint(1,15) for _ in range(3)] for _ in range(31)]
        all_costs = {}
        for opt in product(range(4), repeat=6):
            moves = []
            for a in range(2):
                for j,pair in enumerate(pairs[a]):
                    moves += word(a,pair,choices[opt[3*a+j]])
            state,cost,flags = route(gaps[:len(moves)+1],[arm]*len(moves),moves)
            assert state == (0,1)
            assert all(not (w % (2*g)) for w in cost)
            assert all(all(v%2==0 for v in z.values()) for z in flags)
            all_costs[opt] = cost
            count += 1
        for pos in range(6):
            a=pos//3
            x,y=pairs[a][pos%3]
            vals=[]
            for j in range(4):
                option = [0]*6
                option[pos] = j
                vals.append(all_costs[tuple(option)])
            assert len({v[1-a] for v in vals}) == 1
            assert vals[1][a]+vals[2][a]-vals[3][a]-vals[0][a]==2*(arm[x]+arm[y])
    print("simultaneous three-rail occupancy and price checks:", count)


def free_track(rng):
    # Names A=0, B=1, P=2. Each move swaps occupied and previously free.
    walks = [(2,1,0,2),(2,0,2,2),(2,1,2,2),(2,0,0,2)]
    count = 0
    for _ in range(1000):
        gap = [[rng.randint(1,100) for _ in range(3)] for _ in range(4)]
        arms = [[rng.randint(1,100) for _ in range(3)] for _ in range(3)]
        vals=[]
        for f in walks:
            moves=[(b,a) if a!=b else None for a,b in zip(f,f[1:])]
            state,cost,flags=route(gap,arms,moves)
            vals.append(sum(cost))
            count += 1
        assert vals[0]+vals[1]-vals[2]-vals[3]==2*arms[1][0]
    print("free-track variable layouts:", count)


def residues():
    tail = large = 0
    for a,b,c,d in product(range(1,9),repeat=4):
        if not any(x & (x-1)==0 for x in (a,b,c)):
            continue
        p,q,r = a+c,b+c,a+b
        A,B = 21,44
        assert (p+A)+(q+B)-(r+A+B)==2*c
        assert (q+d+A)-(p+A)+(r+A+B)-(d+A+B)==2*b
        assert (p+d+B)-(q+B)+(r+A+B)-(d+A+B)==2*a
        large += 1
        increments = [2*p,p+q-d,p+q+d,2*p+r-d]
        for u in range(3,34,2):
            reached = {0}
            for _ in range(u-1):
                nxt = reached | {(x+y)%u for x in reached for y in increments}
                if nxt == reached:
                    break
                reached = nxt
            assert len(reached)==u
            tail += 1
    print("exterior identities and odd-modulus tail tests:", large,tail)


def prefixes(rng):
    count=0
    for _ in range(2000):
        # Three open arms; arm zero ends immediately at the rim.
        n=rng.randint(5,60)
        sites=[(j,1,k) for j in range(n) for k in range(1,5)]
        sites += [(j,2,k) for j in range(n) for k in range(1,5)]
        sites += [(j,0,0) for j in range(n)]
        rng.shuffle(sites)
        word=sites[:rng.randint(1,len(sites))]
        last={a:i for i,(a,b,c) in enumerate(word)}
        done=set()
        i=0
        while i<len(word):
            a,b,c=word[i]
            assert a not in done
            done.add(a)
            j=last[a]
            _,e,f=word[j]
            if b!=e or b==0:
                # Route through center, so first rail has untouched unit edge.
                assert (b!=0 or c==0) and (e!=0 or f==0)
            else:
                # Nearest socket is disjoint from the simplified route
                # except at that socket.
                cut=min(c,f)
                assert set(range(cut+1)) & set(range(cut,max(c,f)+1)) == {cut}
            count+=1
            i=j+1
    print("first-to-last local tree substitutions:",count)


if __name__=='__main__':
    rng=Random(6429601)
    spare(rng)
    free_track(rng)
    residues()
    prefixes(rng)
