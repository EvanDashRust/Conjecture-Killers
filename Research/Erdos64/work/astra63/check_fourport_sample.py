"""Bounded direct cross-check for four-port pairing claims. No comparison oracle.
Does not assert that a finite failure to find a witness proves a theorem.
"""
from collections import Counter
import sys

def candidates(n,tight=True):
    """Cover labelled 4-poles modulo reorderings within equal degrees and prefix-neighborhood classes. Duplicates may remain."""
    target=[2]*4+[3]*(n-4)
    adj=[set() for _ in range(n)]
    def bad(i,j):
        mark=1<<i
        def visit(u,m,d):
            if u==j:
                return d in (3,7)
            if d==7:
                return False
            return any(visit(v,m|1<<v,d+1) for v in adj[u] if not m>>v&1)
        return visit(i,mark,0)
    def build(i):
        if i==n:
            yield tuple(tuple(sorted(r)) for r in adj)
            return
        rem=target[i]-len(adj[i])
        pool={}
        for j in range(i+1,n):
            if len(adj[j])<target[j]:
                pool.setdefault((target[j],tuple(sorted(adj[j]))),[]).append(j)
        def picks(R,r):
            if not r:
                yield ()
                return
            if not R: return
            first=R[0]
            for k in range(min(r,len(first))+1):
                for later in picks(R[1:],r-k): yield tuple(first[:k])+later
        for w in picks(list(pool.values()),rem):
            for j in w:
                adj[i].add(j)
                adj[j].add(i)
            valid=True
            if tight:
                for j in w:
                    adj[i].remove(j)
                    adj[j].remove(i)
                    if bad(i,j): valid=False
                    adj[i].add(j)
                    adj[j].add(i)
                    if not valid: break
            if valid:
                yield from build(i+1)
            for j in w:
                adj[i].remove(j)
                adj[j].remove(i)
    yield from build(0)

def allowed(g):
    n=len(g)
    def reach(a,missing):
        seen,stack={a},[a]
        while stack:
            for u in g[stack.pop()]:
                if u!=missing and u not in seen:
                    stack.append(u)
                    seen.add(u)
        return len(seen)==n-1
    if not all(reach(int(i==0),i) for i in range(n)):return False
    return all(sum(not(S>>v&1) for u in range(4,n) if S>>u&1 for v in g[u])>=3 for S in range(16,1<<n,16))

def links(g):
    n=len(g)
    def visit(u,v,blocked):
        if u==v:
            yield blocked|1<<u
            return
        blocked |= 1<<u
        for w in g[u]:
            if not blocked>>w&1: yield from visit(w,v,blocked)
    out=[]
    for z in (1,2,3):
        a,b=sorted({1,2,3}-{z})
        out.append(sorted({Y.bit_count()-2 for X in visit(0,z,(1<<a)|(1<<b)) for Y in visit(a,b,X^(1<<a)^(1<<b))}))
    return out

def test(n):
    cnt=Counter();examples={}
    for g in candidates(n):
        if not allowed(g): continue
        r=links(g)
        code=tuple(sorted(len({p%2 for p in X}) for X in r))
        examples.setdefault(code,(g,r))
        cnt[code]+=1
    print(n,dict(cnt),flush=True)
    for key,x in examples.items():print(key,x)

if __name__=="__main__":
    for s in (sys.argv[1:] or [6, 8, 10, 12, 14]):
        assert int(s) in (6,8,10,12,14)
        test(int(s))
