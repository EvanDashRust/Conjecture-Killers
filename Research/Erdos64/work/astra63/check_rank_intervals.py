"""Finite checks of rate, incidence rounding and physical lifts. Python 3.10+."""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
from random import Random

R = Random(640071)
cnt = Counter()

def rank(n,edges):
    p=list(range(n))
    def root(x):
        while p[x]!=x:x=p[x]
        return x
    r=0
    for x,y in edges:
        a,b=root(x),root(y)
        if a==b:r+=1
        else:p[b]=a
    return r

def circles(n,E):
    nb=[[]for _ in range(n)]
    for i,(x,y) in enumerate(E):
        nb[x].append((y,i))
        nb[y].append((x,i))
    P=[]
    def go(s,t,v,path):
        for x,i in nb[t]:
            if x==s and len(v)>2 and v[1]<v[-1]:
                P.append((v,path+[i]))
            elif x>s and x not in v: go(s,x,v+[x],path+[i])
    for s in range(n):go(s,s,[s],[])
    return P

def power(lo,hi):
    return 1<<(lo-1).bit_length() <= hi

def order(poly):
    assert poly&1
    j=0
    while poly.bit_count()%2==0:
        q=0
        while poly:
            b=poly&-poly
            q^=b
            poly^=b*3
        poly=q
        j+=1
    return j

def trial(n,E):
    r=rank(n,E)
    if not r:return
    @lru_cache(None)
    def loss(m):
        return r-rank(n,[e for j,e in enumerate(E) if m>>j&1==0])
    C=circles(n,E)
    M=sum(sum(i in e for e in E)//2 for i in range(n))
    for special in (False,True):
        for w in product(range(1,6),repeat=len(E)) if n<=4 else [
                    [R.randrange(1,9) for _ in E],[1]*len(E)]:
            v=list(w)
            if special:v[0]=2
            if n<=4 and special and w[0]!=2:continue
            cnt['weighted assignments']+=1
            rows=[]
            for X,T in C:
                L=sum(v[i] for i in T)
                m=sum(1<<i for i in T)
                hi=sum(2*v[i]-1-int(special and not i) for i in T)
                if power(L,hi):break
                D=1<<(L.bit_length()-1)
                rows.append((m,L-D,D,2*L-hi))
            else:
                cnt['no power']+=1
                H=0
                val=B=0
                W=()
                def rec(k,F,u,s,a,b):
                    nonlocal H,W,val,B
                    val^=1<<s
                    H1=loss(u)-a
                    if H1>H or H1==H and len(F)<len(W):
                        H=H1;W=F
                    B=max(b,B)
                    for i in range(k,len(rows)):
                        m,z,h,rhs=rows[i]
                        if m&u:continue
                        rec(i+1,F+(i,),u|m,s+z,a+h,b+rhs-1)
                rec(0,(),0,0,0,0)
                assert 2*(r-H)<=B
                assert order(val)>=r-H
                if B<2*r:
                    assert H>0 and any(2*(vsum+D)-b<2*loss(m)-2 for m,vsum,D,b in rows)
                if 2*r>=M+int(special):
                    assert W
                    if not special:
                        U=sum(rows[i][0] for i in W)
                        out=sum(len(C[i][0])-1-2*sum(v[k]-1 for k in C[i][1]) for i in W)
                        assert out>=2*r-M+1+2*(U.bit_count()-loss(U))
                        assert all(rows[i][2]<loss(rows[i][0]) for i in W)
                cnt['families with rank loss']+=int(H>0)

def labels():
    for n in (3,4):
        allE=list(combinations(range(n),2))
        for m in range(1<<len(allE)):
            trial(n,[e for i,e in enumerate(allE) if m>>i&1])
    for _ in range(360):
        n=R.randint(5,9)
        E=R.sample(list(combinations(range(n),2)),R.randint(n,min(12,n*(n-1)//2)))
        trial(n,E)
    for n,m in ((7,380208),(7,439472),(8,48641120),(8,91311172)):
        E=[e for i,e in enumerate(combinations(range(n),2)) if m>>i&1]
        trial(n,E)
        for t in range(3):
            R.shuffle(E)
            trial(2*n,E+[(u+n,v+n) for u,v in E]+[(0,n)])
    for n in (5,7,11,13):
        E=[(j,(j+1)%n) for j in range(n)]
        trial(n,E)

def poles():
    ans=[]
    for n,m in ((3,7),(7,380208),(7,439472),(8,48641120),(8,91311172)):
        E=[e for i,e in enumerate(combinations(range(n),2)) if m>>i&1]
        M=[[v for v in range(n) if (min(i,v),max(i,v)) in E] for i in range(n)]
        ports=[i for i,N in enumerate(M) if len(N)==2]
        assert len(ports)==3
        data=[]
        for s,t in combinations(ports,2):
            prices={}
            def dfs(x,P):
                if x==t:prices[len(P)-1]=P;return
                for u in M[x]:
                    if u not in P:dfs(u,P+[u])
            dfs(s,[s])
            a=min(prices)
            assert sorted(prices)==list(range(a,max(prices)+1))
            assert max(prices)>=2*a
            data.append((a,prices))
        E0=sum(max(p)-2*a for a,p in data)
        assert E0>=4 or n==3
        a=[b for b,p in data]
        if sum(a)%2==0:a[next(i for i,(b,p) in enumerate(data) if max(p)>=2*b+2)]+=1
        assert sum(a)%2==1
        for i,b in enumerate(a):assert all(x in data[i][1] for x in range(b,2*b+1))
        print('pole',n,m,'gain',E0,'starts',a)
        ans.append((a,data,ports))
    return ans

def lifts():
    G=poles()
    for n,E in [(4,list(combinations(range(4),2))),
            (6,list(product(range(3),range(3,6)))),
            (8,[(i,i^(1<<j)) for i in range(8) for j in range(3) if not i>>j&1])]:
        C=circles(n,E)
        for _ in range(250):
            sel=R.choices(G,k=n)
            inc=[R.sample([k for k,e in enumerate(E) if i in e],3) for i in range(n)]
            Q={}
            def num(u,i,j):return 3-inc[u].index(i)-inc[u].index(j)
            for u,(a,data,P) in enumerate(sel):
                for idx,i in enumerate(inc[u]):
                    # Entry pair for ports omitting local index idx has index 2-idx.
                    Q[u,i]=(sum(a)+1)//2-a[2-idx]
            ok=False
            for X,T in C:
                A=sum(Q[u,i]+Q[v,i] for i in T for u,v in [E[i]])
                turns=[(u,2-num(u,T[j-1],T[j])) for j,u in enumerate(X)]
                assert A==sum(sel[u][0][t]+1 for u,t in turns)
                if not power(A,2*A-len(X)):continue
                want=1<<(A-1).bit_length()
                diff=want-A
                route=[]
                for j,(u,t) in enumerate(turns):
                    a,data,P=sel[u]
                    extra=min(a[t],diff);diff-=extra
                    h=data[t][1][a[t]+extra]
                    enter=P[inc[u].index(T[j-1])]
                    leave=P[inc[u].index(T[j])]
                    if h[0]!=enter:h=list(reversed(h))
                    assert h[0]==enter and h[-1]==leave
                    route.extend((u,z) for z in h)
                assert not diff and len(set(route))==len(route)==want
                cnt['literal powered lifts']+=1
                ok=True
            assert ok
            cnt['assemblies']+=1

if __name__=='__main__':
    labels()
    lifts()
    for k,v in sorted(cnt.items()):print(k,v)
