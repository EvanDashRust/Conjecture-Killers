"""Select a partial perfect matching on a cycle, replacing its edges by 2-paths.

Enumeration is exact for the displayed orders: add one edge-path at a time
and discard a partial matching exactly when its new chord closes a dyadic
cycle. An odd base cycle has one unmatched vertex, fixed to 0 by symmetry.
"""
from collections import Counter


def search(n, limit=500_000):
    if n & (n-1)==0:
        return None, 'base dyadic'
    g=[{(i-1)%n,(i+1)%n} for i in range(n)]
    checks=Counter()
    def forbidden(u,v):
        targets={2**k-2 for k in range(2,(len(g)+1).bit_length()+1) if 2**k<=len(g)+1}
        def dfs(here,used,l):
            if here==v:
                return l in targets
            if l>=max(targets):
                return False
            for t in g[here]:
                if not (used>>t&1) and dfs(t,used|1<<t,l+1):
                    return True
            return False
        return dfs(u,1<<u,0)
    def recurse(available,matching):
        checks['nodes']+=1
        if checks['nodes']>limit:
            raise TimeoutError()
        if not available:
            return tuple(matching)
        u=min(available)
        for v in sorted(available-{u}):
            if forbidden(u,v):
                continue
            z=len(g)
            g.append({u,v})
            g[u].add(z)
            g[v].add(z)
            out=recurse(available-{u,v},matching+[(u,v)])
            g[v].remove(z)
            g[u].remove(z)
            g.pop()
            if out is not None:
                return out
        return None
    try:
        return recurse(set(range(n)) - ({0} if n%2 else set()),[]),checks['nodes']
    except TimeoutError:
        return None,'node limit'

if __name__=='__main__':
    for n in range(3,27):
        print(n,search(n),flush=True)
