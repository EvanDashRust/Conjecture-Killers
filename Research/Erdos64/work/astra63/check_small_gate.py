"""Controls for the two neutral correction positions and double branches.
Checks the isolated finite claims, not the asymptotic reductions.
"""
from itertools import product, combinations
from random import Random

rng = Random(640104)


def segment(u,v):
    s = 1 if v >= u else -1
    return list(range(u,v+s,s))


def jump(x,y,m,key):
    return [x]+[(key,j) for j in range(m-1)]+[y]


def follow(path,route):
    assert path[-1] == route[0]
    path.extend(route[1:])


def choices():
    for f in (3,4):
        n = 0
        for i,j in product(range(1,49),repeat=2):
            if not i%f or (i-j)%f:
                continue
            inc = {0,i,j,i+j}
            want = {0,1,2} if f == 3 else {0,2}
            assert want <= {z%f for z in inc}
            for s in range(f):
                prices = {s+a+b for a in inc for b in range(0,251,f)}
                assert all(q in prices for q in range(100,250)
                           if f == 3 or (q-s)%2==0)
                n += 1
        print("correction modulus",f,"ordered price pairs",n)


def local_turns():
    counts = [0,0,0]
    for f in (3,4):
        for case in range(3):
            for _ in range(5000):
                i,j = 50,100
                a = rng.randrange(1,25)
                b = rng.randrange(1,25)
                if case==0:
                    d,e = 400+rng.randint(-4,4),360+rng.randint(-4,4)
                elif case==1:
                    d,e = i+rng.choice((-3,-1,3)),j+rng.choice((-3,-1,3))
                else:
                    d = rng.randrange(300,360)
                    e = d+rng.randrange(0,6)
                if (i+d+a-j-e-b)%2:
                    b += 1
                delta = rng.randrange(1,f)
                u,v = delta+f*rng.randrange(0,5),delta+f*rng.randrange(0,5)
                prices = set()
                for x,y in product((0,1),repeat=2):
                    if case==0:
                        path = segment(0,i)
                        follow(path,jump(i,d,a+x*u,'a'))
                        follow(path,segment(d,e))
                        follow(path,jump(e,j,b+y*v,'b'))
                        follow(path,segment(j,150))
                    elif case==1:
                        path = [0]
                        for tag,start,end,k in (('a',i,d,a+x*u),('b',j,e,b+y*v)):
                            follow(path,segment(path[-1],min(start,end)))
                            follow(path,jump(min(start,end),max(start,end),k,tag))
                        follow(path,segment(path[-1],150))
                    else:
                        path = jump(d,i,a+x*u,'a')
                        follow(path,segment(i,j))
                        follow(path,jump(j,e,b+y*v,'b'))
                    assert len(set(path)) == len(path)-(case==2 and d==e)
                    price = len(path)-1
                    if case==2:
                        price += abs(e-d)
                        if d==e:
                            # Model stripping the two copies of a common tail.
                            price -= 2*min(a-1,b-1)
                    prices.add(price%f)
                assert ({0,1,2} if f==3 else {0,2}) <= prices
                counts[case] += 1
    print("two crossings, local turns, external turns",*counts)


def strands():
    # Opposite orders can visit one tiny bin repeatedly.
    tests = 0
    for k in range(2,25):
        for _ in range(80):
            t = rng.randrange(2,k+1)
            n = rng.randint(1,3*k)
            x = sorted(rng.sample(range(3*k),n))
            y = sorted(rng.sample(range(4*k,7*k),n),reverse=True)
            lists = []
            for a,b in zip(x,y):
                key = (a//t,b//t)
                if not lists or key!=lists[-1][0]:
                    lists.append((key,[],[]))
                lists[-1][1].append(a)
                lists[-1][2].append(b)
            assert len(lists)<=len({z//t for z in x})+len({z//t for z in y})-1
            occupied = set()
            for _,u,v in lists:
                for h in (u,v):
                    arm = set(segment(h[0],h[-1]))
                    assert len(arm)<=t and occupied.isdisjoint(arm)
                    occupied.update(arm)
            tests += 1
    print("subdivided ladders",tests)


def theta():
    # In the comparison, each t has two parallel arms to the common
    # folded center z. Check all possible simple cycle supports directly.
    edges = [('y',i) for i in range(3)]+[(i,'z') for i in range(3) for j in range(2)]
    short = cross = 0
    for mask in range(1,1<<len(edges)):
        deg = {}
        for j,(a,b) in enumerate(edges):
            if (mask>>j)&1:
                deg[a] = deg.get(a,0)+1
                deg[b] = deg.get(b,0)+1
        if any(v!=2 for v in deg.values()):
            continue
        chosen = [j for j in range(6) if mask>>(3+j)&1]
        assert len(chosen)==2
        l,r = chosen
        if 'y' in deg:
            assert l//2 != r//2 and mask.bit_count()==4
            cross += 1
        else:
            assert l//2 == r//2 and mask.bit_count()==2
            short += 1
        for a,b in product(range(1,6),repeat=2):
            cost = a+b+mask.bit_count()+2
            # Each length-two connector consists of the bare step
            # from t to a W base and the lead to its spare.
            physical = a+2+b+2+2*('y' in deg)
            assert cost==physical
    assert (short,cross)==(3,12)
    print("same-center and cross-center cycles",short,cross)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    choices()
    local_turns()
    strands()
    theta()
