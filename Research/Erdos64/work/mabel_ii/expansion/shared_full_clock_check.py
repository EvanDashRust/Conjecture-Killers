"""Finite interfaces in the full-interval timing proof."""
from fractions import Fraction as F
from random import Random

rng = Random(98017)


def updates():
    tests=0
    for j in range(1,25):
        for k in range(j+1):
            for l in range(k+1):
                x,z=F(k,j),F(l,j)
                residual=x*x+z*z
                d=x-z
                assert d/4<=x/2 and d/4<=(1-z)/2
                assert residual-(x-d/4)**2-(z+d/4)**2==3*d*d/8
                d=z
                for a,b in ((x,z),(z,x)):
                    assert d/2<=min(a/2,b/2)
                    assert residual-a*a-(b-d/2)**2>=3*d*d/4
                tests+=1
    return tests


def path_tests():
    tests=0
    for _ in range(1000):
        # A trajectory enters a consecutive fully contained time cell on
        # one rail. Its route may use others as well. Prefix and suffix
        # are deliberately left on the original incoming/outgoing rails.
        L=rng.randrange(3,11)
        old=[(i,t) for i in range(4) for t in range(L)]
        row=rng.randrange(4)
        prefix=[(row,-1)]
        touched=0
        for w in range(5):
            a=(row,w*L)
            row=rng.randrange(4)
            b=(row,w*L+L-1)
            candidates=[(i,t+w*L) for i,t in old if (i,t+w*L) not in (a,b)]
            through=rng.sample(candidates,rng.randrange(len(candidates)+1))
            assert len(set([a]+through+[b]))==2+len(through)
            assert not (set(prefix)&set([a]+through+[b]))
            touched+=int(len({i for i,t in through})>1)
            prefix.extend([a]+through+[b])
        assert len(prefix)==len(set(prefix))
        tests+=touched
    return tests


def covers():
    tests=0
    for _ in range(500):
        xs=[rng.randrange(21) for i in range(12)]
        entries=[]
        for i,x in enumerate(xs):
            for j,z in enumerate(xs):
                if rng.randrange(7)==0:
                    entries.append((min(x,z),i,j,"active"))
                if i<j and rng.randrange(4)==0:
                    entries.append((abs(x-z),i,j,"cross"))
        owned={}
        used=set()
        for e in sorted(entries,reverse=True):
            w,i,j,t=e
            who=next((f for f in owned if i in f[1:3] or j in f[1:3]),None)
            if who is None:
                who=e
                owned[e]=set()
            for a in range(1,21):
                if (t=="active" and w>=a) or (t=="cross" and min(xs[i],xs[j])<a<=max(xs[i],xs[j])):
                    owned[who].add(a)
        for f,S in owned.items():
            assert len(S)<=5*f[0]
            tests+=1
    return tests


def margins():
    tested=0
    for c in range(1,30):
        for power in range(1,30):
            b=10**6
            D=3*power+4+2*c
            B=10*(D+power+2)*b
            e=1000*B
            assert (D+1)*b<4*B and power*b<4*B
            assert power-1-F(D,2)<-c-3
            assert 100-b*F(D,2)<-b*c
            assert 200*B-e<-5
            assert 10**5*B-200*B-10>4*B
            assert 30*B+1<180*B
            tested+=1
    return tested


if __name__=="__main__":
    print("Mass update pairs",updates())
    print("Interiors touching multiple rails",path_tests())
    print("Matched cover charges",covers())
    print("Power inequalities",margins())
