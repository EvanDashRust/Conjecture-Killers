"""Strengthened fixed-root and shifted-contact controls. Uses the canonical
adjacency and open-ear routines of check_residue_block in this directory.
The graph generator below forbids just squares, allowing octagons.
"""
from itertools import combinations
from random import Random
from check_residue_block import append_ear,canonical,lengths

rng=Random(640105)


def classify(g,u,prices):
    ok = {v for v,vals in enumerate(prices)
          if any(b-a<=4 for a,b in combinations(sorted(vals),2))}
    if len(ok)==len(g)-1:
        return 0
    bi = {v for v in ok if len(g[v])==2}
    if any(set(g[v]) <= bi for v in bi):
        return 1
    for z in range(len(g)):
        paths = []
        for x in set(g[z])&bi:
            for y in (set(g[x])&bi)-{z}:
                a = next(t for t in g[y] if t!=x)
                if a!=z:
                    paths.append(({x,y},a))
        for (i,a),(j,b) in combinations(paths,2):
            if not i&j and a not in j and b not in i:
                return 2
    raise AssertionError((g,u,ok,bi))


def roots(N=10):
    work = [set() for _ in range(N+1)]
    for n in range(3,N+1):
        if n!=4:
            work[n].add(canonical([[(i-1)%n,(i+1)%n] for i in range(n)]))
    tot = 0
    for n in range(3,N+1):
        counts = [0,0,0]
        visited = set()
        while work[n]:
            g = work[n].pop()
            if g in visited:
                continue
            visited.add(g)
            m = lengths(g)
            for u in range(n):
                counts[classify(g,u,m[u])] += 1
            for i,j in combinations(range(n),2):
                for d in range(1+(j in g[i]),N-n+2):
                    if 4-d in m[i][j]:
                        continue
                    z = append_ear(g,i,j,d)
                    if len(z)>n or z not in visited:
                        work[len(z)].add(z)
        print(n,len(visited),*counts)
        tot += sum(counts)
    print('fixed roots checked',tot)


def slide():
    near = crossing = order = 0
    for n in range(7,41):
        x = list(range(0,10*n,10))
        w = list(range(16*n,26*n,10))[::-1]
        for _ in range(120):
            d = [rng.randrange(w[j+1]+1,w[j-1]) for j in range(1,n-1)]
            for phase in range(3):
                inds = list(range(1+phase,n-1,3))
                for a,b in zip(inds,inds[1:]):
                    assert d[a-1] > w[a+1] >= w[b-1] > d[b-1]
                    order += 1
            i = n//2
            h = rng.randrange(1,i-1)
            used = set(range(x[0],x[h]+1))
            # Variable turns only before h. The remaining rail tips are
            # free for an additional crossing at a shifted position.
            for dest in (x[i]-9,x[i]-1,x[i]+1,x[i]+9):
                assert x[i-1] < dest < x[i+1]
                trail = list(range(x[h]+1,dest+1))+['new']+list(range(d[i-1],w[-1]-1,-1))
                assert len(trail)==len(set(trail)) and used.isdisjoint(trail)
                assert max(u for u in trail if u!='new')<w[h]
                crossing += 1
            for dest in (d[i-1]-1,d[i-1]+1):
                a,b = max(dest,d[i-1]),min(dest,d[i-1])
                walk = list(range(w[h],a-1,-1))+['arm']+list(range(b,w[-1]-1,-1))
                assert len(walk)==len(set(walk)) and used.isdisjoint(walk)
                near += 1
    print('displaced order, crossing, near',order,crossing,near)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    roots()
    slide()
