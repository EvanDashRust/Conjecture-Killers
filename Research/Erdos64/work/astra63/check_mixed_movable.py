"""Finite mixed-movable checks.  Uses only Python's standard library."""
from itertools import product, combinations
from random import Random
from math import gcd


def prices(G, a, b):
    reached=set()
    def walk(x,seen):
        if x==b:
            reached.add(len(seen)-1)
            return
        for y in G[x]-seen:
            walk(y,seen|{y})
    walk(a,{a})
    return reached


def base(n):
    return [{(i+1)%n,(i-1)%n} for i in range(n)]


def sample(rng,n):
    G=base(rng.choice([3,5,6,7,9,10]))
    for _ in range(24):
        a,b=rng.sample(range(len(G)),2)
        length=rng.randint(1,min(7,n-len(G)+1))
        if length==1 and b in G[a]:
            continue
        if any(k+length in (4,8) for k in prices(G,a,b)):
            continue
        sites=[a]+list(range(len(G),len(G)+length-1))+[b]
        G.extend(set() for _ in range(length-1))
        for x,y in zip(sites,sites[1:]):
            G[x].add(y)
            G[y].add(x)
        if len(G)>=n and rng.randrange(3)==0:
            break
    return G


def test(G):
    V=[x for x,N in enumerate(G) if len(N)==2]
    if len(V)<2:
        return 0,0
    avoid={x:set() for x in V}
    step={x:set() for x in V}
    counts={x:set() for x in V}
    for x,y in combinations(V,2):
        A=prices(G,x,y)
        if 2 in A or 6 in A:
            avoid[x].add(y)
            avoid[y].add(x)
        if any(z+1 in A or z+2 in A for z in A):
            step[x].add(y)
            step[y].add(x)
        d=min(A)
        if gcd(*(z-d for z in A)) in (1,2):
            counts[x].add(y)
            counts[y].add(x)
    total=0
    no_step=0
    def color(i,R,Z,has_gcd,has_step):
        nonlocal total,no_step
        if i==len(V):
            if len(R)<2:
                return
            total+=1
            assert has_gcd,(G,R,Z)
            if not has_step:
                if not no_step:
                    print("No step on",G,R,Z)
                no_step+=1
            return
        v=V[i]
        if not avoid[v]&Z:
            color(i+1,R,Z|{v},has_gcd,has_step)
        color(i+1,R|{v},Z,has_gcd or bool(counts[v]&R),has_step or bool(step[v]&R))
    color(0,set(),set(),False,False)
    return total,no_step


def parity():
    ncases=0
    for size in (3,5,7,9):
        for lengths in product((3,5,7),repeat=size):
            if max(lengths)-min(lengths)>=4:
                m=min(lengths)
                a=max(lengths)
                pos=tuple((a-s)//2 for s in (m+2,m-2))
                assert pos[1]-pos[0]==2
                assert all(0<x<a and gcd(a-2*x,m)==1 for x in pos)
            else:
                assert any(lengths[i]==lengths[i-1] for i in range(size))
            ncases+=1
    return ncases


if __name__=="__main__":
    print("Odd strand words",parity())
    rng=Random(20261230)
    graphs=[base(n) for n in range(3,16) if n not in (4,8)]
    graphs.extend(sample(rng,15) for _ in range(1800))
    checks=[test(G) for G in graphs]
    print("Graph fixtures, assignments and no-step assignments",len(graphs),
          sum(a for a,b in checks),sum(b for a,b in checks))
