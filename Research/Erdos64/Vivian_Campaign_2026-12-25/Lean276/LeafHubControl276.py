"""Independent finite checks of the block-leaf marking and folding interfaces.
No test claims that a synthetic graph is a counterexample to Erdos #64.
"""
from itertools import combinations
from collections import Counter
from random import Random

def components(adj, mask):
    while mask:
        x=mask&-mask; seen=0
        while x:
            seen|=x; mask&=~x
            y=0
            while x:
                b=x&-x; x-=b; y|=adj[b.bit_length()-1]
            x=y&mask
        yield seen

def ver_marks(adj):
    n=len(adj); full=(1<<n)-1
    Z=0; leaves=[]; cuts=0
    for cc in components(adj,full):
        sides=[]
        for a in range(n):
            if not (cc>>a&1):continue
            cs=list(components(adj,cc^(1<<a)))
            if len(cs)>1:
                cuts+=1
                sides.extend((u,a) for u in cs)
        if not sides:
            b=cc&-cc; Z|=b
            if cc^b:Z|=(cc^b)&-(cc^b)
            leaves.append((cc,None));continue
        minimal=[(u,a) for u,a in sides if not any(v!=u and v&u==v for v,b in sides)]
        for u,a in minimal:
            assert (u>>a&1)==0
            nb=0
            for i in range(n):
                if u>>i&1:nb|=adj[i]
            assert nb&~u==1<<a
            Z|=u&-u;leaves.append((u,a))
    got=0; gates=Counter()
    for u,a in leaves:
        assert not got&u
        got|=u
        if a is not None:gates[a]+=1
    for a,k in gates.items():
        assert not got>>a&1
        assert k<=adj[a].bit_count()
    # Check all masks for small graphs; use all one-vertex deletion
    # components for larger controls (equivalent to boundary <=1 test).
    tested=0
    if n<=7:
        U=full^Z
        x=U
        while x:
            b=0
            for i in range(n):
                if x>>i&1:b|=adj[i]
            assert (b&~x).bit_count()>=2
            tested+=1;x=(x-1)&U
    else:
        for a in [None,*range(n)]:
            F=full if a is None else full^(1<<a)
            for u in components(adj,F):
                assert u&Z
                tested+=1
    return len(leaves),cuts,tested

def make(n,edges):
    adj=[0]*n
    for a,b in edges:adj[a]|=1<<b;adj[b]|=1<<a
    return adj

def all_small():
    totals=[0]*4
    for n in range(1,7):
        es=list(combinations(range(n),2))
        sub=[0]*3
        for m in range(1<<len(es)):
            adj=make(n,[e for i,e in enumerate(es) if m>>i&1])
            for i,x in enumerate(ver_marks(adj)):sub[i]+=x
        print('n graphs leaf_pieces cut_sites tested_masks',n,1<<len(es),*sub[:3])
        totals[0]+=1<<len(es)
        for i in range(3):totals[i+1]+=sub[i]
    return totals

def sample_large():
    rng=Random(27664);totals=[0]*4
    for n in range(7,22):
        for _ in range(150):
            p=rng.uniform(.06,.55)
            adj=make(n,[e for e in combinations(range(n),2) if rng.random()<p])
            totals[0]+=1
            for i,x in enumerate(ver_marks(adj)):totals[i+1]+=x
    return totals

def has_edge(adj,a,b):return bool(adj[a]>>b&1)

def path_prices(adj,z):
    # Every simple cycle through z, with no length-two backtracks.
    prices=[]
    def walk(path,used):
        if len(path)>=3 and has_edge(adj,path[-1],z):prices.append(tuple(path))
        for j in range(len(adj)):
            if not used>>j&1 and has_edge(adj,path[-1],j):
                walk(path+[j],used|1<<j)
    walk([z],1<<z)
    return prices

def folds():
    rng=Random(276);attempts=good=opened=closed=paths=0
    for n in range(2,9):
        for _ in range(1000):
            # Original U = 0..n-1, gate a=n, 3 distinct hubs n+1..n+3.
            a=n;Y=list(range(n+1,n+4)); z=n+1
            E=[e for e in combinations(range(n),2) if rng.random()<.35]
            E += [(v,a) for v in range(n) if rng.random()<.4]
            lab={}
            for v in range(n):
                if rng.random()<.7:lab[v]=rng.choice(Y); E.append((v,lab[v]))
            W=make(n+4,E)
            attempts+=1
            if len(set(lab.values()))<2 or W[a].bit_count()<1 or min(W[v].bit_count() for v in range(n))<3:continue
            good+=1
            # Fold with no gate-hub edges; prune exactly one leaf gate if needed.
            E2=[(v,w) for v,w in E if w not in Y]+[(v,z) for v in lab]
            if W[a].bit_count()==1:E2=[e for e in E2 if a not in e]
            adj=make(n+2,E2)
            used=[*range(n),z]+([a] if W[a].bit_count()!=1 else [])
            assert min(adj[v].bit_count() for v in used)>=2
            assert sum(adj[v].bit_count()==2 for v in used)<=2
            for C in path_prices(adj,z):
                L=len(C)
                if L<4 or L&(L-1):continue
                u,v=C[1],C[-1];x,y=lab[u],lab[v]
                interior=list(C[1:]);assert len(set(interior))==len(interior)
                P=[x,*interior,y]
                assert all(has_edge(W,s,t) for s,t in zip(P,P[1:]))
                assert len(P)-1==L
                if x==y:closed+=1;assert len(set(P[:-1]))==L
                else:opened+=1;assert len(set(P))==L+1
                paths+=1
    return attempts,good,paths,opened,closed

if __name__=='__main__':
    print('Totals exhaustive graphs, leaf pieces, cut sites, masks',all_small())
    print('Totals sample graphs, leaf pieces, cut sites, deletion components',sample_large())
    print('Fold trials, eligible, dyadic cycle traversals, distinct-label lifts, same-label lifts',folds())
