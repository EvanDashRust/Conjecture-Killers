"""Exact SAT feasibility for a 3/5 covering of even cycles in a unit-row K4,M.

The parity cases quotient permutations of nonunit rows, permutations of
columns, and parity switching at a nonunit row.  The latter preserves all
cycle parities because the degree of a row along any cycle is zero or two.
"""
from itertools import combinations,combinations_with_replacement,permutations
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'constructions'/'rotation_deps'))
from pysat.solvers import Solver


def signatures(m):
    out=set()
    perms=list(permutations(range(3)))
    for row in combinations_with_replacement(range(8),m):
        if row[0]:break
        def images():
            for origin in set(row):
                for perm in perms:
                    yield tuple(sorted(sum((((col^origin)>>b)&1)<<i for i,b in enumerate(perm))
                                       for col in row))
        out.add(min(images()))
    return sorted(out)


@cache
def circuits(m):
    cs=set()
    for k in range(2,min(4,m)+1):
        for rows in combinations(range(4),k):
            for rp in permutations(rows[1:]):
                rr=rows[:1]+rp
                for cols in permutations(range(m),k):
                    es=tuple(sorted((r,c) for i,c in enumerate(cols) for r in (rr[i],rr[(i+1)%k])))
                    cs.add(es)
    return sorted(cs)


def solve(sig):
    next_id=0; constraints=[]; base={}
    def one_hot(p):
        nonlocal next_id
        a=tuple(range(next_id+1,next_id+p+1));next_id+=p
        constraints.append(list(a))
        constraints.extend([[-i,-j] for i,j in combinations(a,2)])
        return a
    for p in [3,5]:
        for r in range(1,4):
            for col in range(len(sig)):base[p,r,col]=one_hot(p)
    @cache
    def joint(p,terms):
        if len(terms)==1:return base[p,*terms[0]]
        a=joint(p,terms[:len(terms)//2]);b=joint(p,terms[len(terms)//2:])
        c=one_hot(p)
        for i in range(p):
            for j in range(p):constraints.append([-a[i],-b[j],c[(i+j)%p]])
        return c
    for cycle in circuits(len(sig)):
        fixed=sum(r==0 for r,col in cycle)
        terms=tuple((r,col) for r,col in cycle if r)
        if (fixed+sum((sig[col]>>(r-1))&1 for r,col in terms))%2:continue
        constraints.append([joint(p,terms)[(-fixed)%p] for p in [3,5]])
    with Solver(name='cadical195',bootstrap_with=constraints) as solver:
        if not solver.solve():return None
        values=set(i for i in solver.get_model() if i>0)
    data=[[1]*len(sig)]
    for r in range(1,4):
        row=[]
        for col in range(len(sig)):
            b=(sig[col]>>(r-1))&1
            a3=next(i for i,v in enumerate(base[3,r,col]) if v in values)
            a5=next(i for i,v in enumerate(base[5,r,col]) if v in values)
            row.append(next(x for x in range(1,31) if x%2==b and x%3==a3 and x%5==a5))
        data.append(row)
    for cy in circuits(len(sig)):
        total=sum(data[r][col] for r,col in cy)
        assert total%2 or total%3==0 or total%5==0
    return data


if __name__=='__main__':
    m=int(sys.argv[1]); cases=signatures(m)
    print('signatures',len(cases),'base circuits',len(circuits(m)),flush=True)
    for i,case in enumerate(cases):
        if len(sys.argv)>2 and i<int(sys.argv[2]):continue
        print('testing',i,case,flush=True)
        data=solve(case)
        if data is not None:
            print('witness',m,i,case,data,flush=True);break
        print('unsat',i,flush=True)
    else: print('no covering',m,flush=True)
