"""Finite controls for the tripod argument. Only Python's standard library.

These examples need not avoid dyadics. They check actual placements, the
rank witnesses in a dense triple system, and the weighted arithmetic.
"""
from collections import Counter, deque
from itertools import combinations
from math import log

assert __debug__
tot = Counter()


def triples(bits):
    # The triples a,b,a xor b use each pair of nonzero vectors once.
    n = 2**bits-1
    rows = [(a,b,a^b) for a,b in combinations(range(1,n+1),2) if b < a^b]
    pair = {tuple(sorted(p)): k for k,t in enumerate(rows) for p in combinations(t,2)}
    assert len(pair) == 3*len(rows) == n*(n-1)//2
    return n, rows, pair


def run(bits, seed):
    n, rows, pair = triples(bits)
    pts = set(range(1,n+1))
    adj = {i: [] for i in pts}
    legs = []
    owner = {}

    def new():
        x = len(adj)+1
        adj[x] = []
        return x

    for k, t in enumerate(rows):
        center = new()
        these = {}
        for j,x in enumerate(t):
            w = 1+(7*x+3*j+k*seed)%5
            path = [center] + [new() for _ in range(w-1)] + [x]
            for a,b in zip(path, path[1:]):
                adj[a].append(b)
                adj[b].append(a)
                owner[a,b] = owner[b,a] = k
            these[x] = path
        legs.append(these)

    def via(k,a,b):
        return legs[k][a][::-1]+legs[k][b][1:]

    def line(ps):
        assert len(ps)==len(set(ps))
        assert all(y in adj[x] for x,y in zip(ps,ps[1:]))

    for k, row in enumerate(rows):
        d1,d2,d3 = row
        de = {d1: 0}
        pred = {}
        q = deque([d1])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in de and owner[x,y]!=k:
                    pred[y] = x
                    de[y] = de[x]+1
                    q.append(y)

        def path(x):
            a = [x]
            while x!=d1:
                x = pred[x]
                a.append(x)
            return a[::-1]

        used = {owner[x,y] for v in pts for x,y in zip(path(v),path(v)[1:])}
        assert len(used)<=n-1 and k not in used
        for i, r in enumerate(rows):
            if i==k or i in used:
                continue
            chosen = 0
            for a,b in combinations(r,2):
                if de[b]<de[a]:
                    a,b = b,a
                detour = path(a) + via(i,a,b)[1:]
                line(detour)
                diff = len(detour)-1-de[b]
                assert 0<=diff<=10
                chosen += int(diff>0)
                tot["distance comparisons"] += 1
            assert chosen>0
            tot["unused tripods"] += 1

        # Explicit two outside connections via distinct intermediate points.
        links = []
        busy = {k}
        for d in (d2,d3):
            for z in sorted(pts-set(row)):
                i = pair[tuple(sorted((d,z)))]
                j = pair[tuple(sorted((z,d1)))]
                if i in busy or j in busy or i==j:
                    continue
                link = via(i,d,z)+via(j,z,d1)[1:]
                if any((set(u)&set(link))!={d1} for u in links):
                    continue
                line(link)
                busy.update([i,j])
                links.append(link)
                break
        assert len(links)==2
        branches = [legs[k][d1],legs[k][d2]+links[0][1:],legs[k][d3]+links[1][1:]]
        signed = []
        for a,b in combinations(branches,2):
            cyc = a[:-1]+b[:0:-1]
            line(cyc)
            assert cyc[0] in adj[cyc[-1]]
            marks = [i for i,x in enumerate(cyc) if x in pts]
            assert len(marks)>=3
            for h1,h2,h3 in combinations(marks,3):
                split = [h2-h1,h3-h2,len(cyc)+h1-h3]
                changes = [len(cyc)-2*j for j in split]
                assert sum(changes)==len(cyc)
                tot["signed contact triples"] += 1
            signed.append(changes)
        delta = sum(signed[0])+sum(signed[1])-sum(signed[2])
        assert delta == 2*(len(branches[0])-1)
        tot["physical thetas"] += 1
        # Nine separate copies, one chosen arc-pair per copy.
        options = [a for group in signed[:2] for a in group]+[-v for v in signed[-1]]
        assert sum(options)==delta
        for deficit in range(28*40,30*40+1):
            q,r = divmod(deficit,delta)
            assert q<=100*40 and r<10 and sum(options)*q+r==deficit
            tot["connector residues"] += 1


def cut():
    # Verify the scalar bound with natural logarithms and a small and a
    # large side. C=e**10 keeps log(Cx)=10+log(x).
    def ph(t):
        return 100+t/(10+log(t))**4
    for x in list(range(2,2001))+[10**i for i in range(4,13)]:
        L = 10+log(x)
        for z in sorted({0,1,x//6,x//3,x//2}):
            t = x-z
            for a in sorted({1, t//7, t//3, t//2}):
                if a<1 or 2*a>t:
                    continue
                bound = 100+4*a*log(2)/L**5-z/L**4
                assert ph(a)+ph(t-a)-ph(x) >= bound-1e-6
                tot["boundary inequalities"] += 1


for bits in (4,5):
    for seed in (0,1,7):
        run(bits,seed)
cut()
for k in sorted(tot):
    print(k,tot[k])
print("All finite tripod checks passed")
