"""Finite checks for sharp 2-factor barriers. Python 3.10+, assertions on.
All group computations are tiny modular matrix products and local walks.
The large-order existence argument in the note is independent of the checks.
"""
from collections import Counter
from itertools import combinations, product
from math import isqrt


def power2(x):
    return x >= 4 and x & (x-1) == 0


def skeleton():
    h = 10
    ends = tuple(combinations(range(4),2))
    edges = [(u,v) for u,ij in enumerate(ends,4) for v in (*ij,h)]
    star = {h}
    poles = set(range(4))
    t = set(range(4,10))
    assert len(edges) == 18
    assert 2*len(star) - 2*len(t) + 2*len(t) - len(poles) == -2
    small = []
    for mask in range(1,1 << h):
        cut = sum(((mask>>u) ^ (mask>>v)) & 1 for u,v in edges)
        assert cut >= 3
        if cut == 3:
            assert mask.bit_count() == 1
            small.append(mask)
    for kill in combinations(range(11),2):
        live = set(range(11))-set(kill)
        reached = {min(live)}
        while True:
            more = {x for e in edges if reached.intersection(e) for x in e}
            if not more.intersection(live)-reached:
                break
            reached.update(more.intersection(live))
        assert live == reached
    # At each pole a factor can use zero or two crossing edges.
    ans = 0
    for contacts in combinations(t,2):
        # At T with a star edge choose one of its two pole incidences.
        for choice in product((0,1),repeat=2):
            omitted = {u:ends[u-4][d] for u,d in zip(contacts,choice)}
            counts = Counter(i for u,ij in enumerate(ends,4)
                             for i in ij if omitted.get(u) != i)
            assert sum(counts.values()) == 10
            assert any(counts[i] not in (0,2) for i in poles)
            ans += 1
    print("K4 barrier: eta -2, 55 vertex-pair deletions,",
          len(small),"trivial 3-cuts,",ans,"factor choices rejected")


def split_highs():
    cube = [e for e in combinations(range(8),2) if (e[0]^e[1]).bit_count()==1]
    for deg,base in [((5,4),list(product(range(3),range(3,6)))),((4,4,4),cube)]:
        s=len(deg)
        n=2*s+2
        t=3*s+3
        assert len(base)==sum(deg)==t
        assignment=[n+t+i for i,d in enumerate(deg) for _ in range(d)]
        edges=[(n+j,y) for j,x in enumerate(base) for y in (*x,assignment[j])]
        for removed in combinations(range(n+t+s),2):
            live=set(range(n+t+s))-set(removed)
            reached={min(live)}
            for _ in live:
                reached.update(v for e in edges if reached.intersection(e)
                               for v in e if v in live)
            assert live==reached
        assert 2*s-2*t+2*t-n == -2
        print("High degrees",deg,"eta -2, host order",n*150331+t+s)


# A fully specified 601331-site example, represented by three matrices.
p = 67
I = (1,0,0,1)
g = (0,1,66,63)
b = (0,2,33,0)


def mul(x,y):
    a,c,d,e = x
    r,s,t,u = y
    z = ((a*r+c*t)%p,(a*s+c*u)%p,(d*r+e*t)%p,(d*s+e*u)%p)
    # Choose the sign by the first nonzero entry.
    if (z[0] or z[1]) > p//2:
        return tuple((-n)%p for n in z)
    return z


def pw(x,n):
    z = I
    for _ in range(n):
        z = mul(z,x)
    return z


A = pw(g,16)
ALPHABET = dict(a=g,A=A,b=b)


def walk(x,word):
    vertices = [x]
    for c in word:
        x = mul(x,ALPHABET[c])
        vertices.append(x)
    return vertices


