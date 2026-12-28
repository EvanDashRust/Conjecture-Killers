"""Independent replay of the path projection.  No import of the first checker.

The route interactions use symbolic path/cycle edge selections on the ordered
set of at most four endpoints, checked by vertex degrees after compression.
"""
from collections import defaultdict
from itertools import combinations
from functools import lru_cache


def bits(A):
    while A:
        i=A.bit_length()-1
        A^=1<<i
        yield i


@lru_cache(None)
def outside(a,b,c,d):
    # Use both named edges. Try each subcollection of spine turns once.
    n=max(b,d)+1
    walks=[]
    for s in range(1<<(n-1)):
        W=[(a,b),(c,d)]+[(i,i+1) for i in bits(s)]
        deg=[0]*n
        for x,y in W:
            deg[x]+=1;deg[y]+=1
        reached={a}
        for _ in range(n):
            for x,y in W:
                if x in reached or y in reached:reached.update((x,y))
        if any(i not in reached for i,j in enumerate(deg) if j):continue
        if all(h in (0,2) for h in deg):
            walks.append((True,tuple(bits(s))))
        elif deg[0]==deg[-1]==1 and all(h in (0,2) for h in deg[1:-1]):
            walks.append((False,tuple(bits(s))))
    return walks


@lru_cache(None)
def mixed(a,b,c,d):
    xs=sorted({a,b,c,d})
    terms=outside(*map(xs.index,[a,b,c,d]))
    return [(cycle,sum(xs[j+1]-xs[j] for j in indices)) for cycle,indices in terms]


def replay(MENU):
    n=max(MENU)
    distances={}
    for l in range(n):
        # Generate the cost list by putting the complete return on the path.
        for r in range(l+1,n+1):
            distances[l,r]=[q for q in range(2,r-l+1) if l+q+n-r in MENU]
    vertices=list(range(n+1))
    W=[]
    for (l,r),costs in distances.items():
        if r-l>=2 and n-r+l+1 in MENU:W.append(((l,r,1),))
        for i,p in enumerate(costs):
            for q in costs[i+1:]:
                if q-p>=2:W.append(((l,r,p),(l,r,q)))
        if r-l<3:continue
        for t in range(r+3,n+1):
            for p in costs:
                for center in range(1,p):
                    # First and second legs have lengths p-center and center.
                    for q in distances[r,t]:
                        if q<=center:continue
                        h=p-center+q-center
                        if h in distances[l,t]:
                            W.append(((l,r,p),(l,t,h),(r,t,q)))
    assert len(set(W))==len(W)

    named=[0]*(n+1)
    triples=defaultdict(int)
    owners=defaultdict(int)
    feet=[]
    for j,H in enumerate(W):
        L=frozenset(v for e in H for v in e[:2])
        feet.append(L)
        for v in L:named[v]|=1<<j
        for e in H:
            owners[e]|=1<<j
            if len(H)==3:triples[e]|=1<<j

    # All edges in a chosen record are options at that owner.
    conflict=defaultdict(int)
    for u,T in owners.items():
        if u[2]==2:conflict[u]|=T
    for (u,I),(v,J) in combinations(owners.items(),2):
        a,b,p=u; c,d,q=v
        for cyc,S in mixed(a,b,c,d):
            w=p+q+S
            if (cyc and w==4) or (not cyc and min(a,c)+w+n-max(b,d) not in MENU):
                conflict[u]|=J
                conflict[v]|=I
                break
    impossible=[]
    for j,H in enumerate(W):
        mask=1<<j
        for u in H:mask|=conflict[u]
        impossible.append(mask)

    # Asynchronous deletions, scanning in reverse enumeration order.
    P=(1<<len(W))-1
    internal=set(range(1,n))
    unseen=[set() for _ in W]
    while True:
        before=P
        for j in bits(P):
            for z in internal-feet[j]:
                if len(W[j])==3 and all(P&triples[e]&named[z] for e in W[j]):continue
                unseen[j].add(z)
                if not (P&named[z]&~impossible[j]):
                    P^=1<<j;break
        if before==P:break
    visits=0
    def dfs(s,V):
        nonlocal visits
        visits+=1
        if not s:return True
        # Prefer high coordinates on ties, process candidates in reverse.
        x=min(s,key=lambda z:((named[z]&V).bit_count(),-z))
        return any(dfs(s&unseen[i], V&~impossible[i]) for i in bits(named[x]&V))
    assert not dfs(internal,P)
    print("m",n,"list",len(W),"stable",P.bit_count(),"cover calls",visits,flush=True)


if __name__=="__main__":
    assert __debug__
    U=(8,9,12,13,18,19,22,30,31)
    for i in range(1,len(U)+1):
        replay(set(U[:i]))
