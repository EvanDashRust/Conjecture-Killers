"""Explore mixed H7A/H15 monodromy spacing from balanced path families."""
from itertools import combinations_with_replacement
from functools import lru_cache
import sys,time
def machine(R, rawdepth=False):
    # A pair (d,k) means distance and number of special H15 turns on a
    # branch. Clamp number of such turns at two.
    def i(d,k):return 1<<(3*(d-1)+k)
    universal={1,5,6}
    def forbidden(d,k):
        return d in universal or d in (3,7) and k!=1 or d in (4,8) and k>0 or d==2 and k>0
    def bits(x):
        while x:
            q=x&-x;x-=q
            yield (q.bit_length()-1)//3+1,(q.bit_length()-1)%3
    # Quotient by equivalence against all legal remaining connectors.
    # Include a hypothetical extra special turn even in residual length 0
    # to keep this congruence closed under the formal plus/shift operation.
    ext=[(e,f)for e in range(R+1)for f in range(3)]
    signatures={i(d,k):sum(1<<j for j,(e,f)in enumerate(ext) if d+e<=R and forbidden(d+e,k+f))for d in range(1,R+1)for k in range(3)}
    reps={}
    @lru_cache(None)
    def norm(x):
        sig=0
        for d,k in bits(x):sig|=signatures[i(d,k)]
        if rawdepth:
            for d,k in bits(x):
                if d<=2:sig|=1<<(3*(R+1)+d)
        return reps.setdefault(sig,x)
    @lru_cache(None)
    def shift(a,h):
        return norm(sum(set(i(d+1,min(2,k+h)) for d,k in bits(abs(a)) if d<R)))
    @lru_cache(None)
    def comp(a,b,h):
        return not (a<0 and b<0) and not any(d+e<=R and forbidden(d+e,k+f+h) for d,k in bits(abs(a)) for e,f in bits(abs(b)))
    @lru_cache(None)
    def active(a):
        return not any(forbidden(d,k) for d,k in bits(abs(a)))
    H={0,1,-1};norm(0);norm(1)
    while True:
        old=len(H);extra=set()
        for a,b in combinations_with_replacement(H,2):
            combos=[]
            if comp(a,b,0):combos.extend(((0,0),(1,0),(0,1)))
            if comp(a,b,1):combos.append((0,0))
            for u,v in combos:extra.add(norm(shift(a,u)|shift(b,v)))
        H.update(extra)
        print('R',R,'closure',len(H),flush=True)
        if len(H)==old:break
    return H,comp,shift,norm,active

def optimize(R):
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).parent/'lp_deps'))
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    import json
    H,comp,shift,norm,active=machine(R)
    rows=set()
    def save(kind,ins,out):
        rows.add((kind,tuple(sorted(zip(ins,out)))))
    for ins in combinations_with_replacement(sorted(H),3):
        if all(map(active,ins)):
            for w in range(3):save(-6,ins,[1 if z==w else -1 for z in range(3)])
        for bad in [None,(0,1),(1,2),(0,2)]:
            def sp(u,v):return int(tuple(sorted((u,v)))==bad)
            if not all(comp(ins[u],ins[v],sp(u,v)) for u,v in [(0,1),(1,2),(0,2)]):continue
            out=[]
            for u in range(3):
                v,w=(u+1)%3,(u+2)%3
                out.append(norm(shift(ins[v],sp(u,v))|shift(ins[w],sp(u,w))))
            save(1 if bad is None else 2,ins,out)
    rows=sorted(rows);pairs=sorted({tuple(sorted((i,j)))for _,x in rows for i,j in x if i!=j});idx={p:i+1 for i,p in enumerate(pairs)}
    a=[];b=[];c=[]
    for j,(score,ent) in enumerate(rows):
        a.append(0);b.append(j);c.append(1)
        for u,v in ent:
            if u==v:continue
            a.append(idx[min(u,v),max(u,v)]);b.append(j);c.append(1 if u<v else -1)
    A=coo_matrix((c,(a,b)),shape=(1+len(pairs),len(rows))).tocsr()
    sol=linprog([s for s,e in rows],A_eq=A,b_eq=[1]+[0]*len(pairs),method='highs')
    assert sol.success
    print('R',R,'stars',len(rows),'pairs',len(pairs),'minimum expected score',sol.fun,flush=True)
    Path(__file__).with_name(f'mixed_message{R}.json').write_text(json.dumps(dict(score=sol.fun,dual=list(zip(pairs,map(float,sol.eqlin.marginals[1:]))),witness=[(row,float(x))for row,x in zip(rows,sol.x)if x>1e-8])))
if __name__=='__main__':optimize(int(sys.argv[1]))
