"""Finite controls for the ordered cover and pairing arguments. Python 3.10+."""
from collections import Counter
from itertools import combinations, product
assert __debug__


def replacement(n,chords):
    # On a circle of n marked contacts keep gaps 12,34,...,(n-1)0
    # in zero-based indexing, break gaps 01,23,... and add the chords.
    edges=list(chords)+[(i,(i+1)%n) for i in range(1,n,2)]
    g=[[] for _ in range(n)]
    for a,b in edges:
        g[a].append(b)
        g[b].append(a)
    assert all(len(a)==2 for a in g)
    Q=[0];S=set(Q)
    for x in Q:
        for y in g[x]:
            if y not in S:S.add(y);Q.append(y)
    return len(S)==n


def ordered_changes():
    assert replacement(4,[(0,2),(1,3)])
    assert not replacement(4,[(0,3),(1,2)])
    four=[(0,5),(1,4),(2,7),(3,6)]
    for j in range(0,8,2):
        assert replacement(8,[((a+j)%8,(b+j)%8) for a,b in four])
    # A shared middle source in two lists must have two predecessors
    # in the first and two successors in the second. They are distinct.
    runs=0
    for n in range(5,9):
        for L in product(range(4),repeat=n):
            A=[i for i,k in enumerate(L) if k&1]
            B=[i for i,k in enumerate(L) if k&2]
            for x in set(A[2:-2])&set(B[2:-2]):
                assert A[0]<A[1]<x<B[-2]<B[-1]
                runs+=1
    print("ordered changes and shared middle occurrences",runs)


def words(n):
    count=[0]*n
    def rec(w,m):
        if len(w)==3*n:
            yield tuple(w)
            return
        for j in range(min(m+1,n)):
            if count[j]<3:
                count[j]+=1;w.append(j)
                yield from rec(w,max(m,j+1))
                count[j]-=1;w.pop()
    yield from rec([],0)


def full_route(w):
    # Each active label has exactly two contacts. Contract its chord.
    # The internal retained intervals have orders (2,3),(4,5),...
    if not w:return True
    parent={x:x for x in w}
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for a,b in zip(w[1::2],w[2::2]):
        x,y=root(a),root(b)
        if x==y:return False
        parent[x]=y
    return True


def maximum(w,n):
    positions=[[i for i,c in enumerate(w) if c==x] for x in range(n)]
    for size in range(n,0,-1):
        for selected in combinations(range(n),size):
            for omit in product(range(3),repeat=size):
                out=[]
                for x,j in zip(selected,omit):
                    out.extend(p for i,p in enumerate(positions[x]) if i!=j)
                if full_route([w[p] for p in sorted(out)]):return size
    raise AssertionError


def joined_words():
    totals=Counter()
    # A perfect matching of the endpoints of used chords and the retained
    # rail must be a single component, as opposed to a path plus cycles.
    for n in range(1,5):
        hist=Counter()
        for w in words(n):
            k=maximum(w,n)
            hist[k]+=1
            E=list(zip(w[::2],w[1::2]))
            # Compute the entire even-set weight enumerator.
            states=Counter({(0,0):1})
            for x,y in E:
                change=(1<<x)^(1<<y)
                nxt=states.copy()
                for (s,r),m in states.items():nxt[s^change,r+1]+=m
                states=nxt
            z=sum(m for (s,r),m in states.items() if s==0)
            t=sum(m*r for (s,r),m in states.items() if s==0)
            assert 4*t>=n*z
            totals[n]+=z
        assert min(hist)>=(n+1)//2
        print("records",n,"ordered words",sum(hist.values()),"maximum traversal histogram",
              sorted(hist.items()),"even sets",totals[n])
    assert maximum((0,1,1,1,0,2,2,2,0),3)==2


def controls():
    # Seven-vertex subcubic tile used only in the upper-bound examples.
    E=[(1,3),(3,4),(4,2),(5,1),(2,6),(3,5),(5,0),(0,6),(6,4)]
    G=[set() for _ in range(7)]
    for x,y in E:G[x].add(y);G[y].add(x)
    def walk(x,y,P):
        if x==y:yield len(P)-1
        else:
            for v in G[x]:
                if v not in P:yield from walk(v,y,P+(v,))
    M=set(walk(0,1,(0,)))
    C={r+1 for x,y in E for r in walk(x,y,(x,)) if r>1}
    assert M==set(range(2,7)) and 4 not in C and 8 not in C
    for t in range(5,25):
        a,b=6*t+2,14*t+2
        assert 10*(b-2*a)>=b and any(a<=1<<j<=b for j in range(3,10))
        for h in range(7):
            k=2**(h+1)-1
            e=(4*k*b).bit_length()
            for j in range(3*k):
                P=1<<(e+3*j)
                assert 3*P+3*(P-(1<<e))//7+k*b<4*P
    print("tile transit and cycle prices",sorted(M),sorted(C))
    print("OK")


if __name__=='__main__':
    ordered_changes()
    joined_words()
    controls()
