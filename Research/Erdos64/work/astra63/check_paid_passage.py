"""Small controls for active_ordered_windows and paid_passage."""
from itertools import product
from math import gcd
from random import Random

def progression():
    rng=Random(429)
    tests=0
    for bound in range(2,31):
        for g in (1,2):
            for _ in range(80):
                bits=1
                for j in range(6*bound+6):
                    while True:
                        choices={0,*rng.sample(range(1,bound+1),rng.randint(1,min(5,bound)))}
                        if gcd(*choices)==1:
                            break
                    step=0
                    for z in choices:
                        step |= bits<<(g*z)
                    bits=step
                # Exact membership, including repeated two-element cases.
                assert bits & (bits>>2)
                tests+=1
    print("variable menus with a two-step choice", tests)


def signed():
    rng=Random(430)
    count=0
    for d in (2,4):
        for _ in range(2000):
            rays=[]
            for j in range(14):
                x=rng.randrange(-101,102)
                a,c=128+rng.randrange(35),128+rng.randrange(35)
                rays.append((a,a+x,c,c+d-x))
            costs=1
            for row in rays:
                bits=0
                for x in row:
                    bits|=costs<<x
                costs=bits
            assert costs & (costs>>d)
            count+=1
    print("signed-group increments",count)
    ties = hits = 0
    for d in (2,4):
        for x in range(d):
            for y in range(d):
                for a,b in product(range(1,21),repeat=2):
                    if d==4 and (a%2 or b%2):
                        continue
                    if (y+b-x-a)%d:
                        continue
                    ties+=1
                    assert (y-x+a+b)%d==0
                    for k in range(3,13):
                        power=1<<k
                        if power < y-x+a+b:
                            continue
                        assert y-x+a+b+d*((power-(y-x+a+b))//d)==power
                        hits+=1
    print("endpoint residue ties and power targets",ties,hits)


def hit_test():
    # Active slot on the first of two touched rungs. For either axis order
    # the connector segment and two same-side tails use a variation.
    total=0
    for left,right in product(range(2,13),repeat=2):
        for i,j in product(range(1,left),range(1,right)):
            for e in range(left):
                a = [(0,x) for x in range(left+1)]
                b = [(1,x) for x in range(right+1)]
                if e<i:
                    way = a[:i+1]+[(2,0)]+b[j::-1]
                else:
                    way = a[:i-1:-1]+[(2,0)]+b[j:]
                assert len(set(way))==len(way)
                assert (0,e) in way and (0,e+1) in way
                assert way[0] in (a[0],a[-1]) and way[-1] in (b[0],b[-1])
                assert (way[0]==a[0])==(way[-1]==b[0])
                total+=1
    print("active rung interior splices",total)


def conflict():
    rng=Random(60)
    for _ in range(1000):
        n=rng.randint(2,100)
        arcs=[(i,j) for i in range(n)
              for j in rng.sample(range(n),rng.randint(0,min(n,4))) if i!=j]
        avail=set(range(n))
        picked=[]
        adj=[set() for i in range(n)]
        for i,j in arcs:
            adj[i].add(j)
            adj[j].add(i)
        while avail:
            i=min(avail,key=lambda j:len(adj[j]&avail))
            assert len(adj[i]&avail)<=8
            picked.append(i)
            avail-=adj[i]|{i}
        assert 9*len(picked)>=n and not any(i in picked and j in picked for i,j in arcs)
    print("four-outgoing conflict thinnings",1000)


if __name__=="__main__":
    assert __debug__
    progression()
    signed()
    hit_test()
    conflict()
