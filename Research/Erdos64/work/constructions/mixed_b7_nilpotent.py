"""All H7A/H7B/H15 endpoints of the two-centre nilpotent dumbbell test."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'parity'))
from nilpotent_dumbbells import one,types3
from nonabelian_rectangle import graph6,LIB,bits,path_list,plus
from winding_twist_pair import rooted
from itertools import combinations_with_replacement,product
from collections import Counter

def data():
    d=types3()
    g=graph6(LIB['B7']);V=set(range(7));es=[(0,3),(1,4),(2,5),(3,4),(3,5),(4,5)]
    for u,v in es:
        h=g.copy();h[u]^=1<<v;h[v]^=1<<u
        W=frozenset(len(p)for p in path_list(h,V,u,v))
        for s in range(3):
            dists=lambda a:{len(p)-1 for p in path_list(h,V,s,a)} if s!=a else {0}
            T=plus(dists(u),dists(v))
            R=frozenset(c+2*m for c,m in rooted('B7',(u,v),s))
            d.setdefault((T,W,R),[]).append(('B7',u,v,s))
    return d
if __name__=='__main__':
    d=data();bad=[];stats=Counter()
    for r in range(4):
      for s in range(r+1):
       for A,B in combinations_with_replacement(d,2):
        ok=[(i,j) for i,(X,Y) in enumerate(((A,B),(B,A))) for j in (1,2) if one(X,Y,r,s,j)]
        if not ok:bad.append((d[A][0],d[B][0],r,s))
        stats[bool(ok)]+=1
    print(len(d),stats,bad)
