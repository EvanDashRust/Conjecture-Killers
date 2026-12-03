"""Upper-bound twist density from a high-girth cubic quotient's local messages.

Message masks record all distances to FIRST marked vertices in a directed
branch out to radius R.  Strong and weak ports on an immediate marked
neighbor differ only in the second coordinate.  Local stars are balanced
in both orientations across every edge.  An LP solution is exploratory
unless its dual or an equivalent exact inequality has been verified.
"""
from pathlib import Path
from itertools import combinations_with_replacement
from functools import lru_cache
from collections import Counter
import sys,argparse,json


def automaton(bad,strong):
    R=max(bad);lim=(1<<(R+1))-1
    @lru_cache(None)
    def compatible(u,v):
        return all(not (u>>i&1 and (v>>(k-i))&1) for k in bad for i in range(1,k))
    maskset={0,2}
    while True:
        nxt=maskset|{((u|v)<<1)&lim for u,v in combinations_with_replacement(maskset,2) if compatible(u,v)}
        if nxt==maskset:break
        maskset=nxt
    # A directed message 2 is weak/ordinary, -2 specifically designates strong.
    ms=sorted(maskset|({-2} if strong else set()));rows=set();edges=set()
    badmask=sum(1<<i for i in bad)
    def save(incoming,outgoing,active):
        entry=tuple(sorted(zip(incoming,outgoing)))
        edges.update((min(a,b),max(a,b)) for a,b in entry if a!=b)
        rows.add((active,entry))
    for u,v,w in combinations_with_replacement(ms,3):
        a,b,c=map(abs,(u,v,w));ins=u,v,w
        if not ((a|b|c)&badmask):
            if strong:
                for i in range(3):save(ins,tuple(2 if j==i else -2 for j in range(3)),1)
            else:save(ins,(2,2,2),1)
        if sum(x<0 for x in ins)>=2:continue
        if compatible(a,b) and compatible(a,c) and compatible(b,c):
            save(ins,tuple(((x|y)<<1)&lim for x,y in [(b,c),(a,c),(a,b)]),0)
    return sorted(rows),sorted(edges),len(ms)


def run(bad,strong):
    rows,edges,n=automaton(bad,strong)
    print('masks',n,'stars',len(rows),'edge constraints',len(edges),flush=True)
    sys.path.insert(0,str(Path(__file__).resolve().parent/'lp_deps'))
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    ix={p:i+1 for i,p in enumerate(edges)};ri=[];cj=[];values=[]
    for j,(active,e) in enumerate(rows):
        ri.append(0);cj.append(j);values.append(1)
        for u,v in e:
            if u!=v:
                ri.append(ix[min(u,v),max(u,v)]);cj.append(j);values.append(1 if u<v else -1)
    M=coo_matrix((values,(ri,cj)),shape=(len(edges)+1,len(rows))).tocsr()
    z=linprog([-active for active,_ in rows],A_eq=M,b_eq=[1]+[0]*len(edges),method='highs')
    assert z.success
    print('maximum local density',-z.fun,flush=True)
    return dict(bad=bad,strong=strong,density=-z.fun,atoms=[(rows[i],float(x)) for i,x in enumerate(z.x) if x>1e-7],
                dual=list(zip(edges,map(float,z.eqlin.marginals[1:]))))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('out',type=Path);ap.add_argument('bad',type=int,nargs='+');ap.add_argument('--strong',action='store_true')
    args=ap.parse_args();d=run(tuple(sorted(set(args.bad))),args.strong);args.out.write_text(json.dumps(d))
