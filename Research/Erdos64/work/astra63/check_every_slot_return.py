"""Independent finite controls of every_slot_return and collective_slot_returns.

Exhaustive small simple skeletons, numeric interval and count checks.
No assumption that tested skeletons have dyadic-free physical expansions.
"""
from collections import Counter
from itertools import combinations, product
from random import Random


def build(n, edges):
    a = [0]*n
    for x,y in edges:
        a[x] |= 1 << y
        a[y] |= 1 << x
    return a


def reach(a, allowed, seed=None):
    active = (allowed & -allowed) if seed is None else (1 << seed)
    seen = 0
    while active:
        p = active & -active
        seen |= p
        active = (active | a[p.bit_length()-1]) & allowed & ~seen
    return seen


def three(a):
    v = (1 << len(a))-1
    return all(reach(a, v ^ (1 << i) ^ (1 << j)) == v ^ (1 << i) ^ (1 << j)
               for i,j in combinations(range(len(a)),2))


def blocks(a):
    """Standard DFS edge-stack construction, not using terminal pairs."""
    n = len(a)
    tin,lo = [-1]*n, [-1]*n
    stack,out = [], []
    tick = 0
    def visit(x, father):
        nonlocal tick
        tin[x] = lo[x] = tick
        tick += 1
        for y in range(n):
            if y == father or not (a[x] & (1 << y)):
                continue
            edge = (min(x,y),max(x,y))
            if tin[y] < 0:
                stack.append(edge)
                visit(y,x)
                lo[x] = min(lo[x],lo[y])
                if lo[y] >= tin[x]:
                    start = stack.index(edge)
                    out.append(stack[start:])
                    del stack[start:]
            elif tin[y] < tin[x]:
                stack.append(edge)
                lo[x] = min(lo[x],tin[y])
    visit(0,None)
    assert tick == n and not stack
    return out


def opened(a, e, g, count):
    n = len(a)
    mask = (1 << n)-1
    b = a[:]
    for x,y in (e,g):
        b[x] ^= 1 << y
        b[y] ^= 1 << x
    bs = blocks(b)
    parts = [set(x for f in part for x in f) for part in bs]
    bridges = [part[0] for part in bs if len(part)==1]
    large = [sites for sites in parts if len(sites)>=3]
    assert 1 <= len(large) <= 2 and len(bridges) <= 1
    cuts = set()
    for v in range(n):
        m = mask ^ (1 << v)
        left = reach(b,m)
        if left == m:
            continue
        assert reach(b,m ^ left) == m ^ left
        assert v not in e and v not in g
        for x,y in (e,g):
            assert bool(left & (1 << x)) != bool(left & (1 << y))
        cuts.add(v)
    assert len(cuts)==len(bs)-1
    for terminals in (g,e):
        for sites in parts:
            assert len(sites & (cuts | set(terminals))) == 2
        for sites in large:
            assert sites & set(terminals)
    if bridges:
        c = b[:]
        i,j = bridges[0]
        c[i] ^= 1 << j
        c[j] ^= 1 << i
        side = reach(c,mask,i)
        assert reach(c,mask,j) == mask ^ side
        for x,y in (e,g):
            assert bool(side & (1 << x)) != bool(side & (1 << y))
    count[len(large),len(bridges)] += 2


def skeletons():
    graph_count = 0
    count = Counter()
    for n in range(4,7):
        pairs = list(combinations(range(n),2))
        for size in range((3*n+1)//2,len(pairs)+1):
            for edges in combinations(pairs,size):
                a = build(n,edges)
                if min(x.bit_count() for x in a)<3 or not three(a):
                    continue
                graph_count += 1
                for e,g in combinations(edges,2):
                    opened(a,e,g,count)
    assert set(count)=={(1,0),(1,1),(2,0),(2,1)}
    return graph_count, sorted(count.items())


def bands():
    trials = near = future = 0
    rng = Random(6435)
    for _ in range(15000):
        a = rng.randrange(1,500)
        d = rng.randrange(1,100)
        f = rng.randrange(0,60)
        c = rng.randrange(1,24)
        h = f+d
        p = 1 << ((a+h).bit_length()-1)
        if a+h==p or 2*a+c+h >= 2*p:
            continue
        trials += 1
        r = p-a
        assert c <= h-3 and c+f+d+1 <= 2*r < 2*h
        stop = 2*r-c-f-1
        start = 2*p-a-f+1
        assert d<=stop<=2*h and start>=a+c+d+2
        assert start-stop==a+c+2
        if not f:
            assert stop<2*d-2
        for t in (d,stop,stop+1,(stop+start)//2,start-1,start,start+1):
            u = t+f+a
            v = t+f+2*a+c
            hit = (1 << (u-1).bit_length()) <= v
            if not hit:
                assert t<=stop or t>=start
                if t<=stop:
                    near += 1
                else:
                    future += 1
            if stop<t<start:
                assert hit
    assert min(trials,near,future)>0
    return trials,near,future


def ledger():
    R=10**9
    A=10**6*(2*R+2)
    C=16*(A+1)
    # Cross-multiplied positive slope, then the contradictory inequality at 27k.
    assert R > 2*5961*20
    assert 27000*R > 2*13112*R+2*5961*20*27002
    assert 20*(27000+2) < R
    assert 40*10 < R-40
    assert 2*(4*R+4)*C + 2*(2*R+1)+28*(2*R+2) < 10**4*(R+1)*C
    tests=0
    for h in (1,4,5,17,124,10**6,2**720):
        for w in ((2*A+2)*h-1,(2*A+2)*h,(2*A+2)*h+1,
                  (2*A+2)*h*64,10**500*(h+1)):
            tests += 1
            if w <= (2*A+2)*h:
                b = max(1,h//2)
                assert 3*b>=h and b*C>=w
                continue
            G=w-2*h
            D=(G-1)//A
            K=(2*R+2)*D
            assert D>=2*h and G>10**6*K
            assert G*C>=2*A*w
            assert G-2*K > 100*3*K and G-2*K>120*K+3
            assert G//4>120*K
            assert G-K-D-10*K>=G//2
    return tests


def triple():
    # Both adjacent pairs must use equal powers, then the triple cannot fit.
    tests=0
    for scale in (2**20,2**72,2**300):
        powers=[scale << j for j in range(7)]
        for p,q,r in product(powers,repeat=3):
            tests += 1
            if p==q==r:
                assert min(abs(p+q+r-(v<<i)) for v in powers for i in (0,1,2)) >= p
            else:
                for x,y in ((p,q),(q,r)):
                    if x!=y:
                        assert min(abs(x+y-(v<<i)) for v in powers for i in (0,1))>=min(x,y)
    return tests


if __name__ == "__main__":
    n,t = skeletons()
    print("3-connected labelled skeletons through order 6",n)
    print("ordered omissions",sum(v for _,v in t),"by (nonbridge,bridge)",t)
    print("occupied bands, low and high probes",bands())
    print("scale checks",ledger(),"ordered power triples",triple())
