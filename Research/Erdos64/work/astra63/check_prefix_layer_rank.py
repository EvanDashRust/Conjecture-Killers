"""Toy checks for the strip construction and addition arithmetic. No asymptotic tests."""
from itertools import combinations
from random import Random

def reachable(adj, seeds, allowed):
    got = allowed.intersection(seeds)
    q = list(got)
    for x in q:
        for y in adj[x]:
            if y in allowed and y not in got:
                got.add(y)
                q.append(y)
    return got

def graphs():
    rng = Random(20261231)
    ntested = ntotal = nthrough = 0
    for rep in range(700):
        layer = {}
        lines = []
        depth = 13
        for i in range(depth+1):
            size = 1 if i in (0, depth) else rng.randrange(1, 4)
            lines.append([(i,z) for z in range(size)])
            for x in lines[-1]:
                layer[x] = i
        V=set(layer)
        adj={x:set() for x in layer}
        def join(x,y):
            adj[x].add(y)
            adj[y].add(x)
        for i in range(1,depth+1):
            for x in lines[i]:
                join(x,lines[i-1][0] if x[1] == 0 else rng.choice(lines[i-1]))
        for x,y in combinations(layer,2):
            if abs(layer[x] - layer[y]) <= 1 and rng.random() < .1:
                join(x,y)
        # Strictly increasing geodesic along the zero labels.
        for u,v in ((1,5),(7,11)):
            # Two collars of one edge each. Enumerate all cuts.
            def possible(a,b):
                L, R = set(lines[a]),set(lines[b])
                strip = L|R
                cuts=[]
                for k in range(1,len(strip)+1):
                    for t in combinations(sorted(strip),k):
                        if not (reachable(adj,L,strip-set(t)) & R):
                            cuts.append(set(t))
                    if cuts:
                        break
                return cuts
            for L in possible(u,u+1):
                for R in possible(v-1,v):
                    S=L|R
                    ext={x for x in V if layer[x]<=u or layer[x]>=v}
                    removed=reachable(adj,ext,V-S)
                    kept=V-removed
                    assert S<=kept
                    assert all(x in kept for x in lines[u+2])
                    assert all(u<=layer[x]<=v for x in kept)
                    path={(i,0) for i in range(u,v+1)}
                    tile=reachable(adj,{(u,0)},kept|path)
                    assert path<=tile
                    for x in tile-S-(path-kept):
                        assert adj[x]<=tile
                    ntotal += len(tile)
                    def paths(x,seen):
                        if x==(v,0):
                            yield seen
                            return
                        for y in (adj[x]&tile)-seen:
                            yield from paths(y, seen|{y})
                    tails={(i,0) for i in range(depth+1) if i<u or i>v}
                    for pathset in paths((u,0),{(u,0)}):
                        assert not(pathset & tails)
                        assert len(pathset) >= v-u+1
                        nthrough+=1
                    ntested+=1
    print("Disjoint-band toy comparisons, tile sites, genuine tile replacements",
          ntested, ntotal, nthrough)

def parity():
    rng = Random(20261231)
    count=0
    for _ in range(2000):
        k=rng.randrange(1,10)
        price=[set(rng.sample(range(1,25),rng.randrange(3,9))) for _ in range(k)]
        mins=[min(x) for x in price]
        lead=rng.randrange(k+4)
        d=lead+sum(mins)
        states=[1-(d-m)%2 for m in mins]
        odd=[{a for a in U if a%2 == s} for U,s in zip(price,states)]
        options=[i for i in range(k) if odd[i]]
        if not options:continue
        if len(options)%2==0:
            lose=min(options,key=lambda i:max(odd[i]))
            options.remove(lose)
        z={lead}
        for i in range(k):
            z={a+b for a in z for b in (odd[i] if i in options else {mins[i]})}
        assert all(a%2==1 for a in z)
        assert len(z)>=1+sum(len(odd[i])-1 for i in options)
        assert max(z)<=d+sum(max(odd[i]) for i in options)
        count+=1
    print("One prescribed parity simultaneously on odd sublists", count)

if __name__=="__main__":
    graphs()
    parity()
    print("PASS")
