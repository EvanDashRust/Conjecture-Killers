"""Signed prices from accessible off-rail hubs. Python 3.10+, no extras."""
from collections import defaultdict,Counter
from itertools import combinations
assert __debug__

def words(n):
    def visit(w,nextlabel):
        if len(w)==n:
            yield tuple(w)
        else:
            for z in range(nextlabel+1):
                w.append(z)
                yield from visit(w,max(nextlabel,z+1))
                w.pop()
    yield from visit([],0)

def delta(w,a,x,ids,left,right):
    """Every simple route from left to right in this interval's support."""
    G=defaultdict(list)
    def edge(i,j,k):
        G[i].append((j,k))
        G[j].append((i,k))
    for i in range(left,right):edge(i,i+1,x[i+1]-x[i])
    for i in range(left,right+1):
        if w[i] in ids:edge(i,-1-w[i],a[i])
    S=set()
    def dfs(i,used,p):
        if i==right:
            S.add(p-x[right]+x[left])
        else:
            for j,k in G[i]:
                if j not in used:dfs(j,used|{j},p+k)
    dfs(left,{left},0)
    assert 0 in S
    return S

def add(A,B):return {a+b for a in A for b in B}
def signed(A):return add(add(A,A),add(A,{-a for a in A}))

def scan(I,x,a,w,S,L,R):
    q=len(signed(S))-1
    A=sorted((i,min(R[w[i]])) for z in L for i in L[z])
    choices=defaultdict(list)
    first=None
    cross=[]
    for j,y in A:
        if first is not None and first[1]<y:
            i,b=first
            assert i<j<b<y and w[i]!=w[j]
            P=a[i]+a[b];Q=a[j]+a[y]
            p=P-x[b]+x[i]
            r=Q-x[y]+x[j]
            z=P+Q-x[j]+x[i]-x[y]+x[b]
            assert {p,r,z}<=S and p+r-z==2*(x[j]-x[b])
            cross.append(p+r-z)
        else:
            choices[y].append(j)
            first=(j,y)
    assert len(set(cross))==len(cross)<=q
    total=0;last=-1
    for j,V in choices.items():
        assert min(V)>last
        last=max(V)
        W=delta(w,a,x,{w[j]},V[0],V[-1])
        t=len(signed(W))-1
        if len(V)>=3:
            left,right=V[0],V[-1]
            tags=set()
            for i in V[1:-1]:
                v=a[i]+a[right]-x[right]+x[i]
                z=a[left]+a[i]-x[i]+x[left]
                assert {v,z}<=W
                assert v-z==a[right]-a[left]+2*x[i]-x[right]-x[left]
                tags.add(v-z)
            assert len(tags)==len(V)-2<=t+1
        total+=t
    assert total<=q and len(A)<=2*q+3*len(L)

def verify(w,mode):
    n=len(w)
    x=[0]
    for i in range(n-1):x.append(x[-1]+(1 if not mode else 1+(3*i+w[i])%5))
    a=[x[i]+1+z if not mode else 1+(i*i+3*z)%9 for i,z in enumerate(w)]
    pos=defaultdict(list)
    for i,z in enumerate(w):pos[z].append(i)
    indexes=defaultdict(set)
    for z,V in pos.items():
        if len(V)==1:continue
        l=0;r=n-1;d=0
        while True:
            m=(l+r)//2
            if V[-1]<=m:r=m
            elif V[0]>m:l=m+1
            else:break
            d+=1
        indexes[d,l,r,m].add(z)
    Q=delta(w,a,x,set(pos),0,n-1)
    q=len(signed(Q))-1
    sums=defaultdict(int)
    events=0
    for (d,l,r,m),ids in indexes.items():
        X=delta(w,a,x,ids,l,r)
        L={z:[j for j in pos[z] if j<=m] for z in ids}
        R={z:[j for j in pos[z] if j>m] for z in ids}
        scan((l,r),x,a,w,X,L,R)
        xf=[x[-1]-t for t in reversed(x)]
        scan((n-1-r,n-1-l),xf,a[::-1],w[::-1],X,
             {z:[n-1-j for j in V] for z,V in R.items()},
             {z:[n-1-j for j in V] for z,V in L.items()})
        sums[d]+=len(signed(X))-1
        events+=1
    assert all(v<=q for v in sums.values())
    assert n<=4*q*(n-1).bit_length()+6*len(pos)
    return events

def intervals():
    families=tests=0
    for n in range(3,8):
        pairs=[(i,j) for i,j in combinations(range(n),2) if i+1<j]
        def visit(k,F):
            if k==len(pairs):
                yield F;return
            yield from visit(k+1,F)
            i,j=pairs[k]
            if not any(a<i<b<j or i<a<j<b for a,b in F):
                yield from visit(k+1,F+[(i,j)])
        for family in visit(0,[]):
            families+=1
            # Directly enumerate all s,t paths in the skeleton in which a
            # private parallel passage of cost j-i stands for each component.
            graph=defaultdict(set)
            for i,j in family+[(j,j+1) for j in range(n-1)]:
                graph[i].add(j);graph[j].add(i)
            def walk(i,U,k):
                if i==n-1:assert k==n-1
                else:
                    for j in graph[i]-U:
                        walk(j,U|{j},k+abs(i-j))
            walk(0,{0},0)
            for m in range(1<<(n-2)):
                marked=[0]+[i+1 for i in range(n-2) if m>>i&1]+[n-1]
                c=max([1]+[b-a for a,b in family if a not in marked or b not in marked])
                for a,b in zip(marked,marked[1:]):
                    u=max([a]+[y for x,y in family if x<a<y<b])
                    v=min([b]+[x for x,y in family if a<x<b<y])
                    assert u-a<=c and b-v<=c
                    if u<v:
                        assert all(not (x<u<y<v or u<x<v<y) for x,y in family)
                    tests+=1
    print("laminar families",families,"charged gaps",tests)

if __name__=='__main__':
    intervals()
    for n in range(1,9):
        count=total=0
        for w in words(n):
            for m in range(2):
                total+=verify(w,m);count+=1
        print("tips",n,"systems",count,"two-sided cuts",total)
    print("OK")
