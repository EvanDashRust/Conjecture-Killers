"""Elementary arithmetic and finite model controls, no third-party packages."""
from itertools import combinations, product
from collections import Counter
from random import Random

def pop(x):
    return x.bit_count()

def two_point():
    count=0
    for s in range(2,33):
        for a,b in product(range(17),repeat=2):
            # Means 16. Couple opposite signs.
            u,v=(16+a)**s,(16-a)**s
            p,q=(16-b)**s,(16+b)**s
            lhs=(2*s-1)*(u*p+v*q)+(u*q+v*p)
            assert lhs>=4*s*(16**(2*s))
            count+=1
    return count

def finite_correlations():
    count=0
    d=3
    words=range(2**d)
    # Equal specified bits have probability (2s-1)/(4s)
    for s in (2,3,4,5,8):
        K=[[(2*s-1)**(d-pop(x^y)) for y in words] for x in words]
        for a in range(2**len(words)):
            X=[x for x in words if a>>x&1]
            col=[sum(K[x][y] for x in X) for y in words]
            for b in range(2**len(words)):
                v=sum(col[y] for y in words if b>>y&1)
                assert v*(4**(d*s)) >= (pop(a)*pop(b))**s * (4*s)**d
                count+=1
    return count

def constants():
    for s in (2,3,5,9,100):
        d=1<<(60*s)
        r=1<<(35*s)
        L=1<<(12*s)
        invtheta=25**s
        assert 16*d*invtheta<r*r
        assert 32*d*invtheta<r*r
        assert 1000*s*invtheta**2<d
        assert L>invtheta**2
        assert (L+3*s)*2*r<d
        assert 2*L<d
    return 5

def neighbors(d, x,mask,r):
    return [y for y in range(1<<d) if
            ((x^y)&~mask)==0 and pop(x^y)<=r]

def graph_control():
    d=3
    G={}
    def connect(H,x,y):
        H.setdefault(x,set()).add(y)
        H.setdefault(y,set()).add(x)
    idx=2**d
    for x in range(idx):
        for mask in (3,5,6):
            for y in neighbors(d,x,mask,1):
                connect(G,idx,y)
            idx+=1
    A={}
    z=idx
    idx+=1
    for x in range(1<<d):
        for y in G[x]:
            for a,b in ((x,idx),(idx,idx+1),(idx+1,y),(z,idx),(z,idx+1)):
                connect(A,a,b)
            idx+=2
    count=0
    for H in (G,A):
        for a,b in combinations(H,2):
            ban={a,b}
            root=next(x for x in H if x not in ban)
            walk=[root]
            seen=ban|{root}
            for x in walk:
                for y in H[x]:
                    if y not in seen:
                        walk.append(y)
                        seen.add(y)
            assert len(seen)==len(H)
            count+=1
    return count

def modular_control():
    labels={7,10,11,12,13,14,15}
    assert {(a-b)%16 for a,b in product(labels,repeat=2)}==set(range(16))
    R=8192
    V={(k*R//16+i)%R for k in labels for i in range(-3*R//128,3*R//128+1)}
    assert not V&{(-x)%R for x in V}
    checks=0
    for i in range(R):
        for a in sorted(labels):
            ta=(a*R//16-i)%R
            tb=(ta-i)%R
            b=((tb+R//32)//(R//16))%16
            if b in labels:
                other=(b*R//16+i)%R
                diff=(other-ta+R//2)%R-R//2
                if abs(diff)<=R//32:
                    start=ta-3*R//128+max(diff,0)
                    for x in range(start,start+R//64):
                        assert (x+i)%R in V and (x-i)%R in V
                    checks+=1
                    break
        else:
            raise AssertionError(i)
    rng=Random(6417)
    for _ in range(10000):
        i,j=rng.randrange(R),rng.randrange(R)
        ban={(a*i+b*j-e)%R for a,b in product((1,-1),repeat=2) for e in range(3)}
        for a,b in product((1,-1),repeat=2):
            u=(a*i+b*j)%R
            for e in range(3):
                assert (-u-e)%R in ban
        checks+=1
    powers={2**i for i in range(1,64)}
    assert len({T-P for P in powers for T in powers if T>P})==len(powers)*(len(powers)-1)//2
    return checks

if __name__=="__main__":
    print("two_point",two_point())
    print("correlations",finite_correlations())
    print("constant_choices",constants())
    print("two_deletions",graph_control())
    print("moduli",modular_control())
