"""Independent direct graph/isomorphism search attaining width up to four.
Equality is verified by a full canonical colored adjacency list after exact
permutation of stable color classes. No linear-forest states are used.
"""
from itertools import combinations
from width3_types import canonical
from time import perf_counter
from collections import Counter

def newest_cycle(adj,target):
    v=len(adj)-1
    def dfs(x,seen,length):
        if length in (4,8,16,32,64) and v in adj[x]:return True
        if length>=target:return False
        for w in adj[x]:
            if (seen>>w)&1==0 and dfs(w,seen|1<<w,length+1):return True
        return False
    return dfs(v,1<<v,1)

def run(width,target,all_degrees):
    old={((),()):([],())}
    t=perf_counter()
    for n in range(1,100):
        nxt={}
        for g,front in old.values():
            for k in range(len(front)+1):
                for ns in combinations(front,k):
                    if not all_degrees and (k>3 or any(len(g[v])>=3 for v in ns)):continue
                    if len(front)+1-width > (k>=3) + sum(len(g[v])==2 for v in ns)+sum(len(g[v])>=3 for v in front):
                        continue
                    gg=g+[set(ns)]
                    for v in ns:gg[v].add(n-1)
                    if not newest_cycle(gg,target):
                        current=front+(n-1,)
                        must=tuple(v for v in current if len(gg[v])<3)
                        rest=tuple(v for v in current if len(gg[v])>=3)
                        choices=(must+s for k in range(width+1-len(must))for s in combinations(rest,k))if all_degrees else (must,)
                        for keep in choices:
                            assert len(keep)<=width
                            if not keep:
                                print('winner',n,g,flush=True);return
                            code=canonical(gg,keep)
                            if code not in nxt:
                                nxt[code]=[set(row) for row in gg],keep
                    for v in ns:gg[v].remove(n-1)
        print('n',n,'concrete types',len(nxt),'time',round(perf_counter()-t,2),flush=True)
        if not nxt:break
        old=nxt

if __name__=='__main__':
    import sys
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='all')
