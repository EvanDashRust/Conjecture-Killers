"""Clear endpoint and parity tests for the prefix and short-rail arguments."""
from collections import Counter
from itertools import combinations,product
from random import Random


def gain(S,t):
    assert t>=0
    return 2*sum(x<=t for x in S)-t


def drop(A,B,a,b,v,D):
    t=D-v
    assert a+b>=t and max(a,b)<t
    na,nb=t-1-b,t-1-a
    assert 0<=na<a and 0<=nb<b and a-na==b-nb
    holes=0
    for x in range(na+1,a+1):
        assert nb<t-x<=b
        assert x not in A or t-x not in B
        holes+=int(x not in A and t-x not in B)
    assert gain(A,na)+gain(B,nb)-gain(A,a)-gain(B,b)==2*holes
    return na,nb,holes


def suffix_checks():
    count=hits=0
    # Enumerate all nonempty sets with nominal caps at most six.
    # Nominal upper endpoints need not be attained.
    for a,b in product(range(1,7),repeat=2):
        AA=[{x+1 for x in range(a) if w>>x & 1} for w in range(1,1<<a)]
        BB=[{x+1 for x in range(b) if w>>x & 1} for w in range(1,1<<b)]
        for D in [4,8,16]:
            for t in range(max(a,b)+1,min(D,a+b+1)):
                for A,B in product(AA,BB):
                    if any(t-x in B for x in A):
                        continue
                    x,y,h=drop(A,B,a,b,D-t,D)
                    count+=1
                    hits+=int(h==0)
    print("Exhaustive suffix steps",count,"tight",hits,flush=True)


def iterated():
    rng=Random(3644)
    c=Counter()
    for _ in range(5000):
        P=1<<rng.randrange(5,10)
        n=rng.randrange(1,P//5+1)
        v=rng.randrange(1,n+1)
        a,b=sorted(rng.choices(range(P,2*P+1),k=2))
        A={x for x in range(1,a+1) if rng.randrange(3)}
        B={x for x in range(1,b+1) if rng.randrange(2)}
        sums={D-v for D in [1<<i for i in range(2,P.bit_length()+3)]}
        for y in list(B):
            if any(t-y in A for t in sums):
                B.remove(y)
        cost=0
        for S,l in [(A,a),(B,b)]:
            running=0
            for x in range(1,l+1):
                running+=1 if x in S else -1
                cost=max(cost,running)
        slack=cost-gain(A,a)+cost-gain(B,b)
        x,y=min(a,2*P-v-1),min(b,2*P-v-1)
        dx=a-x+b-y
        _,nb,h=drop(A,B,x,y,v,2*P)
        cut=2*P-a
        assert abs(nb-cut)<=v+1
        assert gain(B,cut)>=-slack-dx-v-1
        c["trims"]+=bool(dx)
        c['coincident']+=a==b
        c['common']+=1
        # Start again with an agreed height. Track the total price error.
        z=cut
        balance=gain(A,z)+gain(B,z)
        total=0
        depth=0
        while z>v+4:
            D=1<<(z-1).bit_length()
            if z>D-v-1:
                before=z
                z=D-v-1
                balance-=2*(before-z)
                c["last_trim"]+=1
            u,w,h=drop(A,B,z,z,v,D)
            assert u==w
            z=u
            total+=h
            depth+=1
            assert 2*total<=2*cost-balance
        c["depth"]+=depth
        c["maximum"]=max(c["maximum"],depth)
    print("Telescoping at different heights",dict(sorted(c.items())),flush=True)


def ternary_guard():
    c=Counter()
    for n in range(3,9):
        m=1<<n
        # Every triple of positions has a failed binary relation.
        f=[((i*i+3*i)//7)&1 for i in range(3*m+1)]
        zz=range(m,2*m,max(1,m//12))
        local=Counter()
        for a,b,d in combinations(zz,3):
            w=[a+b-d,a+d-b,b+d-a]
            assert len(set(w))==3 and min(w)>0 and max(w)<3*m
            ok=False
            for i,j in combinations(range(3),2):
                z=(w[i]+w[j])//2
                assert z in (a,b,d)
                if f[w[i]]==f[w[j]]:
                    local[z,abs(w[i]-z)]+=1
                    ok=True
            assert ok
            c["triples"]+=1
        assert all(x<=2*len(zz) for x in local.values())
        c["orders"]+=1
    print("Three-center reflection charges",dict(sorted(c.items())))


def obstruction():
    # One-parity labels and only boundedly many central exceptions.
    # The long width grows and every fixed fraction has many r-runs.
    total=checks=0
    for r in range(4,10):
        q=1<<(r+4)
        P=q*q
        w=q//16
        allowed=set(range(2*w,q//2-w))
        ordinary={i for i in range(q,2*q) if i%q in allowed}
        special=set(range(P-1,P+3))
        for a,b in product(allowed,repeat=2):
            assert w<a+b<q-w
        for shift in range(-w,w+1):
            for x in special:
                assert all((x+y+shift)%q!=0 for y in ordinary)
                checks+=len(ordinary)
        assert min(special)*2+8>2*P
        assert max(special)*2+P//2<4*P
        total+=1
    print("Periodic weak-density controls",total,"mixed pairs",checks)


if __name__=='__main__':
    assert __debug__
    suffix_checks()
    iterated()
    ternary_guard()
    obstruction()
