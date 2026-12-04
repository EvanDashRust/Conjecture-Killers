"""Exact prefix-to-gate menus for the spacing-three contact model."""
from spacing_three_walks import graph, extensions, probe
from collections import Counter

def common_menu(walk, tree):
    adj = graph(walk,tree)
    n = len(walk)
    distance = {0:0}
    queue = [0]
    for u in queue:
        for v in tree[u]:
            if v not in distance:
                distance[v] = distance[u]+1
                queue.append(v)
    menus = []
    for u in range(len(tree)):
        end = n+u
        seen_lengths = set()
        def path(v, seen, length):
            if v==end:
                seen_lengths.add(length-1-distance[u])
                return
            for w,d in adj[v]:
                if not seen>>w&1:
                    path(w,seen|1<<w,length+d)
        path(0,1,0)
        menus.append(seen_lengths)
    return set.intersection(*menus)

def test(n):
    level=[((0,),[[]])]
    for step in range(1,n):
        new=[]
        for w,t in level:
            for v,tt in extensions(w,t):
                if len(w)>=2 and w[-2]==v:
                    continue
                ww=w+(v,)
                if probe(ww,tt)=='survives':
                    new.append((ww,tt))
        level=new
    fail=[]
    stats=Counter()
    universal=None
    for w,t in level:
        if all(x!=y for x,y in zip(w,w[1:])):
            continue
        common=common_menu(w,t)
        universal=common.copy() if universal is None else universal & common
        starts=sorted(a for a in common if all(a+i in common for i in range(4)))
        stats[bool(starts)]+=1
        if not starts and len(fail)<4:
            fail.append((w, sorted(common)))
    print(n,dict(stats),'universal',sorted(universal or set()),'fail',fail,flush=True)

if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):
        test(n)

