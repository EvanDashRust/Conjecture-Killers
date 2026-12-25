"""Exact order tests on complete bin graphs with private tips."""
from itertools import combinations, permutations, product


def closes(orders, edges):
    # Filter the ordered lists; evenness and positivity required.
    active = set(tuple(sorted(e)) for e in edges)
    word=[]
    for x,order in enumerate(orders):
        part=[(min(x,y),max(x,y)) for y in order if (min(x,y),max(x,y)) in active]
        if len(part)%2: return False
        word.extend(part)
    if not word: return False
    assert len(word)==2*len(active)
    mate={}
    for i,e in enumerate(word):
        mate[e]=mate.get(e,0)+i # each occurs twice
    # Keep gaps 1-2,3-4,... and close last-0 for bookkeeping.
    j=0
    for k in range(1,len(active)+1):
        j=mate[word[j]]-j
        j=(j+(1 if j%2 else -1))%len(word)
        if j==0: return k==len(active)
    raise AssertionError


def triangles():
    for bits in product((0,1),repeat=3):
        rows=[((x+1)%3,(x+2)%3)[::(-1)**bits[x]] for x in range(3)]
        if closes(rows,combinations(range(3),2)):print("tour",bits)


def kgraph(n):
    V=range(n)
    E=list(combinations(V,2))
    by_top=[[] for _ in V]
    # choose all edges off vertex 0 then impose parity
    basis=[e for e in E if e[0]]
    for k in range(1,len(basis)+1):
        for U in combinations(basis,k):
            a=set()
            for e in U:a.symmetric_difference_update(e)
            U=U+tuple((0,v) for v in sorted(a))
            by_top[max(map(max,U))].append(U)
    for lst in by_top:lst.sort(key=len)
    passed=[];cnt=[0]*(n+1);example=None
    def test(rows):
        nonlocal example
        v=len(rows)
        cnt[v]+=1
        if v==n:
            if example==None:example=rows
            passed.append(rows)
            return
        for w in permutations(i for i in V if i!=v):
            r=rows+[w]
            if not any(closes(r,U) for U in by_top[v]):
                test(r)
    test([])
    print(n,cnt,example,flush=True)


    return set(map(tuple,passed))


def peel(rows,i):
    return tuple(tuple(x-int(x>i) for x in row if x!=i) for k,row in enumerate(rows) if k!=i)

def extend(passed):
    # Any solution restricts to one of the previously allowed orders at every deletion.
    n=len(next(iter(passed)))
    hits=set()
    front={r[:-1] for r in passed}
    for old in passed:
        for pos in product(range(n),repeat=n):
            q=tuple(q[:i]+(n,)+q[i:] for q,i in zip(old,pos))
            for j in range(n):
                p=peel(q,j)
                if p not in front:break
            else:
                for w in permutations(range(n)):
                    r=q+(w,)
                    if all(peel(r,k) in passed for k in range(n)):hits.add(r)
    print("extension candidates", len(hits))
    return hits
def direct(rows,C):
    # Traverse the circuit components via a graph independently of the filtered word.
    # Every bin retains the two end ports and the full exterior gap to the next.
    graph={}
    def link(a,b):
        graph.setdefault(a,[]).append(b)
        graph.setdefault(b,[]).append(a)
    n=len(rows)
    for i in range(n):
        j=(i+1)%n
        link((i,-2),(j,-1))
        active=True
        for a,b in zip((-1,)+rows[i], rows[i]+(-2,)):
            if active:link((i,a),(i,b))
            if (i,b) in C or (b,i) in C:active=not active
        assert active
    for i,j in C: link((i,j),(j,i))
    assert all(len(N)==2 for N in graph.values())
    seen={(0,-1)}; stack=list(seen)
    while stack:
        for u in graph[stack.pop()]:
            if u not in seen:stack.append(u);seen.add(u)
    return len(seen)==len(graph)


def check(rows):
    n=len(rows); basis=list(combinations(range(1,n),2)); count=0
    example=None
    for k in range(1,len(basis)+1):
        for U in combinations(basis,k):
            a=set()
            for e in U:a.symmetric_difference_update(e)
            C=U+tuple((0,v) for v in sorted(a))
            ok=closes(rows,C)
            assert ok==direct(rows,C)
            if ok:
                if count==0:example=C
                count+=1
    return count, example


if __name__=="__main__":
    triangles()
    for n in (3,4,5):
        passed=kgraph(n)
        for rows in sorted(passed):
            assert check(rows)[0]==0
    for rows in sorted(extend(passed)):
        count,example=check(rows)
        print(rows,count,example)
        assert count
