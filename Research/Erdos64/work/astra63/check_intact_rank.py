"""Finite controls for intact_rank.md and profile_prices.md. Python >=3.10."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

cnt=Counter()


def graph(n,E):
    g=[set() for _ in range(n)]
    for i,j in E:
        g[i].add(j)
        g[j].add(i)
    return g


def connected(g,omit=None):
    start=int(omit==0)
    seen={start}
    todo=[start]
    while todo:
        i=todo.pop()
        for j in g[i]:
            if j not in seen and j!=omit:
                seen.add(j)
                todo.append(j)
    return len(seen)==len(g)-int(omit is not None)


def block(g):
    return all(len(g[i])>=2 and connected(g,i) for i in range(len(g)))


def paths(g,u,v,S=frozenset()):
    if u==v:
        yield S|{u}
        return
    for w in g[u]-S:
        yield from paths(g,w,v,S|{u})


def inspect(g):
    P={}
    valid=[]
    for u,v in combinations(range(len(g)),2):
        p=set(paths(g,u,v))
        P[u,v]=P[v,u]=p
        if len(set(map(len,p)))==1:
            valid.append((u,v))
    if not valid:
        return
    cnt['fixed_path_blocks']+=1
    assert sum(len(v)==2 for v in g)>=6
    for x,y in valid:
        compatible=[]
        for u,v in valid:
            if (x,y)==(u,v):
                continue
            assert len({x,y,u,v})==4
            totals=set()
            for a,b in ((u,v),(v,u)):
                for p,q in product(P[x,a],P[y,b]):
                    if not p&q:
                        totals.add(len(p)+len(q)-2)
            assert totals
            if len(totals)==1:
                compatible.append((u,v))
                cnt['compatible_bridges']+=1
        assert len(compatible)<=1


def circuits(n,E):
    # Labelled edges, parallel edges allowed. Cut off all rotations and
    # reversals by the minimum site and first/last edge ordering.
    g=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E):
        g[u].append((v,i))
        g[v].append((u,i))
    def visit(u,used,S):
        for v,j in g[u]:
            if v<s or j in used:
                continue
            if v==s:
                if j>used[0]:
                    yield frozenset(used+[j])
            elif v not in S:
                yield from visit(v,used+[j],S|{v})
    for s in range(n):
        yield from visit(s,[],{s})


# Brute-force small blocks and longer cycles, including the perpendicular
# diameter pairs in a 12-cycle (the four-contact case).
for n in range(3,7):
    E=tuple(combinations(range(n),2))
    for mask in product((0,1),repeat=len(E)):
        B=tuple(e for e,k in zip(E,mask) if k)
        g=graph(n,B)
        if any(len(a&b)>=2 for a,b in combinations(g,2)):
            continue
        if block(g):
            inspect(g)
        if n>5 or len(B)<n:
            continue
        # Only cyclic ordinary parts could contradict the forest result.
        b=len(B)
        for k in range(1,4):
            for D in combinations_with_replacement(E,k):
                d=[len(x) for x in g]
                for x,y in D:
                    d[x]+=2
                    d[y]+=2
                if min(d)<2 or d.count(2)>1 or not block(graph(n,B+D)):
                    continue
                sig={}
                for C in circuits(n,B+D):
                    names=frozenset(i for i in C if i>=b)
                    if not names:
                        continue
                    charge=len(C)-len(names)
                    if sig.setdefault(names,charge)!=charge:
                        cnt['cyclic_rejections']+=1
                        break
                else:
                    raise AssertionError((B,D))
for n in range(6,19,2):
    inspect(graph(n,[(i,(i+1)%n) for i in range(n)]))
for words in product((1,2),repeat=3):
    # Two or three equal parallel routes with additional choices
    # on some routes, each private subbranch also length three.
    E=[]
    n=2
    for k in words:
        a,b=n,n+1
        n+=2
        E.extend([(0,a),(b,1)])
        for _ in range(k):
            E.extend([(a,n),(n,n+1),(n+1,b)])
            n+=2
    inspect(graph(n,E))


def masks(U):
    return (frozenset(e for e,t in zip(U,bits) if t)
            for bits in product((0,1),repeat=len(U)))


def rank_check(n,E):
    cs=tuple(circuits(n,E))
    allE=frozenset(range(len(E)))
    for U in masks(range(len(E))):
        if not U:
            continue
        inside=[C for C in cs if C<=U]
        if frozenset().union(*inside)!=U:
            continue
        X=frozenset().union(*(set(E[i]) for i in U))
        # Require one connected support.
        h=graph(n,[E[i] for i in U])
        seen={min(X)}
        for i in X:
            seen.update(set.union(*(h[x] for x in seen)))
        if seen!=X:
            continue
        delta=3*len(X)-2*len(U)
        for marker in allE:
            mu=int(marker in U)
            for z in (0,1):
                cnt['rank_tests']+=1
                if delta>1+z-mu or U==allE:
                    continue
                assert z==1 and not mu and U==allE-{marker}
                for p in E[marker]:
                    terminal=frozenset(i for i in U if p in E[i])
                    assert len(terminal)==2
                    support={i:tuple(i in C for C in inside) for i in U}
                    ix=min(terminal)
                    assert {i for i in U if support[i]==support[ix]}==terminal
                    for i,j in combinations(U-terminal,2):
                        assert any({i,j}<=C and not C&terminal for C in inside)
                    cnt['terminal_classes']+=1


rank_check(4,tuple(combinations(range(4),2)))
rank_check(6,tuple(product(range(3),range(3,6))))
rank_check(8,tuple((i,i^k) for i in range(8) for k in (1,2,4) if i<(i^k)))

def dyadic(x):
    return x>=4 and not x&(x-1)


# Unsaturated cubic cap K3,3, marker 0,3. The unrepresented edges
# consist of the marker and the other four rays at its two ends.
E=tuple(product(range(3),range(3,6)))
names=tuple(i for i,(a,b) in enumerate(E) if a*b and b!=3)
assert len(names)==4
cs=tuple(circuits(6,E))
charges=[2 if i in names or i==0 else 1 for i in range(9)]
charges[names[-1]]=1
avoid={}
for C in cs:
    S=tuple(sorted(C&set(names)))
    assert S and S not in avoid
    avoid[S]=sum(charges[i] for i in C)
cnt['protected_profiles']=len(avoid)

requests=set()
for i in names:
    for a in range(3):
        requests.add(((i,),a))
for i in names:
    requests.add(((i,i),0))
    requests.add(((i,i),2))
for i,j in combinations(names,2):
    for a in range(4):
        requests.add(((i,j),a))
movements=[]
for vals in product(*[range(3) for i in names]):
    if all(vals[i]==charges[names[i]] for i in range(4)):
        continue
    t=charges.copy()
    for i,v in zip(names,vals):
        t[i]=v
    funcs=[]
    for C in cs:
        S=tuple(sorted(C&set(names)))
        a=sum(t[i] for i in C)
        if avoid[S]!=a:
            requests.add((S,a))
            funcs.append((S,a))
    assert funcs
    movements.append(funcs)
requests={p for p in requests if avoid.get(p[0])!=p[1]}
tests=sorted((S,a) for S,a in requests if not (a==0 and len(S)==2 and S[0]==S[1]))
Z=100+len(tests)
M=512
D=1<<(100*M*Z*Z).bit_length()
L={i:set() for i in names}
V={}
for S,a in tests:
    vals=[3*D//M]*(len(S)-1)+[D-(len(S)-1)*3*D//M-a]
    for i,p in zip(S,vals):
        L[i].add(p)
    V[S,a]=vals
    D*=64*M

for i in names:
    p=next(x for x in L[i] if dyadic(x))
    V[(i,i),0]=[p,p]
for S,a in requests:
    vals=V[S,a]
    assert all(p in L[i] for p,i in zip(vals,S))
    assert dyadic(a+sum(vals))
    cnt['target_tests']+=1
for move in movements:
    assert all(dyadic(a+sum(V[S,a])) for S,a in move)
    cnt['signed_changes']+=1

for i,A in L.items():
    depth=len(A).bit_length()+1
    for x,y in combinations(sorted(A),2):
        for k in range(depth+1):
            assert not dyadic(x+y-4*k)
            cnt['internal_point_pairs']+=1

for S,a in avoid.items():
    for tup in product(*(L[i] for i in S)):
        assert not dyadic(sum(tup)+a)
        cnt['protected_sums']+=1

b=512
B=1<<(20*b*(sum(sum(x) for x in L.values())+sum(avoid.values()))).bit_length()
assert B//b>100*(1+B.bit_length())
for k in range(1,len(names)+1):
    lo=k*(B//b)
    hi=k*(2*B//b)+sum(sum(x) for x in L.values())+sum(avoid.values())
    assert 0<lo<=hi<B
    if k<=2:
        assert lo-4*(2*B.bit_length()+2)>0
    cnt['residue_ranges']+=1

# Distinct nonsaturated example in the same theorem. The cap is a cube,
# one opposite edge has its free join, and every real slot is nonbare.
cube=[(i,i^k) for i in range(8) for k in (1,2,4) if i<(i^k)]
real=[e for e in cube if e!=(0,1)]
f=(6,7)
image=[tuple(sorted(6 if x==7 else x for x in e)) for e in real if e!=f]
assert len(set(image))==len(image)<2*7-3
Q=graph(7,image)
assert [len(Q[i]) for i in range(7)]==[2,2,3,3,3,3,4]
cube_cs=tuple(circuits(8,cube))
for values in product(range(3),repeat=3):
    named=(cube.index((0,2)),cube.index((1,3)),cube.index(f))
    marker=cube.index((0,1))
    x=[0]*len(cube)
    for i,v in zip(named,values):
        x[i]=v-(1 if i==named[-1] else 2)
    if any(x):
        assert any(sum(x[e] for e in C) for C in cube_cs)
        if x[named[0]]<0 or x[named[1]]<0:
            assert any(marker not in C and sum(x[e] for e in C) for C in cube_cs)
        cnt['cube_signed']+=1

# Literal root-to-root menus and cycles in small two-tree graphs. These
# sizes are independent of the very large powers in the arithmetic tests.
for n in range(2,8):
    g2=[]
    def site():
        g2.append(None)
        return len(g2)-1
    costs=[19+6*i for i in range(n)]
    def install(i,j,a,b,d):
        if j==i+1:
            v=a
            for t in range(costs[i]-2*d-1):
                w=site()
                edges.append((v,w))
                v=w
            edges.append((v,b))
            return
        c=(i+j)//2
        for x,y in ((i,c),(c,j)):
            l,r=site(),site()
            edges.extend([(a,l),(b,r)])
            install(x,y,l,r,d+1)
    edges=[]
    s,t=site(),site()
    install(0,n,s,t,0)
    g=graph(len(g2),edges)
    assert block(g) and max(map(len,g))<=3
    assert sorted(len(p)-1 for p in paths(g,s,t))==costs
    pred=[]
    def charges(i,j,d):
        if j==i+1:
            return
        c=(i+j)//2
        pred.extend(costs[a]+costs[b]-4*d for a in range(i,c) for b in range(c,j))
        charges(i,c,d+1)
        charges(c,j,d+1)
    charges(0,n,0)
    assert sorted(map(len,circuits(len(g2),edges)))==sorted(pred)
    cnt['two_tree_cycles']+=len(pred)

for key,n in sorted(cnt.items()):
    print(key,n)
