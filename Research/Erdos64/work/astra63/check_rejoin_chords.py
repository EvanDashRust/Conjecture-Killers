"""Local checks of the rejoining and coverage proof. Python 3.10+."""
from fractions import Fraction as F
from itertools import permutations,combinations_with_replacement


def sums(menus):
    X={0}
    for M in menus:
        X={x+y for x in X for y in M}
    return X


def hit(X):
    return any(x>=4 and not x&(x-1) for x in X)


def physical():
    E=[(0,2)]+[(i,(i+1)%6) for i in range(6)]
    adj=[{b if a==i else a for a,b in E if i in (a,b)} for i in range(6)]
    def paths(u,v,seen):
        if u==v:
            yield seen
            return
        for x in adj[u]-seen:
            yield from paths(x,v,seen|{x})
    for u,v in ((3,5),(5,3)):
        costs={len(p)+len(q) for p in paths(1,u,{1})
               for q in paths(4,v,{4}) if p.isdisjoint(q)}
        assert costs=={5,6}
    print("Both physical crossing menus", sorted(costs))
    tested=0
    for seq in permutations(range(4)):
        def normal(t):
            return (t[0]<2)!=(t[1]<2) and (t[2]<2)!=(t[3]<2)
        def separating(t):
            a,b,c,d=t
            return normal((a,d,b,c))
        if normal(seq) and not separating(seq):
            a,b,c,d=seq
            assert separating((b,a,c,d)) and separating((a,b,d,c))
            tested+=1
    print("Interlacing changes",tested)


def circuits():
    menus=((2,5,6),(3,4,5,6),(4,5),(3,4,5),(3,4,5,6,7),(4,5,6,7))
    total=exceptions=0
    for n in range(2,12):
        for c in combinations_with_replacement(range(6),n):
            x=sums(menus[i] for i in c)
            if hit(x):continue
            total+=1
            if c==(0,2):
                assert min(x)==6 and max(x)==11
                exceptions+=1
            else:
                assert x==set(range(min(x),max(x)+1))
                assert min(x)>8 and max(x)<=2*min(x)-3
                assert sum(i!=0 for i in c)>=2
    print("Short circuit misses",total,"exceptional types",exceptions)


def stars():
    # Try the worst center bound, each cardinality, each combination of
    # neighbor scales. Check actual upper and lower endpoints directly.
    tested=0
    for p in (8,16,32,64):
        choices=[(4,7)]+[(q-1,2*q-5) for q in (8,16,32,64,128)]
        for k in range(1,min(7,(2*p-1)//3)+1):
            for t in range(1,p):
                if p+t<3*k:continue
                u=k+3-2*t
                if u<1 or 2*p-u<p+t:continue
                for ns in combinations_with_replacement(choices,k):
                    lo=p+t
                    hi=2*p-u
                    intervals={(lo,hi)}
                    for v,w in ns:
                        intervals.update({(a+v,b+w) for a,b in intervals})
                    assert any(1<<(a-1).bit_length()<=b for a,b in intervals)
                    tested+=1
    print("Worst-bound star trials",tested)


def count():
    q=F(1,5)
    w=F(9,20)
    r=F(7,20)
    assert q+w+r==1
    values=[0,1/q,1/q+1/w,1/q+2/w,1/q+3/w]
    mu=2/q+3/w
    # Transition of state i on the requested colour only.
    for i,prob in enumerate((q,w,w,w,q)):
        new=values[i+1] if i+1<len(values) else mu
        assert (new-values[i])*prob==1
    assert q*mu/r+max(values)==F(445,21)
    assert 6*F(890,21)*5+7*3==F(9047,7)
    assert 9047+7*3==9068<1300*7
    assert 9068*3+7==27211
    for n in range(1,4096):
        assert 2**n<(2*n)**400
        if n<=210:
            assert 2**n<(2*n)**100
    print("Exact progress and rounding checks through 4095")


if __name__=="__main__":
    physical()
    circuits()
    stars()
    count()
