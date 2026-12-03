"""One-hot SAT for Y shapes with bounded or independently infinite arm continuations."""
from pathlib import Path
import sys
from orbit_junction import system
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'constructions'/'rotation_deps'))
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool

def run(cap,n,reach,checkdepth):
    ids=IDPool();labels,eligible,ok,rows=system(cap);w=len(ok);m=len(labels)
    X=[[[ids.id(('x',a,d,j)) for j in range(m)] for d in range(1,n+1)] for a in range(3)]
    cnf=[]
    def unique(var):
        cnf.append(var);cnf.extend(CardEnc.atmost(var,1,vpool=ids,encoding=EncType.seqcounter).clauses)
    for a in range(3):
        for d in range(1,n+1):
            y=X[a][d-1];unique(y)
            for b in range(a+1):
                for j in range(1,(d if a==b else n+1)):
                    dist=d-j if a==b else d+j
                    if dist>w:continue
                    z=X[b][j-1]
                    for v in range(m):
                        domain=ok[dist-1][v]
                        good=[z[k] for k in range(m) if domain>>k&1]
                        if len(good)<m:cnf.append([-y[v],*good])
    if reach:
        assert n>=w-1
        for a in range(3):
            live={0}
            for d in range(n):
                following={v for s in live for v in rows[s].values()}
                for s in live:
                    old=[-ids.id(('s',a,d,s))] if d>0 else []
                    for j,x in enumerate(X[a][d]):
                        if j not in rows[s]:cnf.append(old+[-x])
                        elif d+1<n:cnf.append(old+[-x,ids.id(('s',a,d+1,rows[s][j]))])
                live=following
    print('cap',cap,'n',n,'infinite',reach,'variables',ids.top,'clauses',len(cnf),flush=True)
    with Solver(name='cadical195',bootstrap_with=cnf) as solver:
        bit=[ids.id(('f',a)) for a in range(3)]
        for a in range(3):
            for j,x in enumerate(X[a][checkdepth-1]):solver.add_clause([-x,bit[a] if eligible[j] else -bit[a]])
        for k in range(4):
            a=solver.solve(assumptions=[x if i<k else -x for i,x in enumerate(bit)])
            print(k,'SAT' if a else 'UNSAT',end=' ',flush=True)
            if a:
                model={v for v in solver.get_model() if v>0}
                words=[[labels[next(i for i,x in enumerate(row) if x in model)] for row in arm] for arm in X]
                print(words,flush=True)
            else:print('',flush=True)

if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]),bool(int(sys.argv[3])),int(sys.argv[4]) if len(sys.argv)>4 else 2)
