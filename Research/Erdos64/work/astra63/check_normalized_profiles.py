"""Normalized profiles, addition and summary of the separate geng run."""
from itertools import combinations_with_replacement
from pathlib import Path
from collections import Counter
import re

root=Path(__file__).parent/'demand_tests'
F=frozenset([1,4,5,6])
J=frozenset([3,4,5,*range(9,15)])
def classify(A,k):
    X={i-k for i in A}
    if min(X)<=0:return 'short'
    if any(set(range(i,2*i+1))<=X for i in X):return 'interval'
    if F<=X:return 'F'
    if J<=X:return 'J'
    return 'miss'

def good(x):
    return x>=4 and (x&(x-1))==0
def check(add):
    cases=0
    for (A,k),(B,l) in combinations_with_replacement(add,2):
        for s in range(3-k-l):
            if not s and 1 in A and 1 in B:continue
            assert any(good(x+y+s) for x in A for y in B),(A,k,B,l,s)
            cases+=1
    return cases
C=Counter()
obs=[]
for s in (root/'profiles.txt').read_text().splitlines():
    v=s.split()
    if v[0]=='done':continue
    k,d=map(int,v[2:4])
    A=frozenset(i for i in range(d.bit_length()) if d>>i&1)
    assert all(i>=1 for i in A)
    C[classify(A,k)]+=1
    obs.append((A,k))
assert len(set(obs))==len(obs)==755 and C['miss']==0
print('library',sorted(C.items()),check(obs))
seeds=[F,J]+[frozenset(range(x,2*x+1)) for x in range(1,86)]
samples=[(frozenset([1]),1),(frozenset([1]),2),(frozenset([2]),2)]
for k in range(3):
    samples.extend((frozenset(i+k for i in B),k) for B in seeds)
print('direct pattern tests',check(samples))

records=(root/'tight_enumerate.txt').read_text().split('>A ')[1:]
T=Counter()
for i,R in enumerate(records,3):
    rows=R.strip().splitlines()
    assert re.search(r'-Cfd2D\d+ n='+str(i)+r' e='+str((3*i-2)//2)+r'(?:-\d+)?$',rows[0])
    assert rows[1].startswith('>Z ')
    n=int(rows[1].split()[1])
    if n:
        a,b,k0,k1,k2,miss,short,full,f,j=map(int,re.findall(r'\d+',rows[2]))
        assert a==n and not b and not miss
        assert k0+k1+k2==short+full+f+j==n*i*(i-1)//2
        T.update(graphs=n,pairs=k0+k1+k2,short=short,interval=full,F=f,J=j)
    else:assert len(rows)==2
print('geng log through',i,sorted(T.items()))
