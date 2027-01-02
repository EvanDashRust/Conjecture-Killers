"""Finite tests of short-jump reversal, projection coverage and sharp examples."""
from itertools import product, combinations
import z3


def verify(F,n,k,full,strict=False):
    assert all(0 <= i and i+k <= j <= n for i,j in F)
    for (x,y),(u,v) in combinations(sorted(F),2):
        if x < u and y < v:
            assert (u-x)+(v-y)>=k
    W = set().union(*map(set,F))
    required = set(range(n+1))
    if not full:
        required = {x for x in required if x<=k-int(strict) or x>=n-k+int(strict)}
    assert required <= W


def sharp():
    for k in range(2,162,2):
        F = {(0,k+j) for j in range(k+1)}
        F.update((j,3*k) for j in range(k+1))
        F.update((k,2*k+j) for j in range(k+1))
        verify(F,3*k,k,True)
        F = {(j,2*k-j) for j in range(k//2+1)}
        F.update((j+k//2,5*k//2-j) for j in range(k//2+1))
        verify(F,5*k//2,k,False)
    print('continuum examples sampled at 80 integral scales each')


def solve(n,k,full):
    # Select an arbitrary *set* of chords. Shared tips cost nothing.
    s=z3.Solver()
    ed={(x,y):z3.Bool(f'b_{x}_{y}') for x in range(n+1) for y in range(x+k,n+1)}
    for i in range(n+1):
        if full or i<k or i>n-k:
            s.add(z3.Or([p for e,p in ed.items() if i in e]))
    for (x,y),p in ed.items():
        for u in range(x+1,min(n-k+1,x+k)):
            for v in range(max(y+1,u+k),min(n+1,y+k+x-u)):
                s.add(z3.Or(z3.Not(p),z3.Not(ed[u,v])))
    result=s.check()
    if result==z3.sat:
        M=s.model()
        verify({e for e,p in ed.items() if z3.is_true(M[p])},n,k,full,strict=True)
        return True
    assert result==z3.unsat
    return False


def grid():
    rows=[]
    for k in range(4,11):
        ans=[]
        for full in (True,False):
            best=next(n for n in range(2*k-1,3*k+1) if solve(n,k,full))
            ans.append(best)
        rows.append((k,*ans))
        assert ans[0]==3*k-3
        assert ans[1]==(5*k-3)//2 if k%2 else ans[1]==(5*k-4)//2
    print('grid denominator, full minimum, strict-end minimum',rows)


def reverse():
    count=0
    for x,u,y,v in combinations(range(18),4):
        for p,q in product(range(1,5),repeat=2):
            if p >= y-x or q >= v-u:
                continue
            # Distinct ordinary interiors, no other intersections.
            P=list(range(18))
            B=list(range(20,20+p-1))
            C=list(range(40,40+q-1))
            E=set()
            for W in (P,[x]+B+[y],[u]+C+[v]):
                E.update(frozenset((a,b)) for a,b in zip(W,W[1:]))
            R=P[:x+1]+B+P[u:y+1][::-1]+C+P[v:]
            assert len(R)==len(set(R))
            assert R[0]==0 and R[-1]==17
            assert all(frozenset((a,b)) in E for a,b in zip(R,R[1:]))
            assert len(P)-len(R)==u-x+v-y-p-q
            count+=1
    print('reversal paths',count)


if __name__=='__main__':
    assert __debug__
    reverse()
    sharp()
    grid()
