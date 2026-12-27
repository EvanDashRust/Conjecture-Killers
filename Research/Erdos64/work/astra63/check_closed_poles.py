"""Local compatibility at a cubic least one-defect obstruction, Python 3.10+.
No external input. The labels H7 and F15 match check_uniform_price.py.
"""
from itertools import combinations,permutations,product
from functools import cache
assert __debug__

H=[(1,3),(3,4),(4,2),(5,1),(2,6),(3,5),(5,0),(0,6),(6,4)]
F=H+[(x+7,y+7) for x,y in H]+[(1,8),(2,14),(9,14)]
A=[(0,5),(0,6),(1,4),(1,6),(2,3),(2,6),(3,4),(3,5),(4,5)]

def dyadic(k):return k>=4 and not k&(k-1)
def pole(n,E):
    g=[set() for _ in range(n)]
    for x,y in E:
        assert x!=y and y not in g[x]
        g[x].add(y)
        g[y].add(x)
    T=tuple(x for x in range(n) if len(g[x])==2)
    assert len(T)==3 and all(len(g[x])==3 for x in range(n) if x not in T)
    return tuple(tuple(sorted(a)) for a in g),T

def canonical_mask(n,E):
    # Used only at order seven. Degree blocks are fixed.
    g,T=pole(n,E)
    U=sorted(set(range(n))-set(T))
    return min(sum(1<<j for j,(x,y) in enumerate(combinations(p+q,2)) if y in g[x])
               for p,q in product(permutations(T),permutations(U)))

def inspect(n,E):
    g,T=pole(n,E)
    @cache
    def routes(s,t):
        def dfs(x,Q):
            if x==t:
                yield Q
                return
            for y in g[x]:
                if y not in Q:yield from dfs(y,Q+(y,))
        return tuple(dfs(s,(s,)))
    @cache
    def menu(s,t):return set(len(P)-1 for P in routes(s,t))
    # Every internal cycle opens at any of its edges.
    assert not any(dyadic(len(P)) for x,y in E for P in routes(x,y))
    for a,b in combinations(T,2):
        M=menu(a,b)
        assert M==set(range(min(M),n))
    # One-crossing necessary condition, assuming distinct exterior neighbors.
    blocked=[]
    for i in T:
        for x in range(n):
            if x==i:continue
            missing=[j for j in T if i!=j and menu(x,j)-menu(i,j)]
            closer=[j for j in T if i!=j and min(menu(x,j))<min(menu(i,j))]
            assert missing==closer
            if not missing:blocked.append((i,x))
    print("sites",n,"ports",T,"interval minima",
          [min(menu(a,b)) for a,b in combinations(T,2)],"one-crossing exclusions",blocked)
    # Two-crossing screen. Every distinct choice of port arm is allowed
    # without assuming a path in the exterior realizes its target.
    failed={}
    for u,v in combinations(range(n),2):
        if v in g[u]:continue
        cells={(P[1],P[-2]) for P in routes(u,v) if dyadic(len(P))}
        internal=set(cells)
        for a,b in permutations(T,2):
            lo=min(menu(a,b))
            for P in routes(u,a):
                for Q in routes(v,b):
                    c=len(P)+len(Q)-2
                    if c+1>=lo:continue
                    if set(P).isdisjoint(Q):
                        assert c+1 not in menu(a,b)
                        cells.add((P[1] if len(P)>1 else 'out',Q[1] if len(Q)>1 else 'out'))
        if len({x for x,y in cells})<2 or len({y for x,y in cells})<2:
            failed[u,v]=sorted(cells)
            assert cells==internal
    print("odd incidence exclusions",failed)
    return blocked,failed,routes

def main():
    assert canonical_mask(7,H)==439472 and canonical_mask(7,A)==380208
    print("Mask 439472")
    B,R,paths=inspect(7,H)
    assert not B and R=={(5,6):[(3,4)]}
    print("internal 5 to 6",paths(5,6))
    for a,b in permutations(range(3),2):
        C=[len(P)+len(Q)-1 for P,Q in product(paths(5,a),paths(6,b)) if set(P).isdisjoint(Q)]
        M={len(P)-1 for P in paths(a,b)}
        assert set(C)<=M
        print("ports",a,b,"closing prices",sorted(set(C)),"menu",sorted(M))
    # Direct independent cycle check for the edit.
    edited=[e for e in H if e!=(3,5)]+[(5,6)]
    for E,expect in [(H,[]),(H+[(5,6)],[4]),(edited,[])]:
        cycles=[]
        for r in range(3,8):
            if not dyadic(r):continue
            for C in permutations(range(7),r):
                if C[0]!=min(C) or C[1]>C[-1]:continue
                if all((x,y) in E or (y,x) in E for x,y in zip(C,C[1:]+C[:1])):
                    cycles.append(r)
        assert cycles==expect
    for a,b in combinations(range(3),2):
        def walk(x,P):
            if x==b:yield len(P)-1
            else:
                for i,j in edited:
                    if x==i and j not in P:yield from walk(j,P+(j,))
                    elif x==j and i not in P:yield from walk(i,P+(i,))
        M=set(walk(a,(a,)))
        assert M <= {len(P)-1 for P in paths(a,b)}
        print("edited",a,b,sorted(M))
    print("Mask 380208")
    B,R,_=inspect(7,A)
    assert B==[(0,5),(1,4),(2,3)] and not R
    print("F15")
    B,R,_=inspect(15,F)
    assert not B and R=={(2,9):[(4,11)],(5,6):[(3,4)],(12,13):[(10,11)]}
    print("Triangle")
    B,R,_=inspect(3,[(0,1),(1,2),(2,0)])
    assert not B and not R
    print("OK")
if __name__=='__main__':main()
