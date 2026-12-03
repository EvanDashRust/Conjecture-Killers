"""Apply the cell-parity routing to genuine maximum cuts of G78, seeking a balanced C16→C32."""
from pathlib import Path
import runpy,sys
from itertools import combinations
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'constructions'/'rotation_deps'))
from pysat.card import CardEnc
from pysat.solvers import Solver
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
r=runpy.run_path(str(here/'2026-11-29_odd_residual.py'));base=r['base'];bits=r['bits']
a=base['graph6']((here.parent/'parity'/'exoo_g78_correct.g6').read_text());n=len(a)
E=[(i,j) for i,row in enumerate(a) for j in bits(row) if i<j]
W=WCNF();W.append([1])
for i,j in E:W.append([i+1,j+1],weight=1);W.append([-i-1,-j-1],weight=1)
with RC2(W,solver='cadical195') as rc:rc.compute();cap=rc.cost
P=[[1]];Z=[]
for k,(i,j) in enumerate(E):
    v=n+k+1;Z.append(v);P.extend(([i+1,j+1,v],[-i-1,-j-1,v]))
P+=CardEnc.atmost(Z,cap,top_id=Z[-1]).clauses
def cells(X):
    result=[]
    for i in bits(X):
        same=list(bits(a[i]&X));assert len(same)<=1
        if not same:result.append((i,))
        elif same[0]>i:result.append((i,same[0]))
    return result
def routed(X):
    Y=(1<<n)-1-X
    A,B=cells(X),cells(Y);pos={v:i for i,cell in enumerate(A) for v in cell}
    rows=[]
    for Q in B:
        mask=0
        for y in Q:
            for x in bits(a[y]&X):mask^=1<<pos[x]
        rows.append(mask)
    sys=base['System'](rows,len(A))
    for z in sys.coset(0):
        if not z:continue
        S=sum(1<<v for i in bits(z) for v in A[i])
        short=[Q for i,Q in enumerate(A) if z>>i&1 and len(Q)==2]
        long=[Q for Q in B if len(Q)==2 and (a[Q[0]]&S).bit_count()==1]
        yield S,short,long
def cycle(routes):
    E={}
    for t in routes:
        for a in (t,tuple(reversed(t))):E.setdefault(a[0],[]).append(a)
    for root in E:
        def dfs(x,seen,P,m,d,odd):
            for t in E[x]:
                if len(t)>1 and t[-1]==x:continue
                y=t[-1];nd=d+len(t)-3;no=odd or len(t)!=3
                if y==root:
                    if m+1==16 and nd==0 and no:
                        Q=P+list(t[1:-1]);assert len(Q)==32 and len(set(Q))==32;return Q
                    continue
                if y<root or y in seen or m+1>=16:continue
                q=dfs(y,seen|{y},P+list(t[1:]),m+1,nd,no)
                if q:return q
        q=dfs(root,{root},[root],0,0,False)
        if q:return q
with Solver(name='cadical195',bootstrap_with=P) as sol:
    tested=0;kc=0
    while sol.solve():
        M=sol.get_model();X=sum(1<<i for i,h in enumerate(M[:n]) if h>0);tested+=1
        sol.add_clause([-v for v in M[:n]])
        for C in (X,(1<<n)-1-X):
            for S,small,long in routed(C):
                if not small or not long or S.bit_count()<16:continue
                kc+=1;R=r['kernel'](a,S,small,long);q=cycle(R)
                if q:
                    print('maximum',cap,'cuts tested',tested,'kernels tested',kc,'X',list(bits(C)),
                          'S',list(bits(S)),'short',small,'long',long,'C32',q,flush=True)
                    raise SystemExit
        if tested%1000==0:print('cuts',tested,'kernels',kc,flush=True)
        if len(sys.argv)>1 and tested>=int(sys.argv[1]):break
