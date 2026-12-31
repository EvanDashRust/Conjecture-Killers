"""Finite controls for repeated_three_rails.md and repeated_left_pair.md.

Tests the rank grouping, the hidden-index rule for ties, the complementary
pair-pivot placements and basic sums. No comparison-class assumptions enter.
"""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

rng=Random(64012341)
stats=Counter()


def displacements(R,two_x,large_cut=16):
    # Each pair has a distinct X first site. Second X sites can coincide.
    # Essential order checks in both local orientations.
    blocks=[]
    def rec(owners):
        if not owners:return
        X=[(u,v,i) for i in owners for u,v in R[i]]
        n=len(X)
        L={t:j for j,t in enumerate(sorted(X,key=lambda q:(q[0],-q[1],q[2])),1)}
        J={t:j for j,t in enumerate(sorted(X,key=lambda q:(q[1],-q[0],-q[2])),1)}
        assert len(L)==n==len(J)
        p=max(X,key=lambda t:abs(J[t]-L[t]))
        d=abs(L[p]-J[p])
        if L[p]>J[p]:
            L={t:n+1-v for t,v in L.items()}
            J={t:n+1-v for t,v in J.items()}
            orient=-1
        else:orient=1
        def xx(t):return orient*t[0]
        def zz(t):return orient*t[1]
        a=L[p]
        assert J[p]==a+d
        assert all(v<=d+1 for v in Counter(t[0] for t in X).values())
        assert all(v<=d+1 for v in Counter(t[1] for t in X).values())
        for dim,v1,v2 in [(0,L,J),(1,J,L)]:
            tie={}
            for t in X:tie.setdefault(t[dim],[]).append(t)
            for group in tie.values():
                s=[v2[t] for t in sorted(group,key=v1.get)]
                assert s==sorted(s,reverse=True)
        tails={i:[(u,v,i) for u,v in R[i]] for i in owners}
        assert all(abs(L[T[0]]-L[T[1]])<=3*d+1 for T in tails.values())
        if d>=large_cut:
            later=[t for t in X if L[t]>a and J[t]<J[p]]
            assert len(later)>=d
            rng.shuffle(later)
            chosen=later[:d]
            assert all(a<L[t]<=a+2*d and a-d<J[t]<a+d for t in chosen)
            B={t[2] for t in chosen}|{p[2]}
            assert 2*(len(B)-1)>=d-1
            if two_x:
                margin=10*d+20
                xlo,xhi,zlo,zhi=a-3*d,a+5*d,a-2*d,a+2*d
            else:
                margin=6*d+10
                xlo,xhi,zlo,zhi=a-1,a+2*d+1,a-d-1,a+3*d+1
            for i in B:
                t,u=tails[i]
                assert xlo<=L[t]<=xhi and xlo<=L[u]<=xhi
                assert zlo<=J[t]<=zhi and zlo<=J[u]<=zhi
                if i==p[2]:continue
                X1,X2=sorted([xx(t),xx(u)])
                Z1,Z2=sorted([zz(t),zz(u)])
                if two_x:
                    assert X2>=xx(p) and Z2<=zz(p)
                    if xx(p) in (X1,X2):stats['pivot X ties']+=1
                    elif Z1==zz(p):stats['pivot Z ties']+=1
                    elif X1>xx(p):stats['full crossing partners']+=1
                    else:
                        assert X1<xx(p)<X2 and Z2<zz(p)
                        stats['X split partners']+=1
                else:
                    assert X1>xx(p) and Z1<=zz(p)
                    if zz(p) in (Z1,Z2):stats['second-rail pivot ties']+=1
                    elif Z2<zz(p):stats['second-rail full crossing partners']+=1
                    else:
                        assert Z1<zz(p)<Z2
                        stats['second-rail split partners']+=1
            stats['large blocks']+=1
        else:
            B={p[2]}
            margin=300 if two_x else 200
            stats['small blocks']+=1
        bverts=[v for i in B for v in tails[i]]
        blocks.append((min(t[0] for t in bverts),max(t[0] for t in bverts),
                       min(t[1] for t in bverts),max(t[1] for t in bverts)))
        low=[i for i in owners if max(L[t] for t in tails[i])<a-margin]
        high=[i for i in owners if min(L[t] for t in tails[i])>a+margin]
        assert not set(low+high)&B
        assert len(owners)-len(low)-len(high)<=800*max(1,d)
        rec(low)
        rec(high)
    rec(list(range(len(R))))
    blocks.sort()
    for b,c in zip(blocks,blocks[1:]):
        assert b[1]<c[0] and b[3]<c[2]
        stats['separated blocks']+=1
    stats['systems']+=1


def rank_tests():
    # Small complete rectangular tests with unrestricted repeated destinations.
    for n in range(1,5):
        for ys in product(range(2),repeat=n):
            for zs in product(range(2),repeat=n):
                A=[((i,n+ys[i]),(i,n+3+zs[i])) for i in range(n)]
                B=[((i,zs[i]),(n+ys[i],zs[i])) for i in range(n)]
                for table,is_x in [(A,False),(B,True)]:
                    for sx,sz in product([-1,1],repeat=2):
                        R=[tuple((x*sx,z*sz) for x,z in row) for row in table]
                        displacements(R,is_x,large_cut=1)
    for _ in range(800):
        n=rng.choice((23,90,170,300))
        a=rng.choice((1,2,n//2,n))
        b=rng.choice((1,2,n//2,n))
        y=[rng.randrange(a) for i in range(n)]
        z=[rng.randrange(b) for i in range(n)]
        sx,sz=rng.choice((-1,1)),rng.choice((-1,1))
        R=[((i*sx,2*y[i]*sz),(i*sx,(2*z[i]+1)*sz)) for i in range(n)]
        displacements(R,False)
        R=[((i*sx,z[i]*sz),((n+y[i])*sx,z[i]*sz)) for i in range(n)]
        displacements(R,True)
    # Local reversals with globally ordered blocks.
    for _ in range(20):
        R=[]
        for k in range(30):
            for i in range(40):
                R.append(((100*k+i,100*k+39-i),(100*k+41+i,100*k+39-i)))
        displacements(R,True)


def arithmetic():
    for _ in range(15000):
        f,i=sorted(rng.sample(range(200),2))
        y,z=sorted(rng.sample(range(200),2))
        pf,pi=[rng.randrange(1,200) for j in range(2)]
        lf=f+z+pf
        li=i+y+pi
        Delta=i-f+z-y-pi-pf
        assert lf+li+Delta==2*(i+z)
        stats['inversion trials']+=1
    for _ in range(4000):
        # The split layout frees the low range beyond the chosen pivot.
        m=rng.randint(3,40)
        ys=[rng.randint(0,10) for i in range(m)]
        zs=[rng.randint(11,20) for i in range(m)]
        j=min(range(m),key=lambda i:ys[i])
        unused=[i for i in range(m) if ys[i]>ys[j]]
        assert all(ys[j]<ys[i]<zs[j] for i in unused)
        stats['strict split layouts']+=1


if __name__=='__main__':
    rank_tests()
    arithmetic()
    for k in sorted(stats):print(k,stats[k])
