"""Small independent controls for the extra-run and deepest-bridge proofs.

Every path in this file is a list of actual vertices. The finite graphs
demonstrate pricing and disjointness only. None is a witness to #64.
"""
from itertools import combinations, product
from random import Random

rng = Random(640103)


def interval(x,y):
    s = 1 if y >= x else -1
    return list(range(x,y+s,s))


def add(walk,segment):
    assert walk[-1] == segment[0]
    walk.extend(segment[1:])


def link(u,v,k,key):
    assert k > 0
    return [u]+[(key,j) for j in range(1,k)]+[v]


def connector(top, other, i, target, selected, prices):
    walk = [top[i]]
    on_top = True
    for k in selected:
        a,b = (top[k],other[k]) if on_top else (other[k],top[k])
        add(walk,interval(walk[-1],a))
        add(walk,link(a,b,prices[k],('main',k)))
        on_top = not on_top
    assert on_top
    add(walk,interval(walk[-1],target))
    assert len(walk)==len(set(walk))
    return walk


def geometry():
    counts = [0,0,0]
    for n in range(8,19,2):
        i = n//2
        x = [4*j for j in range(n)]
        w = [10*n-5*j for j in range(n)]
        prices = [w[j]-x[j]-rng.randrange(4) for j in range(n)]
        for r in range(0,i-1,2):
            for selected in combinations(range(1,i-1),r):
                for f in (1,3,4,6):
                    for d in (x[i]-3,x[i]-1,x[i]+1,x[i]+3):
                        for step in range(f):
                            a = connector(x,w,0,d,selected,prices)
                            add(a,link(d,w[i],5+step,'extra'))
                            add(a,interval(w[i],w[-1]))
                            assert len(a) == len(set(a))
                            counts[0] += 1
                    for d in (w[i]-4,w[i]-1,w[i]+1,w[i]+4):
                        left,right = max(d,w[i]),min(d,w[i])
                        for step in range(f):
                            a = connector(w,x,0,left,selected,prices)
                            add(a,link(left,right,4+step,'extra'))
                            add(a,interval(right,w[-1]))
                            assert len(a) == len(set(a))
                            counts[1] += 1
                    for gap in range(3):
                        a = [10*n+5]
                        add(a,link(a[-1],w[0],3,'first'))
                        add(a,connector(w,x,0,w[-1],selected,prices))
                        add(a,link(w[-1],10*n+5+gap,2+f,'last'))
                        add(a,interval(a[-1],a[0]))
                        assert a[0] == a[-1] and len(a)==len(set(a))+1
                        counts[2] += 1
    print("X, near Y, external route checks", *counts)


def turns():
    # t is a pole price. The abstract terminal is identified with
    # the center for e=1, but the physical arm still has t edges.
    tests = 0
    for e in product((1,2),repeat=3):
        for t in product(range(1,9),repeat=3):
            abstract, physical = [], []
            for i in range(3):
                r = 'right' if e[i]==1 else ('r',i)
                a,b = ('a',i),('p',i)
                branch = ['left',a]
                add(branch,link(a,r,t[i],('pole',i)))
                if e[i] == 2:
                    branch.append('right')
                abstract.append(branch)
                arm = link('common',a,e[i],('access',i))
                add(arm,link(a,b,t[i],('real',i)))
                physical.append(arm)
                assert len(branch) == len(arm)
            for i,j in combinations(range(3),2):
                cycle = abstract[i]+abstract[j][-2:0:-1]
                assert len(cycle)==len(set(cycle))
                route = physical[i][::-1]+physical[j][1:]
                assert len(route)==len(set(route))
                assert len(route)-1==len(cycle)==e[i]+e[j]+t[i]+t[j]
                tests += 1
    print("three-spoke price transfers",tests)


def groups():
    cases = 0
    for _ in range(3000):
        # Use logarithmic indices directly. At most one occurrence
        # for each opening index at a given tail.
        n = rng.randrange(3,70)
        p = [rng.randrange(2,40) for _ in range(n)]
        q = [rng.randint(2*k+1,k**3) for k in p]
        active = [i for i in range(n) if min(q)>p[i]]
        rng.shuffle(active)
        for a in range(0,len(active)-2,3):
            t = active[a:a+3]
            R = max(p[i] for i in t)
            assert all(R < q[i] <= p[i]**3 for i in t)
            cases += 1
    print("nonexposed triples",cases)


def correction():
    total = 0
    for f in range(1,15):
        for k in range(1,12):
            # The selected prices have *unmatched* residues at the ends.
            path = sorted({0,k*f}|{j*f+rng.randint(0,f-1) for j in range(k)}
                          |{j*f for j in range(k)})
            for start in range(1,2*f+1):
                full = {p+z for p in path for z in range(start,start+f)}
                assert full == set(range(start,start+(k+1)*f))
                total += 1
    print("extra-run fillings",total)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    geometry()
    turns()
    groups()
    correction()
