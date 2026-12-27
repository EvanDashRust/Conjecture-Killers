"""Controls for physical_turn_limit.md. Python 3, no external dependencies."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from random import Random

cnt = Counter()
rng = Random(64148)


def graph(n,edges):
    g=[set() for _ in range(n)]
    for u,v in edges:
        assert u != v and u not in g[v]
        g[u].add(v)
        g[v].add(u)
    return g


def block(g):
    if min(map(len,g))<2:
        return False
    for x in range(len(g)):
        todo=[(x+1)%len(g)]
        seen={todo[0],x}
        while todo:
            u=todo.pop()
            for v in g[u]-seen:
                todo.append(v)
                seen.add(v)
        if len(seen)<len(g):
            return False
    return True


def prices(g,s,t):
    def go(u,seen):
        if u==t:
            yield len(seen)-1
            return
        for v in g[u]-seen:
            yield from go(v,seen|{v})
    return set(go(s,{s}))


def square(g):
    return any(len(a&b)>1 for a,b in combinations(g,2))


def bare_bound(g):
    assert block(g) and not square(g)
    b=sum(len(v)==2 for v in g)
    assert b>=4 and sum(map(len,g))//2<=4*b


for n in range(3,7):
    pairs=tuple(combinations(range(n),2))
    for m in range(n,len(pairs)+1):
        for edges in combinations(pairs,m):
            g=graph(n,edges)
            if not block(g) or square(g):
                continue
            cnt['small_blocks']+=1
            for i,j in pairs:
                if len(prices(g,i,j))==1:
                    cnt['small_equal_pairs']+=1
                    bare_bound(g)


# Nontrivial equal-length blocks, including nested series and parallel choices.
def equal_block(distance,lo,hi):
    edges=[]
    last=hi
    def new():
        nonlocal last
        last+=1
        return last
    def alternatives(s,t,d):
        for _ in range(rng.randint(2,3)):
            if d>=5 and rng.randrange(2):
                x,y=new(),new()
                edges.extend(((s,x),(y,t)))
                alternatives(x,y,d-2)
            else:
                u=s
                for _ in range(d-1):
                    w=new()
                    edges.append((u,w))
                    u=w
                edges.append((u,t))
    alternatives(lo,hi,distance)
    return edges,last


for _ in range(80):
    d=rng.randrange(3,10)
    e,n=equal_block(d,0,1)
    g=graph(n+1,e)
    bare_bound(g)
    assert prices(g,0,1)=={d}
    cnt['nested_blocks']+=1

for _ in range(120):
    e,n=equal_block(rng.randrange(3,7),0,1)
    for j in range(rng.randrange(2,8)):
        s=rng.randrange(n+1)
        if rng.randrange(2):
            n+=1
            e.append((s,n))
            s=n
        f,n=equal_block(rng.randrange(3,7),s,n+1)
        e.extend(f)
    g=graph(n+1,e)
    M=sum(len(v)<3 for v in g)
    assert len(e)<=12*M
    cnt['block_forests']+=1


def cycles(n,edges):
    """Each cycle appears once as an ordered list of oriented edge visits."""
    g=graph(n,edges)
    ix={tuple(sorted(e)):i for i,e in enumerate(edges)}
    def step(s,P):
        u=P[-1]
        for v in g[u]:
            if v==s and len(P)>=3 and P[1]<P[-1]:
                yield tuple((ix[tuple(sorted((a,b)))],a,b)
                            for a,b in zip(P,P[1:]+[s]))
            if v>s and v not in P:
                yield from step(s,P+[v])
    for s in range(n):
        yield from step(s,[s])


def signature(c,W):
    # Canonicalize by traversal from the least-numbered used W edge in
    # increasing endpoint order. Record gaps only as Boolean flags.
    j=min((t for t,e in enumerate(c) if e[0] in W),key=lambda t:c[t][0])
    if c[j][1]>c[j][2]:
        c=tuple((i,v,u) for i,u,v in reversed(c))
        j=len(c)-1-j
    c=c[j:]+c[:j]
    return tuple((i,u,v,c[(k+1)%len(c)][0] not in W)
                 for k,(i,u,v) in enumerate(c) if i in W)


def power(k):
    return k>=4 and not k&(k-1)


def even_test(n,edges,F):
    used=Counter()
    act=Counter()
    q=0
    for marks in product((0,1),repeat=len(edges)):
        S={i for i,b in enumerate(marks) if b}
        A=graph(n,[edges[i] for i in S])
        if any(len(v)%2 for v in A):
            continue
        q+=1
        used.update(S)
        act.update(i for i,x in enumerate(F) if len(S&x)%2)
    assert all(2*used[i]==q for i in range(len(edges)))
    assert all(2*x==q for x in act.values())
    cnt['even_sets']+=q
    return len(act)

def trial(n,edges,cs,W,F,explicit=False,pk=None):
    table=defaultdict(set)
    charge=[rng.randrange(3) for _ in edges]
    r_used=set()
    best=None
    for c in cs:
        used={e[0] for e in c}
        g=len(used-W)
        if used&W:
            key=signature(c,W)
            table[key].add(g)
            if len(table[key])>1:
                cnt['variable_rejections']+=1
                return False
        active={i for i,x in enumerate(F) if len(used&x)%2}
        if not active:
            if power(len(c)):
                return False
            continue
        r_used.update(active)
        paid=sum(charge[i] for i in used)
        b=Fraction(2*(g+paid),len(active))
        best=b if best is None else min(best,b)
    if best is None:
        return False
    assert any(power(len(c)) for c in cs)
    r=len(r_used)
    if explicit:
        assert r==even_test(n,edges,F)
    M=len({v for i in W for v in edges[i]} &
          {v for i,e in enumerate(edges) if i not in W for v in e})
    assert len(edges)-len(W)<=12*(M+1)
    assert best*r<=2*(len(edges)-len(W)+sum(charge))
    assert best*r<=24*(M+1)+2*sum(charge)
    if pk:
        p,k=pk
        assert k-r<=1 and M+1<=p*(r+1)
        assert best<=48*p+4*Fraction(sum(charge),k)
        cnt['dormant_examples']+=k-r
    cnt['qualified_trials']+=1
    cnt['cycles_on_trials']+=len(cs)
    return True


# Enumerate ordinary/fragment assignments on small end blocks. Entry sets
# are the W incidences at sites on the interface between W and R.
for n in range(4,6):
    pairs=tuple(combinations(range(n),2))
    for m in range(n,len(pairs)+1):
        for edges in combinations(pairs,m):
            g=graph(n,edges)
            if sum(len(v)<3 for v in g)>1 or not block(g):
                continue
            cs=tuple(cycles(n,edges))
            if not any(power(len(c)) for c in cs):
                continue
            for mask in product((0,1),repeat=m):
                W={i for i,b in enumerate(mask) if b}
                F=[{i for i in W if v in edges[i]} for v in range(n)]
                trial(n,edges,cs,W,F,explicit=bool(sum(mask)==2 and m<=7))


# Explicit trial systems of two triangles and of three triangles, with
# each possible placement of the entry in each. The third triangle in the
# second graph has one socket of global degree two.
def test_triangles(k,R):
    n=3*k
    blocks=[[(t,t+1),(t+1,t+2),(t+2,t)] for t in range(0,n,3)]
    edges=[e for b in blocks for e in b]+R
    g=graph(n,edges)
    assert block(g) and sum(len(v)<3 for v in g)<=1
    W=set(range(3*k))
    cs=tuple(cycles(n,edges))
    count=0
    for case in product(range(3),repeat=k):
        F=[{j for j in W if 3*i+v in edges[j]} for i,v in enumerate(case)]
        count+=int(trial(n,edges,cs,W,F,explicit=True,pk=(3,k)))
    assert count
    cnt['triangle_trials']+=count


test_triangles(2,[(0,3),(1,4),(2,5)])
test_triangles(3,[(7,0),(8,3),(1,4),(2,5)])
assert cnt['dormant_examples']>0
# Incidences at active block nodes. Enumerate parent assignments in which
# the parent has smaller label. Any finite rooted tree has such a labelling.
for n in range(1,8):
    for parents in product(*(range(i) for i in range(1,n))):
        level=[0]
        degree=[0]*n
        for i,a in enumerate(parents,1):
            level.append(1+level[a])
            degree[a]+=1
            degree[i]+=1
        for parity in (0,1):
            B=[v for v in range(n) if level[v]%2==parity]
            if any(degree[v]<2 for v in range(n) if v not in B):
                continue
            for bits in product((0,1),repeat=len(B)):
                active={v for v,b in zip(B,bits) if b}
                if not active or sum(degree[v]==1 and v not in active for v in B)>1:
                    continue
                s=sum(degree[v] for v in active)
                assert s<=2*len(active)-1
                cnt['block_tree_assignments']+=1
                cnt['tight_block_assignments']+=s==2*len(active)-1

for key,n in sorted(cnt.items()):
    print(key,n)
