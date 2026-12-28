"""Finite tests for chord_rank.md. Standard Python 3.10+."""
from collections import Counter
from itertools import combinations, product


def A(G,x,y):
    assert x!=y and y not in G[x]
    G[x].add(y)
    G[y].add(x)


def petersen():
    G=[set() for _ in range(10)]
    for i in range(5):
        A(G,i,(i+1)%5)
        A(G,i,i+5)
        A(G,i+5,5+(i+2)%5)
    return G


def inflate(G,r):
    # Replace a site by a 3-cycle.
    H=G+[set(),set()]
    v,w=len(H)-2,len(H)-1
    a,b,_=sorted(H[r])
    for x,y in [(a,v),(b,w)]:
        H[x].remove(r)
        H[r].remove(x)
        A(H,x,y)
    for i,j in [(r,v),(r,w),(v,w)]:
        A(H,i,j)
    return H


def splice():
    L,R=petersen(),petersen()
    s,t=sorted(L[9]),sorted(R[9])
    H=[set(G[i])-{9} for G in [L] for i in range(9)]
    H+=[{9+j for j in R[i] if j!=9} for i in range(9)]
    for x,y in zip(s,t):
        A(H,x,9+y)
    return H


def cycles(G):
    for x in range(len(G)):
        def walk(v,W):
            if len(W)>2 and x in G[v] and W[1]<v:
                yield W
            for w in sorted(G[v]):
                if w>x and w not in W:
                    yield from walk(w,W+(w,))
        yield from walk(x,(x,))


def connected(G,X):
    while X:
        s=min(X)
        todo=[s]
        X=X-{s}
        for a in todo:
            for b in G[a]&X:
                X.remove(b)
                todo.append(b)
        yield set(todo)


def prices(G,S,x,y):
    def walk(a,W):
        if y in G[a] and len(W)>1:
            yield len(W)
        for b in S&G[a]-set(W):
            yield from walk(b,W+(b,))
    return tuple(sorted(set(walk(x,(x,)))))


def vect_rank(vectors):
    rows={}
    for x in vectors:
        while x:
            j=x.bit_length()
            if j not in rows:
                rows[j]=x
                break
            x^=rows[j]
    return len(rows)


def quotient(c,Z,tokens):
    # One edge per token. Endpoints with the same count of preceding
    # protected sites lie in the same gap, cyclically.
    label={i:sum(x<i for x in Z)%len(Z) for i in range(c)}
    return [((1<<label[a])^(1<<label[b]),w) for a,b,w in tokens]


def signed_cycle_rank(edges,cap):
    # The affordable even-set subspace equals the span of cheap circuits.
    states=[(0,0,0)]
    for j,(col,cost) in enumerate(edges):
        states.extend([(x^col,w+cost,F|1<<j) for x,w,F in states if w+cost<=cap])
    return vect_rank(F for x,w,F in states if not x)


def check(G,C,count):
    c=len(C)
    pos={x:i for i,x in enumerate(C)}
    U=list(connected(G,set(range(len(G)))-set(C)))
    feet=[tuple(sorted(pos[v] for u in W for v in G[u] if v in pos)) for W in U]
    assert all(len(A)>=2 for A in feet)
    full={(i,j):prices(G,W,C[i],C[j]) for W,F in zip(U,feet) for i,j in combinations(F,2)}
    for (i,j),P in full.items():
        assert max(P)<=min(j-i,c-j+i)
    chords=[(i,j,0) for i,j in combinations(range(c),2)
            if j-i not in (1,c-1) and C[j] in G[C[i]]]
    for T0 in product(*(A for A in feet if len(A)%2)):
        T=set(T0)
        B=set().union(*feet)-T
        assert B
        independent=all((x+1)%c not in T for x in T)
        usable={(i,j):max(P) for (i,j),P in full.items() if i in B and j in B}
        for mask in range(1<<len(chords)):
            kept=[e for i,e in enumerate(chords) if mask>>i&1]
            rem=len(chords)-len(kept)
            must=B|{x for x,y,_ in kept}|{y for x,y,_ in kept}
            mu=len(T)+2*rem
            aux=[{(i-1)%c,(i+1)%c} for i in range(c)]+[set() for _ in U]
            for x,y,_ in kept:
                A(aux,x,y)
            for u,F in enumerate(feet,c):
                for v in set(F)-T:
                    A(aux,u,v)
            checks=Counter()
            allcount=outside=pure=0
            for L in cycles(aux):
                if not must<=set(L):
                    continue
                allcount+=1
                arcs={tuple(sorted((a,b))) for a,b in zip(L,L[1:]+L[:1])}
                for a,b in arcs:
                    if a<c and b<c and b-a in (1,c-1):
                        checks[(a,b)]+=1
                visits=[]
                for a,v,b in zip(L[-1:]+L[:-1],L,L[1:]+L[:1]):
                    if v>=c:
                        visits.append(usable[tuple(sorted((a,b)))])
                if not visits:
                    pure+=1
                    continue
                outside+=1
                assert sum(x-1 for x in visits)<=mu
                if independent:
                    u=sum((a,b) in arcs for a,b,t in kept)
                    assert sum(x-2 for x in visits)<=4*rem+u
            assert len(checks)==c and all(v%2==0 for v in checks.values())
            beta=len(kept)-vect_rank(x for x,y in quotient(c,B,kept))
            if beta<=1:
                assert pure<=2 and outside
                count['forced outside']+=1
            short=[(i,j,m-1) for (i,j),m in usable.items() if m-1<=mu]
            Z=B-{v for i,j,_ in short for v in (i,j)}
            if Z:
                assert allcount%2==0 and allcount>=4
                assert signed_cycle_rank(quotient(c,Z,kept+short),mu)>=2
                count['protected']+=1
            count['tests']+=1
            count['alternatives']+=allcount-1
            count['independent']+=independent


def main():
    for G in [petersen(),inflate(petersen(),0),inflate(inflate(petersen(),0),6),splice()]:
        assert all(len(A)==3 for A in G)
        assert all(len(list(connected(G,set(range(len(G)))-{i})))==1 for i in range(len(G)))
        L=list(cycles(G))
        c=max(map(len,L))
        assert c<len(G)
        count=Counter()
        sample=sorted(Z for Z in L if len(Z)==c)[:12]
        for C in sample:
            check(G,C,count)
        print('vertices',len(G),'circumference',c,'sample',len(sample),dict(sorted(count.items())))
    print('PASS. Tests concern longestness and incidence parity, and allow dyadics.')


if __name__=='__main__':
    assert __debug__
    main()
