"""Independent polynomial checks on small subcubic graphs. Python 3."""
from collections import Counter
from itertools import combinations

assert __debug__
tot = Counter()


def power(k):
    return k > 0 and (k & (k-1)) == 0


def multiply(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
    return out


def data(n, edges):
    # Binary edge subsets, with all isolated vertices included.
    for mask in range(1<<len(edges)):
        parts = [1<<i for i in range(n)]
        d = [0]*n
        acyclic = True
        for j, (x,y) in enumerate(edges):
            if mask>>j & 1:
                d[x] += 1
                d[y] += 1
                if parts[x] == parts[y]:
                    acyclic = False
                else:
                    part = parts[x] | parts[y]
                    parts = [part if b & part else b for b in parts]
        assert max(d) <= 3
        yield acyclic, set(parts), sum((k%2)<<i for i,k in enumerate(d)), max(d)


def score(n, edges, pairs):
    ds = list(data(n, edges))
    # The three order lists and some longer polynomial substitutions.
    fs = [[0]*(n+1) for _ in range(4)]
    for j in range(1, n+1):
        fs[0][j] = int(power(j+2) or power(j+3))
        fs[1][j] = int(power(j+1)) ^ (2 if power(j-1) else 0)
        for role in (2, 3):
            def x(i):
                if not i:
                    return 1
                return (1 << i) if role == 2 else (5*i*i+13) % 32
            i = j//2
            s = x(i)
            if not j%2:
                p = 1
                while p<=i:
                    s ^= x(i-p)
                    p *= 2
            fs[role][j] = s
    raw = [0]*4
    terminals = Counter()
    collections = 0
    full_odd = ds[-1][2]
    for mask,(forest, parts, odd, maximum) in enumerate(ds):
        if odd == 0 and all(b.bit_count()==1 or power(b.bit_count()) for b in parts):
            collections += 1
        ff, comp, _, _ = ds[~mask]
        if maximum>2 or not ff or not forest:
            continue
        weights = [1]*len(fs)
        for p in parts:
            for i, f in enumerate(fs):
                weights[i] = multiply(weights[i], f[p.bit_count()])
        residual = [k for k in comp if (k & full_odd).bit_count()%2]
        if not residual:
            tot["closed forest pairs"] += 1
            for i, v in enumerate(weights):
                raw[i] ^= v
        for s,t in pairs:
            if all(not ((k & (full_odd ^ (1<<s) ^ (1<<t))).bit_count()%2) for k in comp):
                terminals[s,t] ^= weights[1]
    assert raw == [collections%2]*4, (edges,raw,collections)
    tot["closed polynomial tests"] += 4
    return collections, terminals

def test(n, E):
    adj = [set() for _ in range(n)]
    for u, v in E:
        adj[u].add(v)
        adj[v].add(u)
    if max(map(len, adj))>3:
        return
    pairs = [(s,t) for s,t in combinations(range(n),2)
             if len(adj[s])<=2 and len(adj[t])<=2 and t not in adj[s]]
    c,z = score(n,E,pairs)
    if c!=1:
        return
    grouped = {}
    for s, t in pairs:
        grouped.setdefault(s,[]).append(t)
    for s, others in grouped.items():
        plus = score(n+1,E+[(s,n)],[(n,t) for t in others])[1]
        minus = score(n,[e for e in E if s not in e],
                      [(w,t) for w in adj[s] for t in others])[1]
        # Leave s isolated after deleting its incident edges.
        for t in others:
            def paths(v, visited):
                if v==t:
                    yield len(visited)-1
                    return
                for w in adj[v]-visited:
                    yield from paths(w, visited|{w})
            a = list(paths(s, {s}))
            expected = 0
            for l in a:
                for j in range((l+1)//2+1):
                    if (l+1-2*j)==0 or power(l+1-2*j):
                        expected ^= 1<<j
            assert expected == z[s,t]
            actual = plus[n,t]
            for w in adj[s]:
                actual ^= minus[w,t]<<1
            count = sum(power(l+2) for l in a)
            assert actual == count%2, (E,s,t,actual,a)
            tot["terminal polynomial tests"] += 1
            tot["target hits"] += count
            tot["even positive counts"] += int(count>0 and not count%2)


for n in range(1,6):
    edges = list(combinations(range(n),2))
    for mask in range(1<<len(edges)):
        test(n, [e for j,e in enumerate(edges) if mask>>j&1])
test(8,[(x,x^(1<<j)) for x in range(8) for j in range(3) if x<(x^(1<<j))])
test(10,[(0,1),(0,4),(0,7),(1,2),(1,6),(2,5),(2,8),(3,4),
         (3,6),(3,7),(4,9),(5,8),(5,9),(6,9),(7,8)])
test(12,[(i,(i+1)%12) for i in range(12)])
print(sorted(tot.items()))
print("Forest weights and leaf/subtraction identities agree")
