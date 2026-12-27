"""Alternate exact fixed-pivot recursion on at most four hexagons.
Only the physical 4/8/16 cycle tests. Fresh-site canonicalization is
valid since its six rim vertices have no prior matching edges.
"""
from itertools import count

def run(cap,defects):
    g=[{(i//6)*6+(i+1)%6,(i//6)*6+(i-1)%6} for i in range(6*cap)]
    nodes=success=0
    def path(a,b,k,seen):
        if a==b:return k==0
        return k>0 and any(path(c,b,k-1,seen|{c}) for c in g[a]-seen)
    def rec(active,free,d):
        nonlocal nodes,success
        nodes+=1
        if not free:
            if d==defects:success+=1
            return
        v=min(free)
        if d<defects:rec(active,free-{v},d+1)
        for w in sorted(free-{v}-g[v]):
            if any(path(v,w,k-1,{v}) for k in (4,8,16) if k<=6*active):continue
            g[v].add(w);g[w].add(v)
            rec(active,free-{v,w},d)
            g[v].remove(w);g[w].remove(v)
        if active<cap:
            w=6*active;g[v].add(w);g[w].add(v)
            rec(active+1,(free-{v})|set(range(w+1,w+6)),d)
            g[v].remove(w);g[w].remove(v)
    rec(1,set(range(6)),0)
    return nodes,success
for d in (0,2):
    for n in range(1,5):
        c,s=run(n,d)
        print(f"cap={n} defects={d} nodes={c} complete={s}")
