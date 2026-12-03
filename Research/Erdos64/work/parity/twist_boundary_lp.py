"""Minimize the boundary loss when a bridge end block is capped by an empty branch."""
from pathlib import Path
import json,sys
from twist_spacing_lp import automaton
sys.path.insert(0,str(Path(__file__).parent/'lp_deps'))
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

def run():
    rows,edges,_=automaton((1,3,5,6,7),True);ix={p:i for i,p in enumerate(edges)};n=len(ix)
    A=lil_matrix((len(rows)+1500,n+1));B=[];tags=[]
    def add(row,cap,var=None):
        i=len(B);B.append(cap)
        for u,v in row:
            if u!=v:A[i,ix[min(u,v),max(u,v)]]+=(1 if u<v else -1)
        if var is not None:A[i,n]=var
    for active,es in rows:
        add(es,3-24*active)
        # At the boundary directly combine its vertex inequality with the
        # effect of capping with an all-unmarked incoming branch.
        if not active:
            for i,(u,v) in enumerate(es):
                if u==0:add(es[:i]+es[i+1:],3,-1)
    bds=[(None,None)]*n+[(0,None)]
    z=linprog([0]*n+[1],A_ub=A[:len(B)].tocsr(),b_ub=B,bounds=bds,method='highs')
    assert z.success
    print('extra budget at unmarked boundary',z.fun,flush=True)
    return dict(bound=z.fun,dual=[(p,float(z.x[i])) for p,i in ix.items() if abs(z.x[i])>1e-8])
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run()))