def cayley():
    assert all((x[0]*x[3]-x[1]*x[2])%p == 1 for x in ALPHABET.values())
    assert all(p%i for i in range(2,isqrt(p)+1))
    assert g != I and b != I and pw(g,17) == pw(b,2) == I
    assert walk(I,"abAbAAbAAbaaa")[-1] == (1,40,0,1)
    frontier = [(I,"")]
    used = {I}
    for r in range(1,10):
        nxt = []
        for x,word in frontier:
            for c,op in ALPHABET.items():
                if word[-1:]+c in ("aA","Aa","bb"):
                    continue
                w = word+c
                if w in ("a"*9,"A"*9):
                    continue
                y=mul(x,op)
                assert y not in used, (w,y)
                used.add(y)
                nxt.append((y,w))
        frontier = nxt
    assert len(used) == 1+3*(2**9-1)-2
    order = p*(p*p-1)//2
    cycle = {pw(g,i) for i in range(17)}
    exposed = [mul(pw(g,i),b) for i in range(17)]
    assert len({min(mul(v,c) for c in cycle) for v in exposed}) == 17
    q = order-17
    print("Projective group",order,"short words",len(used),
          "pole order",q,"host order",4*q+7)
    words = {
        (0,1):["aaaaaaaaaababAAAbAbAAbaaaabA",
               "aaaaaaaaaaaabAbAAAbabAAbabAAA",
               "aaaaaaaaaaaaaaabaaaabAbAAbaaaa",
               "aaaaaaaaaaaaaabaabAAAbAbAbaaabA",
               "aaaaaaaaaaaaaababaabababAbaaabAA"],
        (0,2):["aaaaaaaaaaabAbAbabAAbababaaa",
               "aaaaaaaaaaaaaabAAAbAAbAAAbAAA",
               "aaaaaaaaaaaaabababAbabAAAAbaba",
               "aaaaaaaaaaaaaaaabaaaabAAbAbaaaa",
               "aaaaaaaaaaaaaababaaaaaaaabaaaabA"]
    }
    words[1,2]=words[0,1]
    for (i,j),routes in words.items():
        for d,w in enumerate(routes,28):
            path=walk(exposed[i],w)
            assert len(set(path)) == len(path) == d+1 and path[-1] == exposed[j]
            assert not cycle.intersection(path)
            assert not set(exposed).intersection(path[1:-1])
        print("Physical port paths",(i,j),[len(w) for w in routes])
    assert power2(28+4)


# The auxiliary high-girth completion need not be built. Check the entire
# physical seed for the smallest scale of one parameter instance.
def seed(B,D):
    K = B+20
    d = D//2
    graph=[]
    def fresh():
        graph.append(set())
        return len(graph)-1
    def edge(x,y):
        assert x != y and x not in graph[y]
        graph[x].add(y)
        graph[y].add(x)
    def chain(x,y,n,ears=0):
        seq = [x]+[fresh() for _ in range(n-1)]+[y]
        for u,v in zip(seq,seq[1:]):
            edge(u,v)
        for r in range(ears):
            t = fresh()
            edge(seq[3*r+2],t)
            edge(seq[3*r+3],t)
        return set(range(n,n+ears+1))
    apex,central = fresh(),fresh()
    for i in range(3):
        x,z,u,v = fresh(),fresh(),fresh(),fresh()
        edge(apex,x)
        edge(z,central)
        neg = chain(x,z,d-K-1)
        chain(x,u,K)
        chain(v,z,K)
        lo = chain(u,v,d-K-4,3)
        hi = chain(u,v,d-K-B-7,B)
        prices = {l+1 for l in neg} | {l+2*K+1 for l in lo|hi}
        assert prices == arm(B,D)
        assert all(not power2(l+r) for l,r in product(lo,hi))
        assert all(not power2(l+r+2*K) for l,r in product(neg,lo|hi))
    cubic = {v for v,nbr in enumerate(graph) if len(nbr)==3}
    assert len(cubic) == 32+6*B
    assert all(len(nbr) in (2,3) for nbr in graph)
    seen=set()
    # The cubic vertices alone induce a forest.
    def visit(v,prev):
        assert v not in seen
        seen.add(v)
        for u in graph[v]&cubic:
            if u != prev:
                visit(u,v)
    for v in cubic:
        if v not in seen:
            visit(v,None)
    print("Explicit seed with apex",len(graph),"vertices,",len(cubic),"cubic")


def arm(B,D):
    d = D//2
    K = B+20
    return {d-K}|{d+K-j for j in (*range(4),*range(6,B+7))}


def add(left,right):
    return {x+y for x in left for y in right}


def controlled():
    B = 8
    powers = [4096*4**i for i in range(4)]
    seed(B,powers[0])
    menus=[]
    for D in powers:
        w=arm(B,D)
        p=add(w,w)
        assert all(D-j in p for j in (*range(4),*range(6,B+7)))
        assert D-4 not in p
        assert all(D-6-l in p for l in range(B))
        menus.append(p)
    totals={0:set(),1:set()}
    for k in range(1,5):
        for sub in combinations(menus,k):
            val={0}
            for w in sub:
                val=add(val,w)
            for hub in ([1] if k<3 else [0,1]):
                z={a+2*k+2*hub for a in val}
                assert not any(map(power2,z))
                totals[hub].update(z)
    print("Bounded exchanges through",B,"sites with scales",powers)
    print("Distinct low crossing lengths without/with center",
          tuple(map(len,totals.values())),"no powers")


if __name__ == "__main__":
    assert __debug__
    skeleton()
    cayley()
    split_highs()
    controlled()
