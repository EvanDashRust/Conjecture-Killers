"""Finite crossing and repetition tests for repeated_power_rank.md."""
from itertools import combinations,product
from math import gcd
from check_power_matching import money,cross


def run(n,L,max_arm=8):
    valid=forced=anchors=0
    for X in combinations(range(n),4):
        Y=[i for i in range(n) if i not in X]
        for f in product(Y,repeat=len(X)):
            if any(i>=j for i,j in zip(X,f)):
                continue
            for ps in product((1,2,4,8),repeat=4):
                e=list(zip(X,f,ps))
                if any((j-i)*L<=p for i,j,p in e):
                    continue
                K=money(n,e,L)
                if K is None:
                    continue
                valid+=1
                E=[(i*L,j*L,p) for i,j,p in e]
                g=gcd(*K)
                g0=g//gcd(g,2)
                for i,j,k in combinations(E,3):
                    if i[1]==j[1] and k[0]<i[1]<k[1]:
                        s=lambda e:e[1]-e[0]-e[2]
                        assert s(k)>=2*j[2]+s(j)-s(i)
                        forced+=1
                    if cross(i,j) and cross(i,k) and cross(j,k):
                        assert j[2]%g0==0
                pool={e for e in E if e[2]%g0==0}
                keep=[]
                while pool:
                    C=[pool.pop()]
                    for u in C:
                        for v in list(pool):
                            if cross(u,v) or u[1]==v[1]:
                                C.append(v)
                                pool.remove(v)
                    tips=sorted(set(t for e in C for t in e[:2]))
                    keep.extend(e[0] for e in C if e[0] in tips[1:-1])
                anchors+=len(keep)
                assert all(abs(x-y)>=g0 for x,y in combinations(keep,2))
                for mask in range(1<<len(E)):
                    sub=[e for i,e in enumerate(E) if mask>>i&1]
                    if not any(cross(i,j) for i,j in combinations(sub,2)):
                        assert len(K)>len(sub)
    print('sites',n,'gap',L,'valid',valid,'tied payments',forced,'retained starts',anchors)


if __name__=='__main__':
    for L in (3,7,13):
        run(6,L)
