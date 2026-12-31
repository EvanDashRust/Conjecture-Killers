"""Binary counts, transition rules and independent small graph controls.
The square-bearing incidence arrays test the algebra only.
"""
from itertools import product,combinations,permutations
from collections import Counter
stats=Counter()
W=[tuple(j for j in range(8) if (1<<j)&s)
   for s in (40,144,240,81,44,14,134,69)]

def states(W):
    for row in product(*[[()]+list(combinations(r,2)) for r in W]):
        v=[0]*8
        for r in row:
            for x in r:v[x]+=1
        yield row,v

def transpose(W):
    return [tuple(i for i,r in enumerate(W) if x in r) for x in range(8)]

def test(W):
    # Check no one-free solution even when any pair at the high row is allowed.
    for row,v in states(W):
        assert not any(v) or sum(i in (1,2) for i in v)>=2
    m,=[i for i,a in enumerate(W) if len(a)==4]
    assert all(len(transpose(W)[k])==3 for k in W[m])
    out=Counter()
    for row,v in states(W[:m]+[()]+W[m+1:]):
        if any(v[j]%4 not in (0,3) for j in range(8) if j not in W[m]):continue
        out[tuple(v[j] for j in W[m])]+=1
    f=(2,2,2,2)
    for i in range(4):
        w=tuple(1 if j==i else 2 for j in range(4))
        assert (out[f]+out[w])%2==1
        stats['one-bank parity tests']+=1
    for dropped in W[m]:
        G=W[:m]+[tuple(x for x in W[m] if x!=dropped)]+W[m+1:]
        assert sum(len(r)-1 for r in G)==14
        D=Counter()
        foot=Counter()
        cores=set()
        for row,v in states(G):
            bad=[i for i,d in enumerate(v) if d%4 not in (0,3)]
            if len(bad)!=2:continue
            a,b=bad
            assert 1<=v[a]<=2 and 1<=v[b]<=2
            D[a,b]+=1
            D[a,b,'equal']+=int(v[a]==v[b])
            for p,q in ((a,b),(b,a)):
                if v[p]==2:
                    D[p,q,'two']+=1
                    if p==dropped and q in W[m]:
                        assert set(row[m])==set(W[m])-{p,q}
                        stats['mandatory pair states']+=1
            for k,j in enumerate(row):
                for x in j:foot[a,b,k,x]+=1
            if v[a]==v[b]==2:cores.add((row,a,b))
        assert all(t%2==0 for t in foot.values())
        for a,b in combinations(range(8),2):
            assert all(D[k]%2==1 for k in [(a,b),(a,b,'equal'),(a,b,'two'),(b,a,'two')])
            stats['pair tests']+=1
        A=Counter()
        J=Counter()
        used=set()
        for row,p,q in cores:
            for i,j in ((p,q),(q,p)):
                for k,r in enumerate(row):
                    if i in r:used.add((i,k))
                def leaves(x):
                    # Multiplicities kept because this control has squares.
                    return [z for k,r in enumerate(G) if not row[k] and x in r for z in r if x!=z]
                for t in [j]+leaves(j):
                    J[i,t]+=1
                    for l in leaves(i):A[l,t]+=1
        assert used=={(j,i)for i,r in enumerate(G)for j in r}
        for i,j in product(range(8),repeat=2):
            assert J[i,j]%2==int(i!=j)
            assert A[i,j]%2==(sum(i in r and j in r for r in G)%2 if i!=j else 0)
            stats['two matrix entries']+=1
        stats['core states']+=len(cores)
test(W);test(transpose(W))

# Independent physical bookkeeping on two paths and their common site.
# Each pair of path sizes is tested without claiming dyadic avoidance.
def check_links():
    for i in range(2,10):
        D=1<<i
        for j in range(2,D-3):
            k=D-2-j
            if k<2:continue
            for p,q,r,s in permutations(range(4)):
                # p to r and q to s in the projection, with new disjoint internal sites.
                L=[p]+list(range(4,4+j-1))+[r]
                U=[q]+list(range(4+j,4+j+k-1))+[s]
                P=L+U[::-1]
                assert len(P)==D and len(set(P))==D
                def lift(A,start,apex):
                    T=[apex,A[0]]
                    for h,x in enumerate(A[1:]):T.extend([start+h,x])
                    return T
                J=lift(L,D+10,-1)
                K=lift(U,2*D+15,-1)
                assert len(set(J))==2*j+2==len(J)
                assert len(set(K))==2*k+2==len(K)
                assert set(J)&set(K)=={-1}
                assert len(J)+len(K)==2*D
                stats['four-contact lift checks']+=1
check_links()
for name,count in sorted(stats.items()):print(name,count)
