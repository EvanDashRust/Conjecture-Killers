"""Can a four-face chart immerse locally injectively in any dyadic-free graph?"""
from collections import Counter
from itertools import combinations
from rotating_hex import patch
from hexagonal_disk import small_cycle


def verify(girth=3,subcubic=False):
    tile=patch({(0,0),(0,1),(1,0),(0,2)})
    sites=sorted(tile)
    a=[{sites.index(z) for z in tile[s].values()} for s in sites]
    incompatible=[set(adj) for adj in a]
    for root in range(len(a)):
        def walk(v,prior,k):
            if k in (2,4) or 1<=k<girth:
                incompatible[root].add(v)
            if k<max(4,girth-1):
                for w in a[v]-{prior}:
                    walk(w,v,k+1)
        walk(root,-1,0)
    begin=tuple(range(len(a)))
    todo=[begin];seen={begin};counts=Counter()
    while todo:
        part=todo.pop()
        blocks={g:[i for i,k in enumerate(part) if k==g] for g in sorted(set(part))}
        adj={g:{part[z] for i in b for z in a[i]} for g,b in blocks.items()}
        cycle=small_cycle(adj)
        if not cycle and girth>3:
            def short(root,path):
                if len(path)>=3 and root in adj[path[-1]]:
                    return tuple(path)
                if len(path)<girth-1:
                    for w in adj[path[-1]]-set(path):
                        if w>root:
                            r=short(root,path+[w])
                            if r:return r
                return None
            cycle=next((c for root in adj if (c:=short(root,[root]))),None)
        if cycle:
            counts[len(cycle)]+=1
            pairs=combinations(cycle,2)
        else:
            over=next((row for row in adj.values() if len(row)>3),None)
            if not subcubic or over is None:
                print('survivor',len(adj),'max degree',max(map(len,adj.values())),part,adj,dict(counts))
                return False
            pairs=combinations(sorted(over),2)
        for i,j in pairs:
            if any(y in incompatible[x] for x in blocks[i] for y in blocks[j]):
                continue
            child=tuple(min(i,j) if k==max(i,j) else k for k in part)
            if child not in seen:
                seen.add(child);todo.append(child)
    print('all',len(seen),'partition states',dict(counts))
    return True


if __name__=='__main__':
    import sys
    verify(next((int(s) for s in sys.argv[1:] if s.isdigit()),3),'--subcubic' in sys.argv)
