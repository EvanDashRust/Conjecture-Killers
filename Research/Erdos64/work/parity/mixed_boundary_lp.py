from pathlib import Path
from itertools import combinations_with_replacement,combinations,permutations
from mixed_message_lp import machine
import sys,json
sys.path.insert(0,str(Path(__file__).parent/'lp_deps'))
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def gen(R,hard=False):
    H,comp,shift,norm,active=machine(R,hard);rows=set()
    def save(cost,ins,out,cap,bound):
        pairs=tuple(sorted((u,v)for j,(u,v) in enumerate(zip(ins,out))if j!=cap))
        rows.add((cost,pairs,bound))
    for ins in combinations_with_replacement(sorted(H),3):
        if all(map(active,ins)):
            for out in set(permutations((-1,-1,1))):
                save(-6,ins,out,None,False)
                for i in range(3):
                    if ins[i]==0:save(-4,ins,out,i,True)
        for bad in [(),(0,1),(1,2),(0,2)]:
            if hard and bad and any(abs(t)&56 for t in ins):continue
            def sp(u,v):return int(tuple(sorted((u,v)))==bad)
            if not all(comp(ins[u],ins[v],sp(u,v))for u,v in combinations(range(3),2)):continue
            out=[]
            for i in range(3):
                j,k=(i+1)%3,(i+2)%3
                out.append(norm(shift(ins[j],sp(i,j))|shift(ins[k],sp(i,k))))
            save(2 if bad else 1,ins,out,None,False)
            for i in range(3):
                if ins[i]:continue
                # Boundary actual charge equals twice the score of the sole
                # permitted turn. Worst possible H7A ordinary turn is -1.
                cost=4*sp((i+1)%3,(i+2)%3) if bad else -2
                save(cost,ins,out,i,True)
    return sorted(rows)

def fit(R,slack,hard=False):
    rows=gen(R,hard);edges=sorted({tuple(sorted((a,b))) for _,p,_ in rows for a,b in p if a!=b});ix={p:i for i,p in enumerate(edges)};n=len(ix)
    i=[];j=[];x=[];rhs=[]
    for z,(cost,es,cap) in enumerate(rows):
        for a,b in es:
            if a==b:continue
            i.append(z);j.append(ix[min(a,b),max(a,b)]);x.append(1 if a<b else -1)
        if cap:i.append(z);j.append(n);x.append(-1)
        rhs.append(cost-(slack if not cap else 0))
    A=coo_matrix((x,(i,j)),shape=(len(rows),n+1)).tocsr()
    y=linprog([0]*n+[1],A_ub=A,b_ub=rhs,bounds=[(None,None)]*(n+1),method='highs')
    assert y.success
    print(R,'slack',slack,'boundary cost',y.fun,flush=True)
    Path(__file__).with_name(f'mixed_boundary{R}_{slack}_{hard}.json').write_text(json.dumps(dict(slack=slack,loss=y.fun,dual=list(zip(edges,map(float,y.x[:-1]))))))
if __name__=='__main__':fit(int(sys.argv[1]),float(sys.argv[2]),len(sys.argv)>3)
