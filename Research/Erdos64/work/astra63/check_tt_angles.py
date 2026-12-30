"""Finite local checks of X,R4,R5,R6 and adjacent triangle replacements."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,permutations,product

DATA={
 'T':('01 12 20','012'),
 'X':('01 12 23 34 40 25 56 60','13456'),
 'R4':('01 12 20 13 34 45 50 46 63','256'),
 'R5':('01 12 20 13 34 45 50 26 64','356'),
 'R6':('01 12 20 13 34 45 50 56 67 73','2467'),
}

def make(kind,offset=0):
    return [(int(a)+offset,int(b)+offset) for a,b in DATA[kind][0].split()]

def paths(edges,a,b):
    adj={}
    for x,y in edges:
        adj.setdefault(x,set()).add(y)
        adj.setdefault(y,set()).add(x)
    q=[(a,)]
    while q:
        p=q.pop()
        if p[-1]==b:yield p
        else:q.extend(p+(x,) for x in adj[p[-1]] if x not in p)

def menu(E,pair,other=None):
    if other is None:return {len(p) for p in paths(E,*pair)}
    return {len(p)+len(q) for p,q in product(paths(E,*pair),paths(E,*other))
            if set(p).isdisjoint(q)}

def plus(A,B):
    return {a+b for a in A for b in B}

def original():
    allturns={}
    for kind in DATA:
        E=make(kind)
        for pair in combinations(map(int,DATA[kind][1]),2):
            allturns[kind,pair]=menu(E,pair)
    A={('X',(3,4)),('X',(5,6)),('R6',(6,7))}
    D={('X',(3,6)),('X',(4,5)),('R6',(2,4))}
    ok=[]
    for x,y in combinations_with_replacement(allturns,2):
        if not plus(allturns[x],allturns[y])&{4,8,16}:
            ok.append((x,y))
            assert (x in A and y in D) or (x in D and y in A)
    assert len(ok)==len(A)*len(D)
    for k in DATA:
        for triple in combinations(map(int,DATA[k][1]),3):
            assert any((k,pair) not in A|D for pair in combinations(triple,2))
    count=0
    for (k,p),(l,q) in combinations(A|D,2):
        if k!=l or set(p)&set(q):continue
        choices=set()
        for x,y in permutations(q):
            choices |= menu(make(k),(p[0],x),(p[1],y))
        first=A if (k,p) in D else D
        second=A if (k,q) in D else D
        for s,t in product(first,second):
            assert 16 in plus(choices,plus(allturns[s],allturns[t]))
            count+=1
    print('double types',len(ok),'double-double cases',count)
    return allturns,A,D

def shifts(prices,k):
    return {p-2*k for p in prices}

def ordinary(allturns,A,D):
    stats=Counter()
    for (kind,pair),S in allturns.items():
        if kind=='T':
            assert S=={2,3}
            continue
        if (kind,pair) in A:
            assert {2,5,6}<=S
            continue
        for k in (2,3):
            J=shifts(S,k)
            C=(kind=='X' and pair in ((3,5),(4,6)))
            if (C and k==2) or ((kind,pair) in D and k==3):
                assert {-1,1}<=J and (-2 in J or 2 in J)
                stats['exception']+=1
            else:
                assert 0 in J and (-1 in J or 1 in J),(kind,pair,k,J)
                stats['normal']+=1
    E=make('X')
    assert 4 in menu(E,(3,4),(5,6))
    for p,q in (([3,4],[5,6]),([5,6],[3,4])):
        for v in q:
            S=shifts(menu(E,p,(1,v)),3)
            assert {-1,0}<=S,S
    J=shifts(menu(make('R6'),(6,7),(2,4)),3)
    assert {0,1}<=J
    assert {-2,1,2,3}<=shifts(allturns['R6',(6,7)],2)
    assert {-1,0,1}<=shifts(allturns['R6',(6,7)],3)
    print('ordinary visits',stats,'R6 simultaneous',sorted(J))

def bridges():
    stats=Counter()
    for k in ('X','R6'):
        side=(3,4) if k=='X' else (6,7)
        free=(1,5,6) if k=='X' else (2,4)
        for a,b in permutations(side):
            E=make('R6')+make(k,10)+[(2,10+a),(4,10+b)]
            for u,v in product([6,7],free):
                pair=(u,10+v)
                S=menu(E,pair)
                for j in (4,5,6):
                    J=shifts(S,j)
                    assert {0,-1,1}<=J,(k,a,u,v,j,J)
                    stats['single']+=1
                if k=='X' and v==1:
                    S=menu(E,pair,(15,16))
                    for j in (5,6):
                        J=shifts(S,j)
                        assert {0,-1,1}<=J,(k,a,u,v,j,J)
                        stats['two']+=1
    print('bridge turns',stats)

def pivot(allturns):
    A={2,5,6}
    N={0}
    count=0
    for r in range(1,21):
        N=plus(N,A)
        for (k,pair),S in allturns.items():
            if r==1:continue
            P=plus(S,N)
            if r==2 and k=='T':
                assert 16 in plus(plus(A,allturns['R6',(6,7)]),S)
            else:
                assert any(not p&(p-1) for p in P),(r,k,pair)
            if r>=6:
                low=2*r+6+min(S)
                high=6*r+max(S)
                assert high>=2*low-2
                assert set(range(low,high+1))<=P
            count+=1
    print('pivot checks',count)

def packets():
    bad=[{-1,1,2},{-2,-1,1},{-2,1,2,3}]
    good=[{0,1},{0,-1}]
    for n in (2,3):
        for block in product(bad,repeat=n):
            S={0}
            for A in block:S=plus(S,A)
            assert 0 in S
    for A in bad[:-1]:
        for B in good:assert 0 in plus(A,B)
    for A,B in product(good,repeat=2):
        assert 0 in plus(plus(bad[-1],A),B)
    print('all exception packets passed')

if __name__=='__main__':
    m,a,d=original()
    ordinary(m,a,d)
    bridges()
    pivot(m)
    packets()
