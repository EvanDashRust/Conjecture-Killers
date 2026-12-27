"""Exact bounded-gcd window controls. No physical fold assumption is tested."""
from math import gcd, log2
from itertools import product,combinations
assert __debug__

def choices(left,right,R):
    s=len(left)
    X=[0];Y=[0];cost=[R]
    for a,b in zip(left,right,strict=True):
        X.append(X[-1]+a);Y.append(Y[-1]+b);cost.append(cost[-1]-a-b)
    A={(i,j):cost[i]-X[j]+X[i] for i,j in combinations(range(s+1),2)}
    assert min(A.values())>0
    for (i,j),h in A.items():
        assert h==cost[j]+Y[j]-Y[i]
        assert 2*h==cost[i]+Y[j]-Y[i]+cost[j]-(X[j]-X[i])
        if j<s:assert h-A[i,j+1]==left[j]
        if i+1<j:assert h-A[i+1,j]==right[i]
    d=gcd(*A.values())
    assert all(a%d==0 for a in (*left[1:],*right[:-1],*cost[1:-1]))
    return d,{0,*A.values()}

def residues():
    n=0
    for x in product(range(1,4),repeat=6):
        g,S=choices(x[:3],x[3:],64)
        a=x[1]
        assert a%g==0
        V={0}
        for j in range(a):V={(s+t)%a for s in V for t in S}
        assert V==set(range(0,a,g))
        n+=1
    print('local windows and residue steps',n)
    for g in range(1,97):
        q=g&-g
        target={pow(2,k,2*g) for k in range(100,100+2*g)}
        for j in range(12):
            assert (pow(2,j+1,2*g) in target)==(1<<j>=q)
    print('power residue thresholds for gcd 1 through 96 OK')

def run_grid(A,B,weight):
    D=192*weight
    n=20
    vals=1
    U=set()
    for i in range(n):
        R=2*D-1-i*(3*A+3*B)
        R-=R%weight
        g,S=choices([A]*3,[B]*3,R)
        assert g==weight and min(S-{0})>=D
        nxt=0
        for c in S:nxt|=vals<<c
        vals=nxt
    assert all((vals>>z)&1 for z in range(6*D,10*D,g))
    if g>1:assert all(not (vals>>z)&1 for z in range(6*D+1,10*D,g))
    print("grid gcd",g,"advances",A,B,"step tested",2*g,'after doubling')

def exceptions():
    n=0
    for k in range(3,10):
        q=1<<k
        for p,r in product([1<<j for j in range(k)],repeat=2):
            # At most one equality is possible for an exceptional pair.
            candidates=[p-r,r-p,2*q-p-r]
            L=[a for a in candidates if a>0]
            assert len(set(L))==len(L)
            n+=1
        l=40*q
        assert 3*(l-80)>2*(l+2*q)
    print("exceptional collision checks",n)

def nested():
    # Construct a chain of nested alternative paths physically. The
    # distinguished point i on the straight route is label zero.
    tested=0
    for pos in (1,2):
        for d in range(5,8):
            for a in range(1,d-3):
                b=d-3-a
                for f in range(2,14-d):
                    for c in range(1,f):
                        blocks=[(pos,3-pos),(a,b),(c,f-c)]
                        arms=[{0},{0}]
                        V={0};total=0;l=r=0
                        edges=set();fresh=100
                        for x,y in blocks:
                            l+=x;r+=y;w=l+r
                            total+=w
                            for k in range(-l,r):edges.add((k,k+1))
                            part=[-l,*range(fresh,fresh+w-1),r]
                            fresh+=w
                            edges.update(zip(part,part[1:]))
                            A,B=arms
                            arms=[A|{v+r for v in B},B|{v+l for v in A}]
                            V=V|{v+w for v in V}|{u+v+l for u,v in product(A,A)}|{u+v+r for u,v in product(B,B)}
                            assert V=={u+v for u,v in product(*arms)}
                            assert V==set(range(total+1))
                        adj={}
                        for x,y in edges:
                            adj.setdefault(x,[]).append(y)
                            adj.setdefault(y,[]).append(x)
                        def visit(path):
                            if path[-1]==0:yield len(path)-1
                            else:
                                for y in adj[path[-1]]:
                                    if y not in path:yield from visit(path+(y,))
                        for x,T in zip((-l,r),arms):
                            assert set(visit((x,)))=={abs(x)+2*u for u in T}
                        tested+=1
    print('physical nested approach checks',tested)
    for k in range(3,11):
        q=1<<k
        for A,U,e in product([1<<j for j in range(2,k+1)],[1<<j for j in range(2,k+2)],[1,2]):
            if A==4 and U==4:continue
            cap=q-6
            if A>=8:
                assert A>=q or 0<=q-A<=cap
            else:
                shift=e if U>=q else q-U+e
                assert 0<=shift<=cap and U-e+shift>=q
    print('shift threshold arithmetic OK')

if __name__=='__main__':
    residues()
    for g in [1,2,3,4,8,12,16]:
        run_grid(g,2*g,g)
    exceptions()
    nested()
    print("OK")
