"""Exact short routing in ordered interval systems. Ordinary Python."""
import itertools as it
from collections import defaultdict
from random import Random
rng=Random(622)

def all_traces(n,p,q):
    k=len(p)
    links=[(2*n+2*i+1,2*n+2*((i+1)%k)) for i in range(k)]
    rails=[[2*n+2*i]+R+[2*n+2*i+1] for i,R in enumerate(p)]+q
    def route(mask):
        adj=defaultdict(list)
        def join(x,y):adj[x].append(y);adj[y].append(x)
        for x,y in links:join(x,y)
        for i in range(n):
            if mask>>i&1:join(i,n+i)
        cost=0
        for j,row in enumerate(rails):
            state=j<k
            for i,x in enumerate(row):
                if x<2*n and mask>>(x%n)&1:state=not state
                if state and i+1<len(row):
                    join(x,row[i+1]);cost+=1
            if state!=(j<k):return
        assert all(len(z)==2 for z in adj.values())
        prev=-1;x=2*n; seq=[]
        while not seq or x!=2*n:
            seq.append(x)
            a,b=adj[x]
            prev,x=x,(a if b==prev else b)
            assert len(seq)<=len(adj)
        if len(seq)==len(adj):
            return cost,mask,seq
    return [z for m in range(1<<n) if (z:=route(m))]

def verify(p,q,tr,r):
    global starts,pairs,batches,bins
    starts+=1
    k=len(p);n=sum(map(len,p))
    cost,mask,w=tr
    W=set(w)
    # Label contacts by passage in the circuit order, then rail segment.
    J={};seg=-1;part=-1;cr=0
    prev=-1
    for j,x in enumerate(w):
        if x>=2*n:
            if prev>=2*n or not j:part+=1
            seg+=1
        else:
            if prev>=0 and prev<2*n and prev%n==x%n:seg+=1
            J[x]=(part,j,seg,cr)
        y=w[(j+1)%len(w)]
        if not (x>=2*n and y>=2*n) and not (x<2*n and y<2*n and x%n==y%n):
            cr+=1
        prev=x
    assert cr==cost
    both=defaultdict(list)
    for i in range(n):
        if mask>>i&1 or i not in W or n+i not in W:continue
        x,y=sorted([J[i],J[n+i]])
        assert x[0]!=y[0]
        both[x[0],y[0]].append((x,y))
    keep=[]
    for a in both.values():
        a.sort()
        assert all(i[1]>j[1] for i,j in zip(a,a[1:]))
        keep+=a[1:-1]
        pairs+=len(a)
    for (a,b),(c,d) in it.combinations(keep,2):
        assert not (a<c<b<d or c<a<d<b)
    runs=defaultdict(list)
    for a,b in keep:runs[a[2],b[2]].append((a,b))
    assert sum(len(z)//2*2 for z in runs.values())<=r
    for D in (1,2,3,5):
        marked=set()
        for i,j in it.combinations(range(n),2):
            if any(i in R and j in R and abs(R.index(i)-R.index(j))<=D for R in p) and any(n+i in R and n+j in R and abs(R.index(n+i)-R.index(n+j))<=D for R in q):marked.update((i,j))
        assert len(marked)<=(8*D+2)*r
        triples=defaultdict(list)
        for row in p+q:
            for ok,T in it.groupby(row,lambda i:i not in W):
                if not ok:continue
                t=list(T)
                for l in range(0,len(t),D):
                    bins+=1
                    rows=defaultdict(list)
                    for x in t[l:l+D]:
                        u=(x+n)%(2*n)
                        if u in J:rows[J[u][0]].append(u)
                    for row2 in rows.values():
                        for a,b in it.combinations(row2,2):
                            assert abs(J[a][3]-J[b][3])<=D
                            if J[a][2]==J[b][2]:
                                assert (a%n) in marked and (b%n) in marked
                    v=[i for i in rows if len(rows[i])==1]
                    for C in it.combinations(sorted(v),3):
                        triples[C].append(tuple(J[rows[i][0]][3] for i in C))
        for T in triples.values():
            assert len(T)<=3*(4*D+1)+1
            for a,b in it.combinations(T,2):
                assert any(abs(x-y)<=2*D for x,y in zip(a,b))

def blocks(X,cuts):
    out=[]
    for i,x in enumerate(X):
        if i==0 or cuts>>(i-1)&1:out.append([])
        out[-1].append(x)
    return out

def system(n,perm,a,b):
    global systems
    p=blocks(range(n),a)
    q=blocks([n+x for x in perm],b)
    T=all_traces(n,p,q)
    r=max(m.bit_count() for c,m,w in T)
    z=min(c for c,m,w in T)
    systems+=1
    for tr in T:
        if tr[0]==z:verify(p,q,tr,r)

def switch(pairs):
    L=len(pairs)*2
    nbr=defaultdict(list)
    for a,b in pairs+[(2*i,(2*i)%L+1) for i in range(1,L//2+1)]:
        nbr[a].append(b);nbr[b].append(a)
    seen=set();stack=[1]
    while stack:
        a=stack.pop()
        if a not in seen:
            seen.add(a);stack+=nbr[a]
    assert len(seen)==L and all(len(v)==2 for v in nbr.values())

starts=pairs=batches=bins=systems=0
for n in range(1,6):
    for perm in it.permutations(range(n)):
        for a,b in it.product(range(1<<(n-1)),repeat=2):
            system(n,perm,a,b)
for n in range(6,11):
    for _ in range(90):
        perm=rng.sample(range(n),n)
        system(n,perm,rng.randrange(1<<(n-1)),rng.randrange(1<<(n-1)))
switch([(1,3),(2,4)])
switch([(1,6),(2,5),(3,8),(4,7)])
print("ordered systems, shortest traversals",systems,starts)
print("double contacts and free bins checked",pairs,bins)
print("PASS finite route and two switch checks only")
