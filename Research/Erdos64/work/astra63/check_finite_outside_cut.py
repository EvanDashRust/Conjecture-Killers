"""Small checks of the extremal divisor and DFS cut in finite_outside_cut.
No graph-length inference, no numerical value for the cutoff."""
from itertools import combinations
from collections import Counter
from math import gcd
from random import Random

reports = Counter()
rng = Random(640158)

def optimize(A):
    k = [len(x)-1 for x in A]
    d = [gcd(*x) for x in A]
    K = sum(k)
    H = max(max(x) for x in A)
    best = -1
    for t in range(1,1<<len(A)):
        L = [i for i in range(len(A)) if t>>i&1]
        val = sum(k[i] for i in L)
        g = gcd(*(d[i] for i in L))
        if g*val*val > best:
            opt,L0,G = val,L,g
            best = g*val*val
    assert opt*opt*G >= K*K
    assert G*K*K <= (len(A)*H)**2
    for q in range(2,H//G+1):
        kept = sum(k[i] for i in L0 if d[i]%(G*q)==0)
        assert kept*kept*q <= opt*opt
    reports["divisor optimizations"] += 1

for _ in range(1250):
    A=[]
    for i in range(rng.randrange(1,10)):
        d = rng.randrange(1,19)
        A.append({0,d}|{d*rng.randrange(2,11) for _ in range(rng.randrange(4))})
    optimize(A)

def bits(n):
    while n:
        b = n & -n
        yield b
        n -= b
def union(A):
    m = 0
    for x in A:
        m |= x
    return m

def test(G,contacts,h,r,limit):
    live = sum(G.keys())
    def conn(mask):
        seed = mask & -mask
        while True:
            new = seed | (mask & union(G[x] for x in bits(seed)))
            if seed == new:
                return new
            seed = new
    def N(mask):
        return union(contacts[x] for x in bits(mask))
    big = [m for m in range(1,live+1)
            if conn(m)==m and N(m).bit_count()>h]
    alt = list(big)
    q = 0
    picked = 0
    while big:
        path = {}
        def dfs(v,start):
            if v in path:
                return
            path[v] = start|v
            for u in bits(G[v] & live):
                dfs(u,path[v])
        for v in bits(live):
            dfs(v,0)
        def top(U):
            return min((path[x] for x in bits(U)),key=int.bit_count)
        U = max(big,key=lambda m:top(m).bit_count())
        arm = top(U)
        for V in big:
            assert top(V)&V and (not V&U or V&arm)
            reports["DFS comparisons"] += 1
        assert not picked&U
        picked |= U
        q |= arm
        live ^= arm
        big = [m for m in big if not m&arm]
    assert all(m&q for m in alt)

    W = []
    rest = live
    while rest:
        W.append(conn(rest))
        rest ^= W[-1]
    E = 0
    for w in W:
        if (N(w)&~E).bit_count()>=r:
            E |= N(w)
    assert all((N(w)&~E).bit_count()<r for w in W)
    records = []
    for u in bits(q):
        records.extend((p,u,0) for p in bits(contacts[u]&~E))
        for w in W:
            if w&G[u]:
                records.extend((p,u,w) for p in bits(N(w)&~E))
    rng.shuffle(records)
    found = used = 0
    load = Counter()
    for p,u,w in records:
        if p&found or used&w or load[u]>=limit:
            continue
        load[u] += 1
        used |= w
        found |= p
    E |= found | N(used)
    Y = union(u for u,v in load.items() if v==limit)
    rest = (live|q)&~Y
    while rest:
        w = conn(rest)
        assert (N(w)&~E).bit_count()<r
        if w&q:
            assert not N(w)&~E
        rest ^= w
    reports["path cuts"] += 1

for size in range(1,11):
    for _ in range(130):
        G = {1<<i:0 for i in range(size)}
        C = {v:union(1<<j for j in range(12) if rng.randrange(7)==0) for v in G}
        for u,v in combinations(G,2):
            if rng.randrange(4)==0:
                G[u] |= v
                G[v] |= u
        test(G,C,rng.randrange(2,10),rng.randrange(2,6),rng.randrange(1,5))
for k in sorted(reports):
    print(k,reports[k])
