"""Physical internal paths, paired returns and linked switches. Python 3.10+."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import cache
assert __debug__

def graph(n,E):
    g=[set() for _ in range(n)]
    for x,y in E:
        assert y not in g[x] and x!=y
        g[x].add(y)
        g[y].add(x)
    return tuple(tuple(sorted(N)) for N in g)

@cache
def paths(g,s,t):
    def dfs(x,P):
        if x==t:
            yield P
        else:
            for y in g[x]:
                if y not in P:yield from dfs(y,P+(y,))
    return tuple(dfs(s,(s,)))

def menu(g,s,t):return {len(p)-1 for p in paths(g,s,t)}

def cycle_lengths(g):
    return {len(p) for x,N in enumerate(g) for y in N if x<y
            for p in paths(g,x,y) if len(p)>=3}

def pairings(A):
    for i,j,k,l in permutations(A):
        if i<j and k<l and i<k:yield ((i,j),(k,l))

def close(g,K):
    if len(K)==1:return menu(g,*K[0])
    (a,b),(c,d)=K
    return {len(p)+len(q)-2 for x,y in [(c,d),(d,c)]
            for p in paths(g,a,x) for q in paths(g,b,y) if set(p).isdisjoint(q)}

def profile(g,A):
    return {K:close(g,K) for K in [*((p,) for p in combinations(A,2)),*pairings(A)]}

# u,a,b,v,c,d
ab=graph(6,[(0,1),(0,2),(1,2),(0,3),(3,4),(3,5),(4,5)])
ports=(1,2,4,5)

def two_triangles():
    assert cycle_lengths(ab)=={3}
    Q=profile(ab,ports)
    for p,L in Q.items():print("joined",p,sorted(L))
    # Even witness from the exterior neighbor of a to v with the a seam deleted.
    # A permutation of crossing ports lists them in path order,
    # after adjoining the omitted seam to the beginning.
    ways=[]
    for j in (2,4,5):
        for p in paths(ab,j,3):
            J=((1,j),)
            r=len(p)-2 # L-1 plus the path j to v equals D
            if r not in Q[J]:ways.append((J,r))
    for j,k,l in permutations((2,4,5)):
        J=((1,j),tuple(sorted((k,l))))
        for p in paths(ab,j,k):
            for q in paths(ab,l,3):
                if not set(p).isdisjoint(q):continue
                r=len(p)+len(q)-3
                if r not in Q[J]:ways.append((J,r))
    assert set(ways)=={(((1,4),),0),(((1,4),),1),(((1,5),),0),(((1,5),),1)}
    print("even exterior to bridge endpoint",sorted(ways))

    # Check the numerical restrictions on two cross geodesics of length six.
    # Their first and last common levels are p,q. The common levels coincide
    # by the two lower bounds on uncrossed cross routes.
    assert [(i,j) for i,j in product(range(1,6),repeat=2) if
            i+6-j>=6 and j+6-i>=6]==[(i,i) for i in range(1,6)]
    levels=[(p,q) for p,q in combinations(range(1,6),2)
            if 2*p>=4 and 2*(6-q)>=4 and 2*p!=6 and 2*(6-q)!=6]
    assert levels==[(2,4)]
    print("first and last common depths",levels)

def extension():
    # For a single fresh return, (p,k,q) stands for an internal arm,
    # k = D minus return length, and the second internal arm.
    attempts=0
    for x,y in combinations(range(6),2):
        C=set(ab[x])&set(ab[y])
        for h in (0,1):
            if h and y in ab[x]:continue
            misses_center=False
            cells=set()
            for p in paths(ab,x,y):
                if len(p)-1+h==4 and (h or not C.intersection(p)):
                    misses_center|=not bool(C.intersection(p))
                    cells.add((p[1],p[-2]))
            for i,j in permutations(ports,2):
                for p,q in product(paths(ab,x,i),paths(ab,y,j)):
                    if not set(p).isdisjoint(q) or (not h and C.intersection(p+q)):continue
                    r=len(p)+len(q)-2+h
                    if r>=min(menu(ab,i,j)):continue
                    misses_center|=not bool(C.intersection(p+q))
                    cells.add((p[1] if x!=i else -1,q[1] if y!=j else -1))
            assert len({a for a,b in cells})>=(1 if not h and C else 2)
            assert len({b for a,b in cells})>=(1 if not h and C else 2)
            if C:assert misses_center
            attempts+=1
    print("internal pair tests with fresh returns",attempts)

    # Eligibility for the growing trees in petersen_ball.md.
    exceptional=[]
    for i,x,h,r in product(ports,range(6),(0,1),range(1,8)):
        if x==i and h and r==1:continue
        choices=set()
        misses_center=False
        for j in ports:
            if i==j:continue
            for p in paths(ab,x,j):
                if len(p)-1+h-r < min(menu(ab,i,j)):
                    choices.add(p[1] if x!=j else -1)
                    if i not in p:misses_center=True
        if r==1 and x in ab[i]:assert misses_center
        if len(choices)<2:
            exceptional.append((i,x,h,r))
            # Add the old path through the third corner, i, and the first child.
            assert r==1 and h and x in ab[i]
            z,=set(ab[x])&set(ab[i])
            assert z not in choices and len(choices)==1
    assert len(exceptional)==8
    print("tree cases needing the old length-three path",exceptional)
    assert 5+1-7<0

def poles():
    # A B U C D X Y Z, then P Q if present.
    E=[(0,1),(1,2),(2,3),(2,4),(3,6),(4,7),(5,6),(6,7),(7,5),(0,5)]
    for n,L,T,shifts in [
            (8,E,(0,1,3,4),[(1,5),(0,2)]),
            (10,E+[(3,8),(8,9),(9,4)],(0,1,8,9),[(1,5)])]:
        g=graph(n,L)
        assert tuple(i for i,N in enumerate(g) if len(N)==2)==T
        assert all(len(N)==3 for i,N in enumerate(g) if i not in T)
        assert not cycle_lengths(g)&{4,8}
        print("sites",n,"cycle lengths",sorted(cycle_lengths(g)),"ports",T)
        for x,y in combinations(T,2):
            assert y in g[x] or menu(g,x,y)&{3,7}
        for K,M in profile(g,T).items():
            columns=[sorted(M)]
            for i,j in shifts:
                new=tuple(tuple(j if x==i else x for x in p) for p in K)
                V=close(g,new)
                columns.append(sorted(V))
                loss=({i+2} if n==8 and i==1 and K in [((1,3),),((1,4),)] else
                      {1} if n==8 and i==0 and K in [((0,3),),((0,4),)] else set())
                assert V-M==loss
                if n==10:assert V==M
            print("matching",K,*columns)
if __name__=='__main__':
    two_triangles()
    extension()
    poles()
    print("OK")
