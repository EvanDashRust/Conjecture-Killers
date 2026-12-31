"""Finite arithmetic and lifted-path controls, Python 3.10+, no packages."""
from itertools import combinations, product
from collections import Counter
from check_dyadic_slack_rank import cycle_masks


def degrees(n,E):
    a=[0]*n
    for i,j in E:
        a[i]+=1
        a[j]+=1
    return a


def c(a):
    return sum(2-(d+1)//2 for d in a)


def folds(n,E,count):
    a=degrees(n,E)
    adj=[set() for i in range(n)]
    for x,y in E:
        adj[x].add(y)
        adj[y].add(x)
    for i,j in combinations(range(n),2):
        common=adj[i]&adj[j]
        assert len(common)<2
        h=len(common)
        b=sum(a[v]%2 for v in common)
        def shrink(x):
            return (i if x==j else x)-(x>j)
        T={}
        for e in E:
            p,q=sorted(map(shrink,e))
            if p!=q:T.setdefault((p,q),[]).append(e)
        F=list(T)
        assert c(degrees(n-1,F))-c(a)==-2+(j in adj[i])+b+(a[i]+1)//2+(a[j]+1)//2-(a[i]+a[j]-h+1)//2
        count['folds']+=1
        for mask in cycle_masks(n-1,F):
            L=mask.bit_count()
            if L&(L-1):continue
            chosen=[T[e] for k,e in enumerate(F) if mask>>k&1]
            assert all(len(g)==1 for g in chosen)
            W=[g[0] for g in chosen]
            d=degrees(n,W)
            assert d[i]==d[j]==1 and d.count(2)==L-1
            count['power lifts']+=1


def run():
    C=Counter()
    for n in range(3,7):
        base=list(combinations(range(n),2))
        for z in range(1<<len(base)):
            E=[e for k,e in enumerate(base) if z>>k&1]
            d=degrees(n,E)
            assert c(d)==2*n-len(E)-sum(v%2 for v in d)//2
            C['graphs']+=1
            for x,y in E:
                assert ((d[x]+1)//2+(d[y]+1)//2-d[x]//2-d[y]//2)==d[x]%2+d[y]%2
            cycles=cycle_masks(n,E)
            if any(not (w.bit_count()&(w.bit_count()-1)) for w in cycles):continue
            assert c(d)>=3
            C['avoid']+=1
            if c(d)==3:C['tight']+=1
            if n>=4:folds(n,E,C)
    print(sorted(C.items()))
    for k in range(2,7):
        patterns=[]
        for adj in [0,1]:
            for A in product(range(4),repeat=k):
                def cost(S):
                    a=sum(t&1 for t in S)
                    b=sum(t>>1 for t in S)
                    return 3*len(S)-4*(len(S)-1)+a//2+b//2
                if any(cost(L)!=3 for m in range(2,k) for L in combinations(A,m)):continue
                if adj and (k>2 or any(t!=3 for t in A)):continue
                if cost(A)-adj*((not sum(t&1 for t in A)%2)+(not sum(t>>1 for t in A)%2))!=2:continue
                patterns.append((adj,A))
                assert k<=3
                if k==3:
                    assert not adj
                    assert sorted([sum(t&1 for t in A),sum(t>>1 for t in A)]) in ([0,3],[1,3])
        print('pieces',k,'ordered patterns',len(patterns))


if __name__=='__main__':run()
