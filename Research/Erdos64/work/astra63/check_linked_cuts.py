"""Small controls of the simultaneous four-contact choices and wire lifts."""

from itertools import combinations,product
from check_cut_compensation import graph, paths, prices, cycles

def edge_sets(n):
    pairs=list(combinations(range(n),2))
    for mask in range(2**len(pairs)):
        E=[e for i,e in enumerate(pairs) if mask>>i&1]
        V=graph(E)
        if len(V)<n or min(map(len,V.values()))<2:continue
        todo=[0]
        seen={0}
        for x in todo:
            for v in V[x]-seen:
                seen.add(v)
                todo.append(v)
        if len(seen)==n:
            yield E,V

def four():
    rows=badrows=0
    for n in range(4,7):
        for E,V in edge_sets(n):
            if any(len(V[x])!=2 for x in range(4)):continue
            if any(len(V[x])<3 for x in range(4,n)):continue
            if any(len(V[x]&V[y])>=2 for x,y in combinations(range(n),2)):continue
            bad=set()
            for a,b in combinations(range(4),2):
                P=prices(V,a,b)
                assert max(P)>=2*min(P)-2
                if max(P)<2*min(P)-1:
                    assert not bad.intersection([a,b])
                    bad.update([a,b])
            badrows+=bool(bad)
            rows+=1
    assert badrows>0
    print(rows,'four-contact rows,',badrows,'with a bad pair')

def directed():
    rows=0
    for n in range(3,6):
        for E,V in edge_sets(n):
            p,r=0,1
            if len(V[p])!=2:continue
            for x in V[p]-{r}:
                q=n
                W=graph(E+[(p,q),(x,q)])
                assert prices(W,q,r)=={1+l for l in prices(V,p,r)|prices(V,x,r)}
                for path in paths(W,q,r):
                    if path[1]==p:
                        old=path[1:]
                        d=1
                    elif p not in path:
                        old=(p,)+path[1:]
                        d=0
                    else:
                        assert path[2]==p
                        old=path[2:]
                        d=2
                    assert len(path)-len(old)==d
                    assert old in paths(V,p,r)
                    rows+=1
    print(rows,'directional passage lifts')

def matrices():
    # Each row is a physical turn menu bound at one of two adjacent cuts.
    count=0
    for left in product([0,1],repeat=2):
        for right in product([0,1],repeat=2):
            indices=list(product(range(2),repeat=2))
            for mask in range(16):
                bad={pair for i,pair in enumerate(indices) if mask>>i&1}
                if any(left[1-i] or right[1-j] for i,j in bad):continue
                if not any(left+right) and len(set(i for i,j in bad))<len(bad):continue
                if not any(left+right) and len(set(j for i,j in bad))<len(bad):continue
                if any(right):
                    assert all(any((i,j) not in bad for j in range(2)) for i in range(2))
                else:
                    assert all(any((i,j) not in bad for i in range(2)) for j in range(2))
                count+=1
    print(count,'admissible turn matrices')

def simultaneous():
    count=0
    for k in range(1,12):
        for signs in product([-1,1],repeat=k):
            r=signs.count(1)
            increment=-1+sum(signs)
            assert increment==2*r-1-k
            if increment==0:
                assert 2*r==k+1
            for c in range(max(1,3*k-4),3*k+4):
                a=max(2,2*k-c)
                l,h=a+k+1,2*a+c-k+1
                assert h>=l and h-2*l>=-5
                for d in [0,increment]:
                    assert a<=l+d<=h+d<=2*a+c
                count+=1
    print(count,'simultaneous shift rows')

if __name__=='__main__':
    four()
    directed()
    matrices()
    simultaneous()
