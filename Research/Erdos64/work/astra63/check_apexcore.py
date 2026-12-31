"""Ledger and frozen-chain rule checks for the marked-leaf program."""
from pathlib import Path
from itertools import product
rows={}
for line in Path("apexcore.txt").read_text().splitlines():
    *v,flag=line.split()
    assert flag=="CLOSED" and len(v)==11
    c,n,dead,e,t,a,f,size,depth,q,direct=map(int,v)
    assert c not in rows and c&(c-1) and n==1+e+t+a+f
    assert 0<dead<=n and c<=size<=128 and depth<256 and q>=1
    assert (direct>0)==(4<=c<=11)
    rows[c]=n
assert sorted(rows)==[i for i in range(3,max(rows)+1) if i&(i-1)]
print("closed rows, last circumference, visits:",len(rows),max(rows),sum(rows.values()))
tests=0
for l in range(1,9):
    for words in product('ms',repeat=l):
        if words.count('s')>1:continue
        for a,b in product(range(3,11),repeat=2):
            have=int('s' not in words)
            reject=(a>=4 and b>=4) or (not have and max(a,b)>=4)
            after=have+int(a==3)+int(b==3)
            assert reject==(after<=1)
            tests+=1
print("full endpoint and spare budgets:",tests)
continuation = {}
for name in ("apexleaf.txt","apexleaf_continuation.txt"):
    for line in Path(name).read_text().splitlines():
        *v,flag=line.split()
        assert flag=="CLOSED" and len(v)==11
        c,n,dead,e,t,a,f,size,depth,q,direct=map(int,v)
        assert c not in continuation and c&(c-1) and n==1+e+t+a+f
        assert 0<dead<=n and c<=size<=128 and depth<256
        continuation[c]=n
assert sorted(continuation)==[i for i in range(3,max(continuation)+1) if i&(i-1)]
print("spare first, last circumference and visits",max(continuation),sum(continuation.values()))
print("PASS ledger and pruning arithmetic only")
