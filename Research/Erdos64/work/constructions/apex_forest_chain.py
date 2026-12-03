from collections import Counter
from pathlib import Path
def enumerate_chains(k):
    """Canonical label prefixes with a path vertex joined to one vs independently to k hubs."""
    counts=Counter()
    best=[]
    adjacency=[set() for _ in range(k)]
    def induced_adds_dyadic(end, hub):
        max_length=len(adjacency)-1
        targets={n-2 for n in (4,8,16,32,64) if n-2<=max_length}
        top=max(targets,default=0)
        def walk(u, seen, depth):
            for v in adjacency[u]:
                if v in seen: continue
                if v==hub:
                    if depth+1 in targets: return True
                elif depth+1<top:
                    seen.add(v)
                    if walk(v,seen,depth+1): return True
                    seen.remove(v)
            return False
        return walk(end,{end},0)
    def go(labels,used):
        counts[len(labels)]+=1
        if len(labels)>len(best):best[:]=labels
        for a in range(min(used+1,k)):
            if labels and induced_adds_dyadic(len(adjacency)-1,a):continue
            t=len(adjacency)
            nbr={a,t-1} if labels else {a}
            adjacency.append(nbr)
            for x in nbr:adjacency[x].add(t)
            go(labels+[a],max(used,a+1))
            for x in nbr:adjacency[x].remove(t)
            adjacency.pop()
    go([],0)
    return dict(counts),best

if __name__=='__main__':
 import sys
 for k in map(int,sys.argv[1:]):
    counts,w=enumerate_chains(k)
    print(k,counts,w,flush=True)
