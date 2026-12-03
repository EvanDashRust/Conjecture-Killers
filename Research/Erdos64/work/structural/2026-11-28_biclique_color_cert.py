"""Detect universal two-prime impossibility by 2-coloring exact identities.

An identity gives a monochromatic-clause obstruction when its constant is 2
or 4. The bounds in this experiment do not use the values of the primes.
"""
from pathlib import Path
from itertools import combinations
from collections import defaultdict,Counter
import runpy

m0=runpy.run_path(str(Path(__file__).with_name('2026-11-28_biclique_two_prime_sat.py')))
Solver=m0['Solver']

def identities(sig):
    m=len(sig); rows=[]
    for c in m0['circuits'](m):
        fixed=sum(r==0 for r,col in c)
        if (fixed+sum((sig[col]>>(r-1))&1 for r,col in c if r))%2:continue
        rows.append((sum(1<<(2*((r-1)*m+col)) for r,col in c if r),fixed,c))
    groups=defaultdict(list)
    for i,(a,k,c) in enumerate(rows):
        groups[a].append(((i,),k))
        for j in range(i):
            b,l,_=rows[j];groups[a+b].append(((j,i),k+l))
    obs={}
    for group in groups.values():
        for (a,i),(b,j) in combinations(group,2):
            if abs(i-j) in (2,4):
                z=tuple(sorted(set(a)^set(b)))
                if z and z not in obs:obs[z]=(a,b)
    return rows,obs

if __name__=='__main__':
    for i,sign in enumerate(m0['signatures'](4)):
        rows,obs=identities(sign)
        cnf=[]
        for h in obs:
            cnf.extend([[x+1 for x in h],[-x-1 for x in h]])
        with Solver(name='cadical195',bootstrap_with=cnf) as s:
            val=s.solve()
        print(i,sign,len(rows),Counter(len(h) for h in obs),'2-colorable',val,flush=True)
