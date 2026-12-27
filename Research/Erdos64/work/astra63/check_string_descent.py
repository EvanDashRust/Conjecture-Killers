"""Finite controls for reallocated_joins and string_trade, Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from check_rigid_connector import edge, cycles, paths

assert __debug__
counts = Counter()


def build(kinds, bits, internal):
    """A paid join is 1. These synthetic graphs have squares."""
    if internal:
        assert len(bits) == len(kinds)-1
        bits = (0,) + bits + (0,)
    assert len(bits) == len(kinds)+1
    g = [set(), set()]

    def fresh():
        g.append(set())
        return len(g)-1

    def diamond(x,y):
        a,b = fresh(),fresh()
        for i,j in ((x,a),(x,b),(a,b),(a,y),(b,y)):
            edge(g,i,j)

    last = 0
    for j,kind in enumerate(kinds):
        x = last
        if bits[j]:
            x = fresh()
            edge(g,last,x)
        y = 1 if j+1==len(kinds) and not bits[-1] else fresh()
        if kind=='D':
            diamond(x,y)
        else:
            assert kind=='P'
            for _ in range(2):
                a,b = fresh(),fresh()
                edge(g,x,a)
                diamond(a,b)
                edge(g,b,y)
        last = y
    if bits[-1]:
        edge(g,last,1)
    assert all(len(a)>=3 for a in g[2:])
    ports = {len(p)-1 for p in paths(g,0,1)}
    # An exterior diamond with its internal edge subdivided at q.
    a,b,q = fresh(),fresh(),fresh()
    for i,j in ((0,a),(0,b),(a,q),(q,b),(a,1),(b,1)):
        edge(g,i,j)
    assert len(g[q]) == 2 and all(len(a)>=3 for a in g[:q])
    return (len(g),sum(map(len,g))//2), ports, {len(c) for c in cycles(g)}


def reallocations():
    for internal in (False,True):
        for k in range(1,5):
            for pos,old in product(range(k),'DP'):
                kinds = ['D']*k
                kinds[pos] = old
                b = k-1 if internal else k+1
                for bits in product((0,1),repeat=b):
                    z = b-sum(bits)
                    # In D keep a two-edge path. In P take just one
                    # branch, a retained diamond with two leads.
                    r = int(old=='P')
                    t = 2
                    if t-r>=z:
                        continue
                    before = build(kinds,bits,internal)
                    new = ['D']*(k-1+r)
                    newlen = b-1+r
                    for paid in combinations(range(newlen),sum(bits)+t):
                        after = build(new,tuple(int(i in paid) for i in range(newlen)),internal)
                        assert after[0]<before[0]
                        assert after[1]<=before[1] and after[2]<=before[2]
                        assert before[0][0]-after[0][0] == (1 if old=='D' else 4)
                        counts['internal' if internal else 'with endpoints'] += 1


def interval(i,candidates):
    low,high = Q(0),Q(1)
    a,c,e = i
    for u,v,w in candidates:
        t = (c-e)*u-(v-w)*a
        r = w*a-e*u
        if t>0:
            high = min(high,Q(r,t))
        elif t<0:
            low = max(low,Q(r,t))
        elif r<0:
            return None
    return (low,high) if low<=high else None


def det(mat):
    if len(mat)==1:
        return mat[0][0]
    return sum((-1)**j*a*det([w[:j]+w[j+1:] for w in mat[1:]])
               for j,a in enumerate(mat[0]))


def trade(candidates, frequent):
    B = max(i[1] for i in candidates)
    cols = [(a,-c,-e) for a,c,e in candidates]+[(-a,c,e) for a,c,e in frequent]
    for k in (1,2,3):
        for chosen in combinations(cols,k):
            for eq in combinations(range(3),k):
                mat = [[v[j] for v in chosen] for j in eq]
                D=det(mat)
                if not D:
                    continue
                coeff=[det([w[:j]+[1]+w[j+1:] for w in mat])*(1 if D>0 else -1)
                       for j in range(k)]
                if min(coeff)<0:
                    continue
                gain = [sum(x*v[i] for x,v in zip(coeff,chosen)) for i in range(3)]
                if min(gain)<=0:
                    continue
                assert max(coeff)<=6*B*B
                return chosen, coeff, gain
    return None


def check_cones():
    # Abstract triples only. No claim that they are realizable.
    data = [(5,22,12),(5,18,18),(5,19,14),(4,14,11),(6,22,15),(3,15,9)]
    for j in range(1,len(data)+1):
        for a in combinations(data,j):
            for h in (1,2,3):
                for b in combinations(a,h):
                    I=[interval(i,a) for i in b]
                    ok=all(I) and max(r[0] for r in I)<=min(r[1] for r in I)
                    assert ok == (trade(a,b) is None)
                    counts['dual' if ok else 'trade'] += 1
    assert interval(data[0],data[:3]) and interval(data[1],data[:3])
    assert trade(data[:3],data[:2])
    gain=[21*data[2][j]-10*(data[0][j]+data[1][j]) for j in range(3)]
    assert gain==[5,-1,-6]


if __name__=='__main__':
    reallocations()
    check_cones()
    for k,v in sorted(counts.items()):
        print(k,v)
    print('PASS layouts and synthetic ratio tests only')
