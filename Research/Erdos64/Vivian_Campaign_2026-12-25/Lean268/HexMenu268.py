"""Independent local menu audit for a hexagon with optional matching chords."""
from itertools import combinations
def adj(chords):
    edges={tuple(sorted((i,(i+1)%6))) for i in range(6)}|set(chords)
    g=[set() for _ in range(6)]
    for a,b in edges:g[a].add(b);g[b].add(a)
    return g
def cycles(g):
    ans=set()
    for a in range(len(g)):
        def rec(p):
            v=p[-1]
            if len(p)>=3 and a in g[v]:
                ans.add(min(tuple(p),tuple([a]+p[:0:-1])))
            for w in g[v]:
                if w>a and w not in p: rec(p+[w])
        rec([a])
    return sorted(ans)
def prices(g,a,b):
    vals=set()
    def rec(p):
        if p[-1]==b: vals.add(len(p));return
        for w in g[p[-1]]:
            if w not in p:rec(p+[w])
    rec([a]);return sorted(vals)
possible=[p for p in combinations(range(6),2) if (p[1]-p[0])%6 not in (1,5)]
good=[]
for n in range(4):
    for chords in combinations(possible,n):
        if len({v for e in chords for v in e})!=2*n:continue
        lens={len(x) for x in cycles(adj(chords))}
        if 4 not in lens:good.append(chords)
print("square-free internal matchings",len(good),"sizes",sorted({len(x) for x in good}))
for g,avail,lab in [(adj([]),range(6),"H"),(adj([(0,2)]),(1,3,4,5),"R")]:
    menus={}
    for a,b in combinations(avail,2):
        vals=tuple(prices(g,a,b));menus.setdefault(vals,[]).append((a,b))
    print(lab,sorted(menus.items()))
    for m in menus:
        assert all(y-x<=4 for x,y in zip(m,m[1:]))
print("all local gaps <=4")
