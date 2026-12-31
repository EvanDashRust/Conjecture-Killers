"""Finite controls for the last-turn residue proof. No graph comparison by computer."""
from random import Random
from math import gcd
rng=Random(712)
assert __debug__


def sample(d):
    # Artificial strict nesting. Break unit alignment between every two
    # consecutive triples. Splitting there would leave no long chain.
    L=2**60
    J=1024*L
    x=J-L+10
    z=x+6000*d+2000
    Q=z-x+5
    assert Q**2<L//100
    rows=[]
    for i in range(d+1):
        T=[]
        for j in range(3):
            s=z-x
            u=d+s%d
            assert d<=u<s/1000 and (u-s)%d==0
            T.append((x,z,u))
            if j==0:x+=1;z-=1
            else:x+=rng.randint(2,6);z-=rng.randint(2,6)
        rows.append(T)
    triples=rows[:d]; ends=rows[d][:2]
    gains=[]
    for T in triples:
        first=[]
        for j in (0,1):
            a,b,c=T[j]; u,v,w=T[2]
            assert a<u<v<b
            first.append(c+w+b-v-u+a)
        gains.append(first)
        assert (first[0]-first[1]-2)%d==0
        assert max(map(abs,first))<=3*Q
    base=sum(j for i,j in gains)
    residues={(base+2*r)%d for r in range(d+1)}
    assert len(residues)==d//gcd(2,d)
    start=Q
    price0=2**rng.randrange(1,10)
    prices=[2**rng.randrange(1,10) for _ in ends]
    straight=[e[0]-start+price0+p for e,p in zip(ends,prices)]
    assert (straight[1]-straight[0])%2
    k=next(i for i in (0,1) if (J//2-straight[i])%d in residues)
    m=next(r for r in range(d+1) if (straight[k]+base+2*r-J//2)%d==0)


    # Construct ordered path segments and compare to the algebraic bill.
    cur=start; total=price0; segments=[]
    for i,T in enumerate(triples):
        x1,z1,u1=T[0 if i<m else 1];x3,z3,u3=T[2]
        segments.extend([(cur,x1),(z3,z1)])
        total+=x1-cur+u1+z1-z3+u3
        cur=x3
    segments.append((cur,ends[k][0]))
    total+=ends[k][0]-cur+prices[k]
    S=sorted(segments)
    assert all(a<=b for a,b in S)
    assert all(a>b for (_,b),(a,_) in zip(S,S[1:]))
    assert not any(a<=ends[k][1]<=b for a,b in S)
    assert total==straight[k]+sum(v[0 if i<m else 1] for i,v in enumerate(gains))
    wanted=total-J//2
    assert 500*L<wanted<520*L and wanted%d==0
    lo=(Q**2+d-1)//d
    hi=(99*L//100)//d
    r=wanted//d-1022*lo
    assert 0<=r<=1022*(hi-lo)
    adj=0
    for _ in range(1022):
        extra=min(hi-lo,r);r-=extra;adj+=d*(lo+extra)
    assert r==0 and total-adj==J//2
    return m


def forest():
    # Verify lower bound with generous unmatched tolerance.
    for d in range(1,10000):
        L=1000*d*d
        leaves=L//(1000*d)
        kept=(L-L//100)//2
        triples=(kept-2*leaves-4*leaves)//3-L//100
        assert triples>L//8
        assert triples>2*leaves*d
    print("forest sample bounds through d=9999")


if __name__=="__main__":
    forest()
    vals=[sample(d) for d in range(1,1001)]
    print("interrupted reverse paths with both endpoint options",len(vals))
    print("largest count of early choices",max(vals))
    print("OK. No claim of model realisability or end-to-end verification.")
