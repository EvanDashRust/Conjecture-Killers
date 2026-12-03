"""Classify all connected d-sheet covers of H7A up to grounded sheet renaming.

The simultaneous conjugation centralizer is tracked at each depth. Every
tuple has precisely factorial(d)/|centralizer| grounded labelled copies.
"""
from itertools import permutations
from collections import Counter
from pathlib import Path
from math import factorial
import json,sys
from pole_covers import graph6,LIB,wiring,findcycle


def census(n):
    g=graph6(LIB['A7']);tree,chords=wiring(g);P=list(permutations(range(n)));index={p:i for i,p in enumerate(P)}
    inv=[tuple(p.index(i) for i in range(n)) for p in P]
    conj=[[index[tuple(q[p[z]] for z in iq)] for p in P] for q,iq in zip(P,inv)]
    seen=Counter();clean=[];unique=0;connected=0
    def rec(word,group):
        nonlocal unique,connected
        if len(word)<len(chords):
            available=set(range(len(P)))
            while available:
                p=min(available)
                available.difference_update(conj[r][p] for r in group)
                rec(word+[p],[r for r in group if conj[r][p]==p])
            return
        unique+=1;copies=factorial(n)//len(group)
        s={0}
        for _ in range(n):s|={P[p][a] for p in word for a in s}
        if len(s)<n:seen['split']+=copies;return
        connected+=1;h=[0]*(len(g)*n)
        for (x,y),p in zip(tree+chords,[0]*len(tree)+word):
            for a,b in enumerate(P[p]):
                u,v=n*x+a,n*y+b;h[u]|=1<<v;h[v]|=1<<u
        for L in (4,8,16,32,64):
            if L<=len(h) and findcycle(h,L):
                seen[str(L)]+=copies;break
        else:seen['clean']+=copies;clean.append([word,copies])
    rec([],list(range(len(P))))
    assert sum(seen.values())==factorial(n)**3
    return dict(degree=n,orbits=unique,connected_orbits=connected,counts=dict(seen),clean=clean)

if __name__=='__main__':
    d=census(int(sys.argv[1]));Path(sys.argv[2]).write_text(json.dumps(d));print(d,flush=True)
