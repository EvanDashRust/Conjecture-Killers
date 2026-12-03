"""Local block profiles in two matched geodesic rails."""
from itertools import permutations, product
from itertools import combinations
from functools import lru_cache
import sys


def rail_block(perm, weights):
    k = len(perm)
    adj = [[] for _ in range(2*k)]
    def link(a,b,d):
        adj[a].append((b,d)); adj[b].append((a,d))
    for x in range(k-1):
        link(x,x+1,1); link(k+x,k+x+1,1)
    for x,y in enumerate(perm):
        link(x,k+y,weights[x])
    return adj


def witnesses(adj):
    n=len(adj)
    @lru_cache(None)
    def far(v,t,mask):
        if v == t: return 0
        return max((w+far(u,t,mask|(1<<u)) for u,w in adj[v] if not mask>>u&1),default=-10**6)
    k=n//2
    out=[far(s,t,1<<s) for s in (0,k) for t in (k-1,2*k-1)]
    return out


def bad(adj):
    for a in range(len(adj)):
        def dfs(v,prev,mask,d):
            for u,w in adj[v]:
                if u==prev or d+w>8:continue
                if u==a and d+w in (4,8):return True
                if u>a and not(mask>>u&1) and dfs(u,v,mask|1<<u,d+w):return True
            return False
        if dfs(a,-1,1<<a,0):return True
    return False


def sweep(perm, weights, incoming):
    """Bonus over a straight rail, using windows with one or two rungs."""
    k=len(perm)
    best=[[-10**6,-10**6] for _ in range(k+1)]
    best[0][incoming]=0
    inv=tuple(perm.index(j) for j in range(k))
    emit=[[] for _ in range(k)]
    for side, targets in enumerate((perm,inv)):
        costs=weights if side==0 else tuple(weights[i] for i in inv)
        for i,j in enumerate(targets):
            emit[min(i,j)].append((max(i,j)+1,side,1-side,costs[i]+i-j))
            for h in range(i+1,k):
                t=targets[h]
                bonus=costs[i]+costs[h]+abs(t-j)-(h-i)
                emit[min(i,j,h,t)].append((max(i,j,h,t)+1,side,side,bonus))
    for p in range(k):
        for s in range(2):best[p+1][s]=max(best[p+1][s],best[p][s])
        for q,s,t,delta in emit[p]:best[q][t]=max(best[q][t],best[p][s]+delta)
    return max(best[-1])


def indecomp_band(n,band):
    def gen(seq,used):
        i=len(seq)
        if i==n:
            yield seq
            return
        if i>band and not used&(1<<(i-band-1)):
            return
        for j in range(max(0,i-band),min(n,i+band+1)):
            updated=used|(1<<j)
            if updated!=used and (i==n-1 or updated!=(1<<(i+1))-1):
                yield from gen(seq+(j,),updated)
    return gen((),0)


if __name__ == '__main__':
    if sys.argv[1:] == ['--band-two']:
        for k in range(3,24):
            cases=list(indecomp_band(k,2)); lower=[]
            for p in cases:
                w=tuple(max(1,abs(i-j)) for i,j in enumerate(p))
                if k<=5:
                    P=witnesses(rail_block(p,w))
                    lower.append(min(max(P[:2]),max(P[2:]))-(k-1))
                else:
                    lower.append(min(sweep(p,w,s) for s in (0,1)))
            assert min(lower)>=k+1+(k>=4)
            print(k,len(cases),min(lower))
        raise SystemExit
    for k in map(int,sys.argv[1:]):
        viable=[]
        for p in permutations(range(k)):
            w=tuple(max(1,abs(x-y)) for x,y in enumerate(p))
            a=rail_block(p,w)
            if bad(a): continue
            prof=witnesses(a)
            doubled=max(2*prof[0],2*prof[3],prof[1]+prof[2])+2
            if doubled<=4*k:viable.append((p,w,prof,doubled))
        print(k,len(viable),viable[:4],flush=True)
