"""Reconstruct the stored terminal-price profiles."""
from pathlib import Path
from collections import Counter
from check_dyadic_slack_rank import cycle_masks

D=(4,8,16,32,64)
def menu(N,x,y):
    def counts(v,used):
        if v==y:
            yield len(used)-1
        else:
            for w in N[v]-used:
                yield from counts(w,used|{w})
    return frozenset(counts(x,{x}))

observed=set()
orders=[]
for line in (Path(__file__).parent/'demand_tests'/'profiles.txt').read_text().splitlines():
    f=line.split()
    if f[0]=='done':
        orders.append(int(f[1].split('=')[1]))
        continue
    x,y,k,mask=map(int,f[:4])
    n,m=[int(v.split('=')[1]) for v in f[4:6]]
    edges=[tuple(map(int,v.split('-'))) for v in f[6:]]
    assert len(edges)==m==len(set(edges))
    N=[set() for _ in range(n)]
    for v,w in edges:
        assert 0<=w<v<n
        N[v].add(w)
        N[w].add(v)
    assert 2*n-sum((len(s)+1)//2 for s in N)==3
    assert k==len(N[x])%2+len(N[y])%2
    assert all(c.bit_count() not in D for c in cycle_masks(n,edges))
    A=menu(N,x,y)
    assert A and sum(1<<i for i in A)==mask
    assert (k,A) not in observed
    observed.add((k,A))
    if k<=1 and 1 not in A:
        assert any(a+1 in D for a in A)
    if k==0:
        assert any(a+2 in D for a in A)
assert orders==list(range(3,26))
out=Counter()
lst=sorted(observed,key=lambda z:(z[0],sorted(z[1])))
for i,(k,A) in enumerate(lst):
    for l,B in lst[i:]:
        for s in range(3-k-l):
            if s==0 and 1 in A and 1 in B:continue
            assert any(a+b+s in D for a in A for b in B)
            out[s]+=1
print("profiles",len(observed),"by odd-site count",sorted(Counter(k for k,A in observed).items()))
print("unordered pairs with repetition, by added edges",sorted(out.items()))
print("tests",sum(out.values()))
