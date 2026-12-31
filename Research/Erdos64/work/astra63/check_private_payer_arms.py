"""Private payer controls. Python standard library, assertions enabled."""
from collections import Counter
from random import Random
from itertools import combinations
from pathlib import Path
R=Random(663064)
C=Counter()

class Graph:
    def __init__(self,n=0):self.a=[set()for _ in range(n)]
    def v(self):self.a.append(set());return len(self.a)-1
    def edge(self,x,y):
        assert x!=y and x not in self.a[y]
        self.a[x].add(y);self.a[y].add(x)
    def attach(self,x):
        y=self.v();self.edge(x,y);return y
    def tri(self,x):
        self.edge(self.attach(x),self.attach(x))
    def view(self,x):
        return sorted(self.a[x])
    def check(self,X):
        # Enumerate actual cycles up to repetition by start and direction.
        def path(x,used):
            for v in self.a[x]:
                if v==s and len(used)>2:
                    assert len(used)&(len(used)-1)
                elif v>s and v not in used:
                    path(v,used|{v})
        for s in reversed(range(len(self.a))):path(s,{s})
        adj=self.a
        assert all(len(t)>=2 for t in adj)
        assert all(not adj[x]&X for x in X)
        h=len(X); b=sum(len(t)==2 for t in adj)
        T=set().union(*(adj[x] for x in X))
        assert all(len(adj[u])<=3 for u in T)
        t=sum(len(adj[x]) for x in X)
        ex={u for u in T if len(adj[u]&X)==1}
        assert len(ex)>=t-4*h
        # Greedy four-step cut. Relative order chosen independently.
        Z=set()
        A=sorted(X);R.shuffle(A)
        def add(p):
            if len(p)==4:
                for u in self.view(p[-1]):
                    if u in X:
                        assert u!=p[0]
                        Z.update(p[1:])
                        return True
            else:
                for u in self.view(p[-1]):
                    if u not in X|Z and u not in p and add(p+[u]):return True
            return False
        for x in A:
            while add([x]):pass
        assert len(Z)<=6*h
        C['four-step erasures']+=len(Z)//3
        for y in set(range(len(adj)))-Z-X:
            assert len((T-Z)&adj[y])<=1
        triples=[]
        for u in sorted(ex-Z):
            if adj[u]&Z or len(adj[u])!=3:continue
            x,=adj[u]&X
            if any(len(adj[q])==2 for q in adj[u]-X):continue
            w=R.choice(sorted(adj[u]-T-X))
            a,=adj[u]-{x,w}
            triples.append((x,u,w,a))
        assert len(triples)>=t-24*h-2*b
        C['centers']+=len(triples)
        R.shuffle(triples)
        W=set()
        m=0
        for x,u,w,a in triples:
            if W&{u,w,a}:continue
            options=[(y,z) for y in self.view(w) if y not in W|X|{u}
                       for z in self.view(y) if z not in W|X|{u,w}]
            if options:
                y,z=R.choice(options)
                assert len({x,u,w,y,z})==5
                assert {x,a,w}==adj[u] and min(len(adj[v]) for v in (u,a,w))>=3
                assert not adj[w]&X
                W.update([u,w,a,y,z]);m+=1
        C['chosen paths']+=m
        touched=stuck=0;failed=[];pairs=set()
        for x,u,w,a in triples:
            if W&{u,w,a}:touched+=1;continue
            avail=adj[w]-W-{u}
            if not avail:stuck+=1;continue
            y=R.choice(sorted(avail))
            assert not adj[y]-X-W-{u,w}
            z=R.choice(sorted(adj[y]-{u,w}))
            assert x!=z and {x,z}<=W|X
            assert not {u,w,y}&pairs
            pairs.update([u,w,y])
            failed.append(tuple(sorted([x,z])))
        assert touched<=2*len(W) and stuck<=2*len(W)
        assert len(failed)==len(set(failed))<=2*len(W|X)
        C['two-step failures']+=stuck
        C['four-step failures']+=len(failed)
        assert 30*m>=t-26*h-2*b
        C['inputs']+=1

for line in (Path(__file__).parent/'demand_tests'/'profiles.txt').read_text().splitlines():
    f=line.split()
    if f[0]=='done':continue
    g=Graph(int(f[4][2:]))
    for e in f[6:]:g.edge(*map(int,e.split('-')))
    if any(len(n)<2 for n in g.a):continue
    high=[x for x,n in enumerate(g.a) if all(len(g.a[y])<=3 for y in n) and len(n)>=4]
    X=set(high)
    if X:g.check(X)

for _ in range(80):
    h=R.randint(2,6)
    g=Graph(h)
    for i in range(1,h):
        v=i-1
        for j in range(R.choice([1,2,3])):
            v=g.attach(v)
        g.edge(v,i)
    for i in range(h):
        for j in range(3):
            u,v=g.attach(i),g.attach(i)
            a,b=g.attach(u),g.attach(v)
            g.tri(a);g.tri(b)
            w,z=g.attach(u),g.attach(v)
            if R.randrange(2):
                g.edge(w,z);g.edge(g.attach(w),z)
            else:
                y=g.attach(w);g.edge(y,z)
                g.edge(g.attach(y),z)
                g.tri(g.attach(w))
    g.check(set(range(h)))
for k,v in sorted(C.items()):print(k,v)
