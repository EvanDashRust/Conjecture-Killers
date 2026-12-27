"""Exact path-partition checks. Python 3 standard library."""
from itertools import combinations
from collections import Counter

assert __debug__


def power(n):
    return n>0 and n & (n-1) == 0


def subsets(S):
    a=S
    while True:
        yield a
        if a==0:break
        a=(a-1)&S


def catalogue(n,E):
    odd = []
    part = {k: [] for k in ('dyadic','red','blue','odd3','even2')}
    for S in range(1<<len(E)):
        degree = [0]*n
        label = list(range(n))
        for j,(u,v) in enumerate(E):
            if S>>j&1:
                degree[u]+=1
                degree[v]+=1
                a,b=label[u],label[v]
                label=[a if d==b else d for d in label]
        odd.append(sum(1<<i for i,d in enumerate(degree) if d&1))
        rank = S.bit_count()
        if not S or max(degree)>2 or len({label[i] for i,d in enumerate(degree) if d})!=1:
            continue
        if not odd[-1]:
            if power(rank):
                part['dyadic'].append(S)
            continue
        if power(rank+1):
            part['red'].append(S)
            if rank<=3:part['odd3'].append(S)
        if power(rank+2):
            part['blue'].append(S)
            if rank==2:part['even2'].append(S)
    tables = {}
    for cls, blocks in part.items():
        p = [1]+[0]*(len(odd)-1)
        for S in range(1,len(odd)):
            for block in blocks:
                if block&S==block and block&(S&-S) and not (odd[block]&odd[S^block]):
                    p[S]+=p[S^block]
        tables[cls]=p
    return tables


def probes(n,E,full_only=False):
    T=catalogue(n,E)
    results=Counter()
    out = []
    for S in ([len(T['red'])-1] if full_only else range(len(T['red']))):
        pack = redblue = shorts = 0
        for I in subsets(S):
            pack+=T['dyadic'][I]
            redblue+=T['red'][I]*T['blue'][S^I]
            shorts+=T['odd3'][I]*T['even2'][S^I]
        assert (pack-redblue)%2==0,(n,E,S,pack,redblue)
        degrees=[0]*n
        for i,(a,b) in enumerate(E):
            if S>>i&1:
                degrees[a]+=1
                degrees[b]+=1
        if min(degrees)>=2 and degrees.count(2)<=1:
            results['minimum']+=1
            if shorts%2:
                out.append((S,pack,redblue,shorts,degrees))
        results['graphs']+=1
    return results,out

def trees(n, edges):
    sets = [set() for _ in range(n)]
    for x,y in edges:
        sets[x].add(y)
        sets[y].add(x)
    components = []
    untouched = set(range(n))
    while untouched:
        q = [min(untouched)]
        untouched.remove(q[0])
        for i in q:
            for j in sets[i] & untouched:
                q.append(j)
                untouched.remove(j)
        if sum(len(sets[i]) for i in q) != 2*len(q)-2:
            return None
        components.append(q)
    return components


def peeled(n, E):
    accepted = 0
    options = 0
    m = len(E)
    for D in range(1<<m):
        if not n//2 < D.bit_count() < n:
            continue
        de = [e for j,e in enumerate(E) if D>>j&1]
        d = [0]*n
        for u,v in de:
            d[u]+=1
            d[v]+=1
        if max(d)>2:
            continue
        ds = trees(n,de)
        if not ds or any(not (power(len(p)+2) or power(len(p)+3))
                         for p in ds):
            continue
        label = {x:k for k,q in enumerate(ds) for x in q}
        fe = [e for j,e in enumerate(E) if not D>>j&1]
        fs = trees(n,fe)
        if not fs:
            continue
        count = 1
        for tree in fs:
            chords = sum(x in tree and label[x]==label[y] for x,y in fe)
            if chords>1:
                count=0
                break
            if not chords:
                count*=len(tree)-1
            assert sum(d[x]==2 for x in tree)>=2
        options+=count
        accepted+=count%2
    return accepted,options


def cubic(n,E):
    r,o=probes(n,E,True)
    assert not o
    z=catalogue(n,E)
    m=(1<<len(E))-1
    parity=sum(z["dyadic"])%2
    raw=sum(z["red"][s]*z["blue"][m^s] for s in range(m+1))
    a,b=peeled(n,E)
    assert parity == a%2 == b%2 == raw%2
    print("cubic n, full partitions, tree orientations, retained forests",n,raw,b,a)


def main():
    checks=Counter()
    for n in range(1,6):
        data,oddshort=probes(n,list(combinations(range(n),2)))
        checks+=data
    for E in ([(i,j) for i in range(3) for j in range(3,6)],
              [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]):
        cubic(6,E)
    cubes=[(i,i^(1<<j)) for i in range(8) for j in range(3)
           if i<(i^(1<<j))]
    cubic(8,cubes)
    defect=[e for e in cubes if e!=(0,1)]+[(0,8),(8,1)]
    data,out=probes(9,defect)
    assert not out
    checks+=data
    cubic(10,[(0,1),(0,4),(0,7),(1,2),(1,6),(2,5),(2,8),(3,4),
              (3,6),(3,7),(4,9),(5,8),(5,9),(6,9),(7,8)])
    # High-degree control for the scope of the last cubic cancellation.
    high=[(0,2),(2,3),(1,2),(3,4),(0,3),(1,6),(2,6),(4,5),
          (0,5),(1,5),(3,6),(0,1)]
    data,out=probes(7,high,True)
    assert out and out[0][3]==61
    print("higher degree (mask,cycle packs,full,short-only,degrees)",out[0])
    print("all subgraphs",sorted(checks.items()))
    print("OK")


if __name__ == "__main__":
    main()
