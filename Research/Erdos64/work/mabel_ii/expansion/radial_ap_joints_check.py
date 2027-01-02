"""Finite checks for assigned destinations and the two image counts."""
from fractions import Fraction
from itertools import permutations, combinations, product
from random import Random

rng = Random(15329)


def sample():
    # Two reserved blue names and one optional gray. Uniform padding.
    total = 0
    for K in range(1, 36):
        for d in range(3, 80):
            hit = (1-(1-Fraction(1,3*K))**(d-2))/27
            assert hit >= Fraction(1,500)*min(Fraction(d,K),1)
            assert Fraction(d,9*K) == d*Fraction(1,3*K)*Fraction(1,3)
            total += 1
    print("padded representative and heavy-label probabilities", total)


def pullback():
    checked = 0
    for _ in range(7000):
        n = rng.randint(15,90)
        tip = 0
        old = []
        changed = []
        old_tips = {}
        while tip+4<n:
            s = rng.randint(1,3)
            a,b=tip,tip+s
            joint=("j",tip)
            piece = [a]+[("x",a,j) for j in range(rng.randint(1,8))]
            piece += [joint]+[("x",b,j) for j in range(rng.randint(1,8))]+[b]
            for v in piece:
                if isinstance(v,tuple) and v[0]=="x":
                    old_tips[v]=(a,b,v[1])
            changed.extend(piece)
            old.append((a,b))
            tip = b+1
            for j in range(rng.randint(0,3)):
                changed.append(tip)
                tip+=1
        labels = [j for j in changed if isinstance(j,int)
                  and all(j not in (a,b) for a,b in old)]
        if not labels:
            continue
        options=[]
        for site in old_tips:
            y = rng.choice(labels)
            i,j = sorted((changed.index(site), changed.index(y)))
            options.append((i,j,site,y,rng.randint(1,300)))
        rng.shuffle(options)
        spans=set()
        by_piece={}
        for i,j,v,y,w in options:
            span=set(range(i,j))
            if span&spans:
                continue
            spans |= span
            a,b,x = old_tips[v]
            by_piece.setdefault((a,b),[]).append((w,x,y))
        returned=set()
        before=after=0
        for pairs in by_piece.values():
            assert len(pairs)<=2
            before+=sum(z[0] for z in pairs)
            w,x,y=max(pairs)
            after+=w
            new=set(range(min(x,y),max(x,y)))
            assert not returned&new
            returned |= new
        assert before<=2*after
        checked+=1
    print("disjoint price pullbacks to initial carrier",checked)


def conflicts():
    count=0
    for m in range(1,8):
        for d in range(1,10):
            for a,b in product([1,2,4,8,16,32],repeat=2):
                U=128
                X=[m+a,m-a+U]
                Y=[m+d+b,m+d-b+U]
                assert len(set(X)&set(Y))<=1
                if set(X)&set(Y):
                    assert d+a+b in [2*max(a,b),U]
                count+=1
    print("true-price image pairs and one conflict",count)


def first_contacts():
    count=0
    for k in range(2,10):
        for p in range(1,k):
            for x in (0,p,k):
                for d in (1,2):
                    y,z = [a for a in [0,p,k] if a!=x]
                    if x == k:
                        y,z = z,y
                    u,v=17,25
                    costs={(x,y):d+u,(x,z):d+v,(y,z):u+v}
                    def excess(a,b):
                        return costs[a,b]-abs(a-b)
                    h = excess(x,y)+excess(x,z)-excess(y,z)
                    if x==p:
                        assert h==2*d
                    else:
                        assert h==2*(d-abs(y-x))
                    count+=1
    print("exposed paid tip and aligned first-leg identities",count)


def balance():
    cases=0
    for m in range(4,110):
        for f in range(0,m+1):
            for t in range(0,min(f,m-f)+1):
                h=m-f-t
                assert 4*f+3*h-2*m == m-2*t+f-t
                assert (4*f+3*h<=2*m)==(2*t==m and f==t)
                cases+=1
    print("station balance with retained opposite-pole charges",cases)


if __name__=="__main__":
    sample()
    pullback()
    conflicts()
    first_contacts()
    balance()
