"""Odd response algebra and literal low-order identification tests."""
from itertools import combinations,product,permutations
from collections import Counter
C=Counter()
W=[tuple(j for j in range(8) if (1<<j)&s)
   for s in (40,144,240,81,44,14,134,69)]

def trans(W):return [tuple(i for i,r in enumerate(W) if x in r) for x in range(8)]

def shifts(W):
    m,=[i for i,r in enumerate(W)if len(r)==4]
    for off in W[m]:
        G=W[:m]+[tuple(x for x in W[m] if x!=off)]+W[m+1:]
        even=[[()]+list(combinations(g,2))for g in G]
        for t in range(8):
            choices=even[:]
            choices[t]=[(x,)for x in G[t]]+list(combinations(G[t],3))
            ct=Counter()
            for row in product(*choices):
                degree=[0]*8
                for p in row:
                    for i in p:degree[i]+=1
                low=[j for j,n in enumerate(degree)if n%4 in(1,2)]
                if len(low)>1:continue
                # These controls have the one-free test but contain squares.
                assert len(low)==1
                f,=low
                if f not in G[t]:
                    assert all(degree[x]==3 for x in row[t])
                    ct[f]+=1
                    C['middle occupancy '+str(len(row[t]))]+=1
            for f in set(range(8))-set(G[t]):
                assert ct[f]%2==1
                C['odd moments']+=1

def lengths(E,s,t):
    a=[[] for _ in range(8)]
    for x,y in E:a[x].append(y);a[y].append(x)
    L=set()
    def walk(u,v):
        if u==t:L.add(v.bit_count()-1);return
        for w in a[u]:
            if not (v>>w)&1:walk(w,v|(1<<w))
    walk(s,1<<s)
    return L

def square(E):
    adj=[set()for _ in range(8)]
    for i,j in E:adj[i].add(j);adj[j].add(i)
    return any(len(a&b)>1 for a,b in combinations(adj,2))

def local():
    # Allow further low vertices to test the implications when a dyadic
    # really occurs after the operation. On <=7 sites only four matters.
    f,a,b,c=0,1,2,3
    E=[(x,y)for x,y in combinations(range(1,7),2)if y>=4]
    for k in [1,2]:
        for N in combinations(range(1,7),k):
            for bits in range(1<<len(E)):
                G={(x,y)for j,(x,y) in enumerate(E)if bits>>j&1}
                G.update((0,y)for y in N)
                if square(G) or any(3 in lengths(G,i,j)for i,j in combinations((1,2,3),2)):continue
                C['old layouts']+=1
                if a not in N and not {2,4}&lengths(G,f,a) and b not in N:
                    H={tuple(sorted((a if x==f else x,y)))for x,y in G}
                    assert len(H)==len(G) and not square(H)
                    if square(H|{(a,b)}):
                        assert 3 in lengths(G,f,b)
                        C['merge and join hits']+=1
                if N==(a,c):
                    H={e for e in G if f not in e}
                    if square(H|{(a,c),(a,b)}):
                        assert 2 in lengths(H,b,c)
                        assert 3 in lengths(G,f,b)
                        C['deletion and two-edge hits']+=1

shifts(W);shifts(trans(W))
local()
assert {2**i*2-2 for i in range(2,51)}&{2**i*2+2 for i in range(1,51)}=={6}
for k,v in sorted(C.items()):print(k,v)
