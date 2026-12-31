"""Small geometric checks for many_distant_choices and repeated_receiver_degree.

All jumps have two private interior chains to their actual vertex. Only one
transit is chosen per record in a route. No asymptotic density is tested.
"""
from collections import Counter
from random import Random
from itertools import product

rng = Random(6458)
tests = Counter()

def order(side,k):
    # X and Y both directed to the near end of the real reserve.
    def X(i):return ("X",i)
    def Y(i):return ("Y",i)
    v=2*k+6
    A=[X(i) for i in range(4*k+2*v+12)]
    B=[Y(i) for i in range(2*v+10)]
    L=A+B[::-1]
    start=v+4
    stop=start+4*k-1
    if side<0:
        labs=A[1:v+1]
        prefix=A[:2]+[A[start-1]]
        suffix=A[stop+1:]+B[::-1]
        free=labs[1:]
    elif side>0:
        labs=A[stop+2:stop+2+v]
        prefix=A[:start]
        suffix=[A[stop+1]]+A[A.index(labs[-1]):]+B[::-1]
        free=labs[:-1]
    else:
        labs=B[2:2+v]
        prefix=A[:start]
        suffix=([A[stop+1]]+B[1+v:]+A[stop+2:][::-1]+B[:3][::-1])
        free=labs[1:-1]
    assert len(free)>=2*k
    rng.shuffle(free)
    assert set(free).isdisjoint(prefix+suffix)
    for choices in product(range(3),repeat=k):
        path=prefix[:]
        for i,ch in enumerate(choices):
            a,x,b,z=A[start+4*i:start+4*i+4]
            u,w=free[2*i:2*i+2]
            if ch==0: part=[a,x,b,z]
            if ch==1: part=[a,x,w,z]
            if ch==2: part=[a,u,b,x,w,z]
            path+=part
        path+=suffix
        assert path[0]==L[0] and path[-1]==L[-1]
        assert len(set(path))==len(path)
        assert abs(path.index(A[-1])-path.index(B[-1]))==1
        # All edges not held on a rail or at g are private transits.
        used=set()
        for a,b in zip(path,path[1:]):
            if abs(L.index(a)-L.index(b))==1:
                continue
            assert (a in labs) != (b in labs)
            station=b if a in labs else a
            assert station not in used
            used.add(station)
        tests["layouts "+str(side)] += 1

for k in range(1,7):
    for side in (-1,0,1):
        for _ in range(3):
            order(side,k)

for _ in range(3000):
    m=rng.randint(2,24)
    d=[rng.randrange(100) for i in range(m)]
    d.sort(reverse=True)
    b=sorted(rng.randrange(80) for i in range(m))
    for j in range(m):
        if d[j]>b[j]:
            assert all(d[i]>b[i] for i in range(j+1))
    tests["nested threshold tests"]+=1
    # Verify the normalized energy increment on equal-size classes.
    J=rng.randrange(2,9)
    cells=[[0]*J for i in range(m)]
    for a in cells:
        for i in range(50):
            if rng.randrange(2):a[rng.randrange(J)]+=1
    sums=list(map(sum, zip(*cells)))
    child=sum(v*v for row in cells for v in row)
    parent=sum(v*v for v in sums)
    diff=sum((m*v-s)**2 for row in cells for v,s in zip(row,sums))
    assert m*(m*child-parent)==diff>=0
    tests["density refinements"]+=1

for name in sorted(tests):
    print(name,tests[name])
