"""Simultaneous rail lengths on a literal four-port piece K minus two adjacent sites."""
from collections import Counter
from bead_transfers import HERE,graph6,neighbors,three_connected
import sys


def passages(adj,u,v):
    left=list(neighbors(adj[u]&~(1<<v)))
    right=list(neighbors(adj[v]&~(1<<u)))
    options=[[[] for _ in right] for a in left]
    for i,s in enumerate(left):
        def walk(z,mask):
            if z in right:
                options[i][right.index(z)].append(mask)
                return
            for w in neighbors(adj[z]&~(mask|(1<<u)|(1<<v)|(1<<left[1-i]))):
                walk(w,mask|(1<<w))
        walk(s,1<<s)
    res=set()
    for j in range(2):
        for a in options[0][j]:
            for b in options[1][1-j]:
                if not a&b:res.add((a|b).bit_count()-2)
    assert res
    return tuple(sorted(res))


if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        tally=Counter()
        types=Counter()
        witnesses={}
        for line in (HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines():
            m,edges=graph6(line)
            adj=[0]*m
            for u,v in edges:adj[u]|=1<<v;adj[v]|=1<<u
            if not three_connected(adj):continue
            for u,v in edges:
                values=passages(adj,u,v)
                gap=min((b-a for a,b in zip(values,values[1:])),default=0)
                tally[gap]+=1
                if gap==0:
                    types[values]+=1
                    witnesses.setdefault(values,(line,(u,v)))
        print(n,'least positive gap or zero for rigidity',dict(sorted(tally.items())),
              'rigid',types,'examples',witnesses,flush=True)
