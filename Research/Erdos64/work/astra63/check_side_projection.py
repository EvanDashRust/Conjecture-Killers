"""Finite local controls for side_projection. These do not test the
existence of a dense piece or the asymptotic estimates in that proof.
"""
from itertools import combinations, permutations
from random import Random

rng = Random(641119)


def euler(k):
    # Euler tour of K_{k,k}. Each visit has a different physical turn.
    assert k%2 == 0
    g = [set(range(k,2*k)) for _ in range(k)] + [set(range(k)) for _ in range(k)]
    stack, tour = [0], []
    while stack:
        v = stack[-1]
        if not g[v]:
            tour.append(stack.pop())
        else:
            w = rng.choice(sorted(g[v]))
            g[v].remove(w)
            g[w].remove(v)
            stack.append(w)
    assert tour[0] == tour[-1] and len(tour) == k*k+1
    assert len({tuple(sorted(e)) for e in zip(tour,tour[1:])}) == k*k
    return tour[:-1]


def turn_data(k):
    bins = euler(k)
    q = len(bins)
    visits = [0]*(2*k)
    turns = []
    for u in bins:
        start = visits[u]*8
        visits[u] += 1
        turn = [(u,i) for i in range(start,start+6)]
        if rng.getrandbits(1):
            turn.reverse()
        turns.append(turn)
    assert len(set(sum(turns,[]))) == 6*q
    assert all(z == k//2 for z in visits)
    return turns


def trace(turns, start, n, repeat, part):
    # The preceding omitted turn is used from its last site at the
    # start, the following omitted turn from its first site at the end.
    q = len(turns)
    assert 0 < n < q
    before = turns[start]
    last = turns[(start+n)%q]
    walk = [(part,'A'),(part,'reserve1'),(part,'stub1')]
    # Stub depths can be different on the two sides.
    walk += [(part,t) for t in before[-rng.randrange(2,4):]]
    for i in range(1,n):
        walk += [(part,'ear',(start+i-1)%q)]
        walk += [(part,t) for t in turns[(start+i)%q]]
    walk += [(part,'ear',(start+n-1)%q)]
    walk += [(part,t) for t in last[:rng.randrange(2,4)]]
    walk += [(part,'stub2'),(part,'reserve2'),(part,'B')]
    assert len(set(walk)) == len(walk)
    z0, z1 = ('Z',0), ('Z',0 if repeat else 1)
    return [z0]+walk+[z1]


def shared_tips():
    n = revisits = 0
    for k in (2,4,6,8):
        turns = turn_data(k)
        q = len(turns)
        for start in range(q):
            for j in range(1,q):
                revisits += turns[start][0][0] == turns[(start+j)%q][0][0]
                a = trace(turns,start,j,True,'a')
                assert a[0] == a[-1] and len(set(a)) == len(a)-1
                # A second piece has a disjoint choice of physical bins.
                b = trace(turns,start,j,False,'b')
                c = trace(turns,(start+1)%q,q-j,False,'c')
                cycle = b+c[-2:0:-1]
                assert len(set(cycle)) == len(cycle)
                n += 1
    print("repeated target and two-piece assemblies",n,"same-bin stubs",revisits)


def two_reserves():
    # A G list is a subsequence of the F list. Test first t positions
    # from each end for all deletion patterns, without assuming that a
    # discarded R1 tip survives in G.
    tests = 0
    for n in range(3,13):
        for m in range(2,n+1):
            for sub in combinations(range(1,n+1),m):
                for t in range(1,m//2+1):
                    left = set(range(1,t+1)) | set(sub[:t])
                    right = set(range(n+1-t,n+1)) | set(sub[-t:])
                    assert not (left & right)
                    tests += 1
    print("ordered stub separation",tests)


def end_choices():
    tests = 0
    pairs = [(x,y) for x in range(4) for y in range(5,9)]
    for e,d in permutations(pairs,2):
        if e[0] == d[0]:
            assert e[1] != d[1]
        for u in e:
            for v in d:
                if u == v:
                    continue
                omitted = (set(e)|set(d))-{u,v}
                assert len(omitted) <= 2
                assert all(set(k)&omitted or set(k)=={u,v} for k in [e,d])
                tests += 1
    print("eligible-edge omission tests", tests)


def integer_intervals():
    # Test full coverage as the step index changes. The arc center is
    # doubled in the computation, so odd steps have their true midpoint.
    q, p = 1024, 128
    tests = targets = 0
    for f in (1,3,4,5,6,7,11,15,19):
        for _ in range(50):
            high = [rng.randrange(p,2*p) for _ in range(q)]
            low = [rng.randrange(3,p) for _ in range(q)]
            turn = [rng.randrange(3,10) for _ in range(q)]
            centers = [(2*high[i] if i%2 == 0 else 2*low[i]+f)+2*turn[i]
                       for i in range(q)]
            total = sum(centers)
            bottom, top = (total+9)//10, 3*total//10
            st = arc = switches = 0
            for j,step in enumerate(centers,1):
                start = max(bottom,st//2+1)
                st += step
                if j%2 == 0:
                    switches += 1
                    arc += low[j-1]
                else:
                    arc += high[j-1]
                end = min(top,st//2)
                if start <= end:
                    assert j < q
                    # Additional links, turns and two side arms together.
                    cost = rng.randrange(2,40)
                    lo = arc+cost
                    count = 0
                    for price in (start,end):
                        if lo <= price < lo+(switches+1)*f:
                            chosen,r = divmod(price-lo,f)
                            assert 0 <= chosen <= switches and 0 <= r < f
                            assert lo+chosen*f+r == price
                            count += 1
                    # Small f at this finite q may not absorb all routing
                    # error. In every case with the lemma's bounds both
                    # endpoints must be covered.
                    err = max(abs(2*start-st),abs(2*end-st),
                              abs(2*lo+switches*f-st))
                    if 2*err <= switches*f:
                        assert count == 2
                        tests += 1
                    if count == 2:
                        targets += end-start+1
                    if f >= 7:
                        assert count == 2
                arc += turn[j-1]
    print("centering hypotheses",tests,"covered targets in full slices",targets)


def large_run_starts():
    # Each work ear has low price P, plus f on alternate ears.
    # Every outgoing turn costs 1. Charge the closing routes separately.
    # Use only integers, doubling centers to include half-integers.
    fails_old = good = 0
    for p,q in ((128,16384),(512,65536),(2048,262144)):
        for f in (1,3,4,7):
            center = [0]
            for j in range(1,q+1):
                center.append(center[-1]+2*(p+1)+(f if j%2==0 else 0))
            from bisect import bisect_left
            for side in (2*q,3*q,4*q):
                assert 30*side<=center[-1] and side>q
                for div in range(5,16):
                    b = (div*center[-1]+49)//50
                    for toll in (0,p//2,p):
                        def exact(j):
                            assert 0<j<q
                            minimum = j*p+j-1+toll+side
                            if b < minimum:
                                return False
                            rises,run = divmod(b-minimum,f)
                            return (rises<=j//2 and 0<=run<f
                                    and minimum+rises*f+run == b)
                        old_index=bisect_left(center,2*b)
                        new_index=bisect_left(center,2*(b-side))
                        fails_old += not exact(old_index)
                        assert 4*(2*p+2*f+2) <= (new_index//2)*f
                        assert exact(new_index),(p,q,f,side,b,toll,new_index)
                        good += 1
    assert fails_old
    print("large run starts",good,"uncorrected misses",fails_old,"recentered misses",0)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    shared_tips()
    two_reserves()
    end_choices()
    integer_intervals()
    large_run_starts()
