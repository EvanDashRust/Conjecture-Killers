"""Small independent exact controls for the forest-label refinement.
Standard library only. No repository imports. Python 3.10+.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations


def bits(mask):
    while mask:
        a=mask & -mask
        yield a.bit_length()-1
        mask ^= a


def graph(n, edges):
    G=[0]*n
    for a,b in edges:
        assert a != b and not (G[a]>>b)&1
        G[a] |= 1<<b
        G[b] |= 1<<a
    return tuple(G)


def component(G,start,allowed):
    seen=todo=1<<start
    while todo:
        v=todo & -todo
        todo ^= v
        more=G[v.bit_length()-1] & allowed & ~seen
        seen |= more
        todo |= more
    return seen


def components(G,allowed):
    while allowed:
        x=(allowed & -allowed).bit_length()-1
        part=component(G,x,allowed)
        yield part
        allowed ^= part


def canonical(G):
    def code(u,parent):
        return "("+"".join(sorted(code(v,u) for v in bits(G[u]) if v!=parent))+")"
    return min(code(i,-1) for i in range(len(G)))


def trees(max_order):
    T=[(0,)]
    for n in range(1,max_order+1):
        assert len(T)==(1,1,1,2,3,6,11,23,47,106)[n-1]
        yield from T
        more={}
        for G in T:
            for i in range(n):
                H=list(G)+[1<<i]
                H[i]|=1<<n
                more[canonical(H)]=tuple(H)
        T=list(more.values())


def path(G,i,j):
    todo=[(i,[i])]
    for v,seq in todo:
        if v==j:
            return seq
        for w in bits(G[v]):
            if w not in seq:
                todo.append((w,seq+[w]))
    return []


def match_number(n, pairs):
    G=graph(n,pairs)
    @lru_cache(None)
    def best(S):
        if not S:
            return 0
        i=(S & -S).bit_length()-1
        rest=S^(1<<i)
        return max([best(rest)]+[1+best(rest^(1<<j)) for j in bits(G[i] & rest)])
    return best((1<<n)-1)


def predicted(T):
    n=len(T)
    @lru_cache(None)
    def msg(x,y):
        return int(not any(msg(y,z) for z in bits(T[y]) if z!=x))
    m=[sum(msg(x,y) for y in bits(T[x])) for x in range(n)]
    parts=[sum(1<<x for x in range(n) if m[x]==i) for i in range(3)]
    U0,U1,U2=parts
    bound=0
    for H in components(T,U1):
        assert H.bit_count()%2==0
        bound+=H.bit_count()//2-1
    Q=[]
    for x in bits(U2):
        a,b=(y for y in bits(T[x]) if msg(x,y))
        assert m[a]==m[b]==0
        Q.append((a,b))
    contracted=graph(n,Q)
    for H in components(contracted,U0):
        q=H.bit_count()
        assert sum(contracted[v].bit_count() for v in bits(H))==2*(q-1)
        if q>=3:
            bound+=q//2
    pairs=set()
    for i,j in combinations(range(n),2):
        P=path(T,i,j)
        if len(P)<4:
            continue
        if all(not msg(x,y) for x in P for y in bits(T[x]) if y not in P):
            pairs.add((i,j))
            if len(P)%2==0:
                assert all(m[x]==1 for x in P)
                assert all(msg(x,y)==msg(y,x)==int(a%2==0)
                           for a,(x,y) in enumerate(zip(P,P[1:])))
            else:
                assert all(m[x]==2*(a%2) for a,x in enumerate(P))
    return pairs,bound


def brute_candidates(T):
    n=len(T)
    pairs=set()
    for S in range(1,1<<n):
        A=0
        for x in bits(S):
            A ^= T[x]
        if A.bit_count()!=2 or A & ~S:
            continue
        i,j=bits(A)
        P=path(T,i,j)
        if len(P)<4 or any(not (S >> x)&1 for x in P):
            continue
        E=sum((S & T[x]).bit_count() for x in bits(S))//2
        if E==len(P)-1:
            pairs.add((i,j))
    return pairs


def tree_tests():
    stats=Counter()
    for T in trees(10):
        n=len(T)
        pairs,bound=predicted(T)
        assert pairs==brute_candidates(T)
        matching=match_number(n, pairs)
        diameter=max([0]+[len(path(T,i,j))-1 for i,j in combinations(range(n),2)])
        assert matching<=bound
        if diameter<3:
            assert not bound
        else:
            assert bound<=n//2-1
        stats['trees']+=1
        stats['masks']+=(1<<n)-1
        stats['eligible_pairs']+=len(pairs)
        stats['strict_over_component_bound']+=matching<bound
    print("trees through order ten",dict(sorted(stats.items())))


def physical_cycles(G):
    out=Counter()
    for start in range(len(G)):
        stack=[(start,[start])]
        while stack:
            x,P=stack.pop()
            if len(P)>=3 and P[1]<x and (G[x]>>start)&1:
                out[len(P)]+=1
            for y in bits(G[x]):
                if y>start and y not in P:
                    stack.append((y,P+[y]))
    return out


def model(n,d,rows,expected):
    # The columns are 0..n-1. An outside row has its own two-edge path.
    N=n+len(rows)
    G=graph(N,[(x,x+1) for x in range(d)]
            +[(n+i,j) for i,E in enumerate(rows) for j in E])
    assert all(G[i].bit_count()==3 for i in range(n))
    assert all(G[i].bit_count()==2 for i in range(n,N))
    assert all(component(G, next(i for i in range(N) if i!=v),
                         ((1<<N)-1)^(1<<v)).bit_count()==N-1 for v in range(N))
    cycles=physical_cycles(G)
    assert all(length & (length-1) for length in cycles)
    V=0
    span={0}
    for col in G[:n]:
        V |= col
        span |= {s ^ col for s in span}
    assert len(span)==1<<n and all((1<<i) not in span for i in bits(V))
    repeats=[(i,j) for i,j in combinations(bits(V),2)
             if ((1<<i)|(1<<j)) in span]
    assert set(repeats)==set(expected)
    print("physical order",N,"column count",n,"path length",d,"repeats",repeats)
    print("  cycle counts",dict(sorted(cycles.items())))


def zero_coset():
    E=[(0,2),(2,3),(3,1),(0,4),(4,5),(5,1),(0,6),(6,7),(7,1),(2,4),(3,5)]
    G=graph(8,E)
    assert sorted(g.bit_count() for g in G)==[2,2]+[3]*6
    L=[]
    for mask in range(1<<len(E)):
        odd=0
        for i in bits(mask):
            a,b=E[i]
            odd ^= (1<<a)|(1<<b)
        if not odd and mask.bit_count()%2==0:
            L.append(mask)
    D=[0,63,455,504]
    assert set(D)<=set(L) and 63^455==504
    assert (63&455).bit_count()==3 and all(x.bit_count()==6 for x in D[1:])
    assert len(L)==8 and max(x.bit_count() for x in L)==8
    assert sum(all((x&y).bit_count()%2==0 for y in L) for x in L)==2
    print("rank-four zero-coset example", [x.bit_count() for x in L],
          "coset weight lists",[[x.bit_count() for x in D],[(x^1554).bit_count() for x in D]])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    tree_tests()
    model(4,3,[(0,1),(0,3),(2,3)],[(0,3)])
    model(10,8,[(0,8),(0,9),(1,9),(2,9),(3,6),(4,5),(7,8)],[(0,8)])
    model(10,9,[(0,4),(0,7),(1,8),(2,3),(5,9),(6,9)],[(2,7),(0,9)])
    zero_coset()
    print("PASS. Finite local tests only.")
