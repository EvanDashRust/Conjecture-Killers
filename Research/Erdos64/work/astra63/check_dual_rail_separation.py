"""Finite examples for dual_rail_separation.md. Python 3 with assertions."""
from collections import Counter
from random import Random


def edges(path):
    return {tuple(sorted(x)) for x in zip(path,path[1:])}


def cycles(E):
    reserve=set(E)
    while reserve:
        v=next(iter(reserve))[0]
        walk=[v]
        taken=set()
        while True:
            (x,y)=next(e for e in reserve-taken if v in e)
            taken.add((x,y))
            v=x if y==v else y
            if v in walk:
                C=edges(walk[walk.index(v):]+[v])
                assert len(C)>=3
                assert C<=reserve
                reserve-=C
                yield C
                break
            walk.append(v)


def degree(E):
    return Counter(v for e in E for v in e)


def corrected(rng):
    # U is a consecutive protected path, all other exits go via Z.
    u=rng.randrange(2,10)
    z=rng.randrange(1,7)
    U=set(range(4,4+u))
    Z=set(range(4+u,4+u+z))
    ring=list(range(4+u+z))
    rng.shuffle(ring)
    D=edges(ring+[ring[0]])
    marks=[(0,1),(2,3)]
    outside=sorted(set(ring)-U)
    repairs=[]
    for x,y in marks:
        candidates=[w for w in outside if w not in {x,y}]
        rng.shuffle(candidates)
        usable=[x]+candidates[:rng.randrange(1,len(candidates)+1)]+[y]
        block=edges(usable)
        if any(e in block for e in marks):
            block=edges([x,min(Z),y])
        repairs.append(block|{(x,y)})
    # Exits of D to outside U not through Z would not occur in the proof.
    if any((a in U)!=(b in U) and a not in Z and b not in Z for a,b in D):
        return False, False
    E=set(D)
    for e,F in zip(marks,repairs):
        if e in D:
            E^=F
    assert not (E & set(marks))
    assert all(v%2==0 and v<=6 for v in degree(E).values())
    target={e for e in D if set(e)&U}
    assert target<=E
    parts=list(cycles(E))
    relevant=[C for C in parts if C & target]
    assert len(relevant)<=3*z+1
    return True, all(e in D for e in marks)


def height(rng):
    # For monotone heights with absolute error at most r, Hausdorff r gives
    # short returns across the two initial and two final sites.
    r=rng.randrange(1,20)
    a=rng.randrange(20*r,100*r)
    b=a+rng.randint(-r,r)
    u=rng.randrange(-100,100)
    v=u+rng.randint(-r,r)
    P=[u+i+rng.randint(-r,r) for i in range(a)]
    Q=[v+i+rng.randint(-r,r) for i in range(b)]
    for first,other in [(P,Q),(Q,P)]:
        for i in (0,-1):
            for j,w in enumerate(other):
                if abs(first[i]-w)<=2*r:
                    assert (j if i==0 else len(other)-j-1)<=6*r


if __name__=="__main__":
    assert __debug__
    rng=Random(9284415001)
    tested=[corrected(rng) for _ in range(25000)]
    print("separated corrections",sum(t[0] for t in tested),
          "with both marks",sum(t[1] for t in tested))
    for _ in range(1000):
        height(rng)
    print("endpoint height checks",1000)
