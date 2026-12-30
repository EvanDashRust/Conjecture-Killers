"""Smallest density failures, exact cycle checks and optional geng replay.

Standard library only. Run python -B check_density_failure.py.
Optionally append a directory with set4.g6 through set17.g6 generated
using dense_enumerate.c and the commands in density_failure.md.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys


def graph(n,E):
    G = [set() for _ in range(n)]
    for u,v in E:
        assert u!=v and v not in G[u]
        G[u].add(v)
        G[v].add(u)
    return G


def cycles(G):
    def visit(P):
        for j in G[P[-1]]:
            if j == P[0] and len(P)>=3 and P[1]<P[-1]:
                yield P
            elif j>P[0] and j not in P:
                yield from visit(P+[j])
    return (P for i in range(len(G)) for P in visit([i]))


def count(G):
    cnt = Counter(len(P) for P in cycles(G))
    assert all(s & (s-1) for s in cnt)
    return dict(sorted(cnt.items()))


def small(h):
    # a,b,c,z,x,y,w,t correspond to 0..7.
    return graph(8,[(0,1),(1,2),(0,2),(3,4),(4,0),(3,5),(5,1),
                    (3,6),(6,2),(6,7),(h,7)])


def shape(G):
    """Check for the triangle, three two-edge spokes and one augmented lead."""
    for a in range(len(G)):
        for b,c in combinations(G[a],2):
            if not a<min(b,c) or c not in G[b]:continue
            for z in range(len(G)):
                if z in {a,b,c}:continue
                base={a,b,c,z}
                S=[(G[v] & G[z])-base for v in (a,b,c)]
                if any(not V for V in S):continue
                assert all(len(V)==1 for V in S)  # C4-free
                W=[next(iter(V)) for V in S]
                if len(set(W))!=3:continue
                rest=base | set(W)
                for c1,w in zip((a,b,c),W):
                    if (G[w] & G[z])-rest:return 'z'
                    if (G[w] & G[c1])-rest:return 'c'
    return None


def suppressed(n):
    m=(3*n-2)//2
    for k in range(1,n-1):
        q=n-k
        P=list(combinations(range(k),2))
        r=m-2*q
        if not 0<=r<=len(P):continue
        for E in combinations(P,r):
            U=graph(k,E)
            if any(len(U[v]&U[w])>1 for v,w in P):continue
            D=[e for e in P if not U[e[0]]&U[e[1]]]
            for S in combinations(D,q):
                deg=list(map(len,U))
                for i,j in S:
                    deg[i]+=1
                    deg[j]+=1
                if min(deg)<3:continue
                G=graph(n,list(E)+[(v,k+i) for i,p in enumerate(S) for v in p])
                if any(len(C) in (4,8) for C in cycles(G)):continue
                yield G


def three_hubs(all_direct=False):
    E=[(0,1),(1,2)]
    if all_direct:E.append((0,2))
    for i in range(3):
        j=(i+1)%3
        a,b,c,x,y=range(3+5*i,8+5*i)
        E.extend([(a,b),(b,c),(c,a),(i,x),(x,a),(i,y),(y,b),(c,j)])
    return graph(18,E)


def bouquet(k):
    E=[]
    for i in range(k):
        p,q,r,s,a,b,c=range(2+7*i,9+7*i)
        E.extend([(0,q),(q,p),(p,1),(p,a),(a,b),(a,c),(b,c),
                  (1,r),(r,b),(1,s),(s,c)])
    return graph(2+7*k,E)


def contribution_rows():
    G=bouquet(1)
    E=[{i,j} for i in range(9) for j in G[i] if i<j]
    rows=[]
    for T in (set(),{0},{1},{0,1}):
        rows.append([max(2*sum(e<=T|set(S) for e in E)-3*k
                         for S in combinations(range(2,9),k)) for k in range(8)])
    assert all(max(L[1:])<=-3 for L in rows[:1])
    assert all(max(L)<=0 for L in rows[1:3])
    assert max(rows[3][:-1])==0 and rows[3][-1]==1
    return rows


def connected_minus_each(G):
    for i in range(len(G)):
        seen={i}
        todo=[int(i==0)]
        while todo:
            w=todo.pop()
            if w in seen:continue
            seen.add(w)
            todo.extend(G[w]-seen)
        assert len(seen)==len(G)


def surplus(G):
    T={v for v in range(len(G)) if any(G[v]&G[u] for u in G[v])}
    unrestricted=sum(map(len,G))-3*(len(G)-1)
    return unrestricted,unrestricted-sum(max(0,len(G[i])-3) for i in T)


def proper(G):
    # Enumerate every nonempty proper induced subgraph by splitting at max vertex.
    n=len(G)
    bits=[sum(1<<u for u in S) for S in G]
    m=[0]*(1<<n)
    for v in range(1,(1<<n)-1):
        rest=v&(v-1)
        i=(v^rest).bit_length()-1
        m[v]=m[rest]+(bits[i]&rest).bit_count()
        if 2*m[v]>3*(v.bit_count()-1):return False
    return True


def readg6(s):
    n=ord(s[0])-63
    code=''.join(format(ord(c)-63,'06b') for c in s.strip()[1:])
    assert n<=31 and 0<=len(code)-n*(n-1)//2<6
    return graph(n,[(u,v) for v in range(n) for u in range(v)
                    if code[v*(v-1)//2+u]=='1'])


def replay(directory):
    print('Optional geng replay')
    print('n  total  without-8-example  max-adjusted-surplus  minimal-through-16')
    for n in range(4,18):
        A=[readg6(s) for s in (directory/('set%d.g6'%n)).read_text().splitlines()]
        for G in A:
            count(G)
            assert surplus(G)[0]>0>=surplus(G)[1]
        B=[G for G in A if not shape(G)]
        if n<=16:assert all(proper(G) for G in B)
        print(n,len(A),len(B),max((surplus(G)[1] for G in A),default='-'),
              len(B) if 8<n<=16 else len(A) if n==8 else '-')
        if n==16:
            assert len(B)==304
            C=[G for G in B if not any(len(G[v])>3 and len(G[w])>3
                                       for v in range(n) for w in G[v])]
            assert len(C)==112
            print('16  minimal examples with independent highs',len(C))


if __name__=='__main__':
    for n in range(2,9,2):
        A=list(suppressed(n))
        S=Counter(map(shape,A))
        assert set(S)==({'z','c'} if n==8 else set())
        print('n',n,'core-labelled possibilities',dict(sorted(S.items())))
    for h in (2,3):
        G=small(h)
        assert proper(G)
        print('eight',shape(G),'surplus (ordinary, adjusted)',surplus(G),'cycles',count(G))
    for direct in (False,True):
        G=three_hubs(direct)
        if not direct:assert proper(G)
        print('hubs',2+direct,'direct edges; surplus',surplus(G),'cycles',count(G))
    print('branch contribution rows',contribution_rows())
    for k in (4,6,9):
        G=bouquet(k)
        connected_minus_each(G)
        assert surplus(G)==(k-3,k-3)
        print('bouquet',k,'order',len(G),'surplus',surplus(G),'cycles',count(G))
    if len(sys.argv)>1:replay(Path(sys.argv[1]))
