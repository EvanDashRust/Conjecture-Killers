"""Exact leaf ring checks for two terminal ears with missing ordinary stem sites."""
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement,product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'parity'))
from verify_rank_two import core,prove

SIZES=(0,3,5,6,10,12)


def nearby():
    for d in (1,2,3):
        survivors=[];nodes=0
        for a,b in combinations_with_replacement(SIZES,2):
            adj,labels,_=core('B',(a,d,b),7)
            try:nodes+=prove(adj,[x for x in labels if x[0]!=1],[],None)
            except ValueError:survivors.append((a,b))
        print('distance',d,'nodes on exclusions',nodes,'surviving pairs',survivors)
        assert survivors==([(0,0),(0,12),(12,12)] if d==2 else [])


def stem(a,u,v,b,R=7):
    adj={i:set() for i in range(3)};labels=[];keep=[]
    def seg(points):
        for x,y in zip(points,points[1:]):
            adj.setdefault(x,set()).add(y);adj.setdefault(y,set()).add(x)
    for j,(x,y,l) in enumerate([(0,0,a),(0,1,u),(2,1,v),(2,2,b)]):
        arms=[(x,y,l)] if l else [(x,None,R+1),(y,None,R+1)]
        for i,(s,t,n) in enumerate(arms):
            z=[(j,i,d) for d in range(1,n)]
            seg([s,*z]+([t] if t is not None else []));labels+=z
            if j==1 or j==2:
                if l or i==0:keep+=z[1::2]
                elif i==1:
                    # long half at the bare central site. Eligibility phase is tested after
                    # its parity relative to the terminal has been supplied by the caller.
                    pass
    return adj,labels,keep


def short_stem(m):
    surv=[];nodes=0;processed=0
    for a,b in combinations_with_replacement(SIZES,2):
        for u,v in product(range(1,m+1),repeat=2):
            if a==b and u>v:continue
            g,L,E=stem(a,u,v,b)
            odd=bool((a|b|(u+v))&1)
            # (u+v) even: even from the two endpoints means the same parity.
            try:nodes+=prove(g,L,[],None if odd else E)
            except ValueError:surv.append((a,u,v,b,'odd' if odd else 'bad-eligible'))
            processed+=1
        print('leaf pair',a,b,'tested',processed,'surv',len(surv),'nodes',nodes,flush=True)
    print('details',surv,flush=True)


if __name__=='__main__':
    nearby()
    if len(sys.argv)>1:short_stem(int(sys.argv[1]))
