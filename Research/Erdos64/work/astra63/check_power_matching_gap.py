"""Order, cap and arithmetic controls for the near-reserve matching proofs."""
from itertools import combinations, permutations, product


def power(n):
    return n>0 and (n & (n-1))==0


def atoms(n):
    passed=0
    for p in permutations(range(n)):
        inv=[(i,j,p[i]-p[j]) for i,j in combinations(range(n),2) if p[i]>p[j]]
        if any(j-i>3 or d>3 or j-i+d not in (3,5,6) for i,j,d in inv):
            continue
        occ=sorted({i for i,j,d in inv}|{j for i,j,d in inv})
        for tags in product((1,2,4),repeat=len(occ)):
            a=dict(zip(occ,tags))
            if any(j-i+d != a[i]+a[j] for i,j,d in inv):
                continue
            if any(power(j-i+abs(p[j]-p[i])+a[i]+a[j]) for i,j in combinations(occ,2)):
                continue
            k=0
            while k<n:
                if p[k]==k:
                    k+=1
                    continue
                z=tuple(t-k for t in p[k:k+3])
                assert z in [(1,2,0),(2,0,1)]
                costs=tuple(a[i] for i in range(k,k+3))
                assert costs==((2,2,1) if z==(1,2,0) else (1,2,2))
                k+=3
            passed+=1
    return passed


def caps():
    for flip in [False,True]:
        adj=[{} for _ in range(6)]
        def add(a,b,w):
            adj[a][b]=adj[b][a]=w
        for k in [0,1,3,4]:
            add(k,k+1,1)
        for k,p in enumerate([1,2,0]):
            add(p if flip else k,3+(k if flip else p),2 if k<2 else 1)

        def paths(a,b,visited):
            if a==b:
                return {0}
            return {w+t for j,w in adj[a].items() if j not in visited
                    for t in paths(j,b,visited|{j})}
        for k in [0,2]:
            assert {3,5,7}<=paths(k,k+3,{k})
    for m in range(3,8):
        assert any(power(2*m+j) for j in range(2,12,2))
    for m in range(8,301):
        best={False:0}
        for j in range(3,m):
            ok=all(not power(2*d+e) for d in (j,m-j+2) for e in (0,2,4))
            best={use:max(v+int(use) for prev,v in best.items() if not (prev and use))
                  for use in ([False,True] if ok else [False])}
        even=m-3-max(best.values())
        assert 2*even>=m and ((2*even==m)==(m==8))
    print("two triple orientations, gap counts through 300")


def ruler():
    def value(v):
        assert v!=0
        return v & -v
    tested=0
    for a,b in permutations(range(11),2):
        A,B=1<<a,1<<b
        for n in range(1001,1200,2):
            x=A*n
            if b<a:
                ds=[B]
            elif b==a+1:
                h=max(value(n-1),value(n+1))
                ds=[A*(h-1),A*(3*h-1)]
            else:
                ds=[B//2-A]
            def witness(d):
                return any(x+e!=0 and power(2*d+B+value(x+e)) for e in (d,-d))
            assert value(x)==A
            assert any(witness(d) for d in ds)
            tested+=1
    print("second-power exclusions",tested)


if __name__=="__main__":
    assert __debug__
    print("passing labeled inversion patterns by order",
          [atoms(n) for n in range(1,9)])
    caps()
    ruler()
