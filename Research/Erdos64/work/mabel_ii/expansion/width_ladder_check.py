"""Finite controls for width_ladder, width_short_support and width_residue."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random
from math import gcd

C=Counter()
rng=Random(642027)


def seg(p,i,j):
    return p[i:j+1] if i<=j else p[j:i+1][::-1]


class Ladder:
    def __init__(self,k):
        # Ranks are zero-based here. Include open rail and rung positions.
        self.k=k
        self.access={}
        self.side=[[(s,i) for i in range(2*k-1)] for s in range(2)]
        self.rung=[]
        self.edges=set()
        for s,row in enumerate(self.side):
            for i,x in enumerate(row):
                self.access[x]=(i//2,s,i,[x])
            self.add(row)
        for j in range(k):
            r=[self.side[0][2*j],*(('r',j,i) for i in range(3)),self.side[1][2*j]]
            self.rung.append(r)
            self.add(r)
            for i,v in enumerate(r[1:-1],1):
                self.access[v]=(j,0,2*j,seg(r,i,0))
        t=self.side[0][-1]
        self.add([t,'c',self.side[1][-1]])
        self.access['c']=(k-1,0,2*k-2,['c',t])

    def add(self,seq):
        self.edges.update(frozenset((x,y)) for x,y in zip(seq,seq[1:]))

    def outward(self,v,low,finish):
        j,s,i,out=self.access[v]
        out=list(out)
        for rank in range(j-1,low,-1):
            if finish is not None and rank==low+1 and s==finish:
                break
            out+=seg(self.side[s],i,2*rank)[1:]
            out+=self.rung[rank][::1-2*s][1:]
            i=2*rank
            s=1-s
        out+=seg(self.side[s],i,0)[1:]
        if finish is not None:
            assert finish==s
        return out

    def test(self):
        for x,(i,s,ix,xleg) in self.access.items():
            if i>=1:
                arm=self.outward(x,0,None)
                assert arm[0]==x and len(arm)==len(set(arm))
                assert set(arm)&set(self.rung[0])=={arm[-1]}
                assert len(arm)-1>=4*(i-1)
                assert all(frozenset(e) in self.edges for e in zip(arm,arm[1:]))
                C['outer-bypass departures']+=1
            for y,(j,*_) in self.access.items():
                if j-i<4:
                    continue
                path=self.side[s][:ix]+xleg[::-1]+['new']+self.outward(y,i,1-s)
                assert len(path)==len(set(path))
                assert {path[0],path[-1]}=={row[0] for row in self.side}
                edges={frozenset(e) for e in zip(path,path[1:])}
                assert edges-self.edges=={frozenset((x,'new')),frozenset(('new',y))}
                whole=sum(all(frozenset(e) in edges for e in zip(r,r[1:]))
                          for r in self.rung[i+1:j])
                assert whole>=j-i-2
                C['rank jump traversals']+=1


def simultaneous():
    for t in range(1,16):
        for _ in range(120):
            L=Ladder(6*t+2)
            seq=[L.side[0][0]]
            last=0
            for i in range(t):
                a=6*i+rng.randint(1,2)
                b=6*i+rng.randint(3,5)
                x,y=rng.randint(1,3),rng.randint(1,3)
                p=L.rung[a][:x+1]
                q=L.rung[b][:y+1]
                w=('link',a)
                L.add([p[-1],w,q[-1]])
                seq+=L.side[0][last+1:2*a]+p+[w]+q[::-1]
                last=2*b
            seq+=L.side[0][last+1:]+['c']+L.side[1][::-1]
            assert len(set(seq))==len(seq)
            assert all(frozenset(e) in L.edges for e in zip(seq,seq[1:]))
            assert len(set(seq)&set(L.side[1]))==len(L.side[1])
            C['simultaneous left-only traversals']+=1


def order():
    for k in range(1,8):
        for right in permutations(range(k)):
            length=[]
            for i,y in enumerate(right):
                length.append(1+max([length[j] for j in range(i) if right[j]<y] or [0]))
            groups=[[right[i] for i,j in enumerate(length) if j==q] for q in set(length)]
            assert all(g==sorted(g,reverse=True) for g in groups)
            assert max(map(len,groups))*max(length)>=k
            C['increasing and decreasing rank tests']+=1


def exponents():
    half=F(1,2)
    for i,j in product(range(1,40),range(1,26)):
        a,b=F(i,1000),F(j,1000)
        if 13*a+20*b>=half:
            continue
        eps=(half-13*a-20*b)/41
        r=half-a-b-eps
        L=half+a+2*b+2*eps
        q=L-r
        k=half-3*a-5*b-6*eps
        j0=1-L
        m=r-b
        assert r>0 and k>q and j0-q>k
        assert 1-r+j0<1-b and 1-L+1-r<1-b
        assert 2*k-2*q>L and 3*(1-k-r)<m
        assert half+a<1-b and 1-b-eps/2<1-b
        C['strict ladder exponent budgets']+=1
    for i in range(530):
        eta=F(i,530*53)
        extra=(half-F(53,2)*eta)/34
        a,b=eta/2+extra,eta+extra
        xi=(a-eta/2)/(2*(1-eta))
        assert 13*a+20*b<half and b>eta
        assert 1+(half-a)/(1-eta)<F(3,2)-xi
        assert (half-a)/(1+half-eta-a)<F(1,3)
        C['support exponent budgets']+=1
    assert (half-F(1,26))/(1+half-F(1,26))==F(6,19)


def mixing():
    # Each update moves half the mass on a disjoint matching. Track mass
    # that never moved via an omitted pair and never hit a deleted site.
    for n in range(4,18):
        for _ in range(20):
            deleted=set(rng.sample(range(n),rng.randrange(0,n//3+1)))
            v=[int(i not in deleted) for i in range(n)]
            cost=len(deleted)
            scale=1
            for j in range(15):
                q=list(range(n))
                rng.shuffle(q)
                u=[2*x for x in v]
                scale*=2
                for i,k in zip(q[::2],q[1::2]):
                    if i in deleted or k in deleted or rng.randrange(10)==0:
                        cost+=1
                        u[i],u[k]=v[i],v[k]
                    else:
                        u[i]=u[k]=v[i]+v[k]
                v=u
                assert 0<=min(v)<=max(v)<=scale
                assert n*scale-sum(v)<=cost*scale
                C['dropped-move mass bounds']+=1


def signs():
    for s in range(1,71):
        g=s//gcd(2,s)
        names=[j for j in range(s) if (2*j)%s==0]
        for u,v,w in product(names,repeat=3):
            l=(u+v)%s+s
            assert l%g==0 and len(range(0,l+1,g))<=2*l/g
            for i in range(l+1):
                exit_price=(u+w-i)%s
                assert (exit_price+i-u-w)%s==0
                assert ((exit_price+l-i-v-w)%s==0)==(i%g==0)
                C['two orientations at a fixed far anchor']+=1
    for missing in product(range(2),repeat=2):
        assert any(all((u,v)!=missing for u in range(2)) for v in range(2))
        C['usable common far poles']+=1


if __name__=='__main__':
    for n in range(3,15):
        Ladder(n).test()
    simultaneous()
    order()
    exponents()
    signs()
    mixing()
    for k in sorted(C):
        print(k,C[k])
