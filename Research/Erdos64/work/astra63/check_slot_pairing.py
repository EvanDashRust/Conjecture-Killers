"""Finite checks of marked and compressed four-port linkage statements."""
from itertools import combinations
from collections import Counter

stats=Counter()
def bits(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m-=b

def submasks(m):
    a=m
    while a:
        yield a
        a=(a-1)&m

def boundary(G,U):
    v=0
    for i in bits(U):v|=G[i]
    return v&~U

def edge(i,j):
    a,b=sorted([i,j])
    return (a,b)

def edges(G):
    return {edge(i,j) for i,r in enumerate(G) for j in bits(r) if i<j}

def paths(G,x,y,allow):
    def dfs(v,sites,es):
        if v==y:
            yield sites,es
            return
        for w in bits(G[v]&allow&~sites):
            yield from dfs(w,sites|1<<w,es|{edge(v,w)})
    yield from dfs(x,1<<x,set())

def linkages(G,active):
    rows=[]
    for S,A in paths(G,0,1,active&~12):
        for T,B in paths(G,2,3,active&~S):
            rows.append(A|B)
    return rows

def has_square(G):
    return any((G[i]&G[j]).bit_count()>=2 for i,j in combinations(range(len(G)),2))

def has_octagon(G):
    if sum(1 for y in G if y)<8:return False
    def walk(first,v,s):
        if s.bit_count()==8:return bool(G[v]>>first&1)
        return any(w>first and walk(first,w,s|1<<w) for w in bits(G[v]&~s))
    return any(walk(v,v,1<<v) for v in range(len(G)-7))

def induced(n,es):
    H=[0]*n
    for a,b in es:
        H[a]|=1<<b
        H[b]|=1<<a
    return H

def check(G,n):
    A=(1<<n)-1
    free=A&~15
    stats['degree and no square']+=1
    cuts=[U for U in submasks(free) if boundary(G,U).bit_count()<=2]
    if not cuts:
        stats['three neighbors']+=1
        rows=linkages(G,A)
        if rows:
            stats['feasible']+=1
            if len(set(map(len,rows)))==1:
                mandatory=set.union(*rows)
                mandatory|={e for e in edges(G) if G[e[0]]&G[e[1]]}
                assert has_octagon(induced(n,mandatory))
                stats['constant blocked by bare octagon']+=1
            else:stats['variable']+=1
        return
    if any(boundary(G,U).bit_count()<=1 for U in cuts):return
    maximal=[U for U in cuts if not any(V!=U and U&V==U for V in cuts)]
    old=edges(G)
    active=A
    marked=set()
    for i,U in enumerate(maximal):
        assert all(not V&(U|boundary(G,U)) for V in maximal[:i])
        x,y=bits(boundary(G,U))
        assert edge(x,y) not in marked
        marked.add(edge(x,y))
        active &=~U
    H=induced(n,{(x,y) for x,y in old if active>>x&1 and active>>y&1}|marked)
    assert all(boundary(H,U).bit_count()>=3 for U in submasks(active&~15))
    gp=linkages(G,A)
    hp=linkages(H,active)
    assert bool(gp)==bool(hp)
    projected=set()
    for path in gp:
        proj={(x,y) for x,y in path if active>>x&1 and active>>y&1}
        for U in maximal:
            if any(U>>x&1 or U>>y&1 for x,y in path):
                proj.add(edge(*bits(boundary(G,U))))
        projected.add(frozenset(proj))
    assert projected==set(map(frozenset,hp))
    if gp and all(not p&marked for p in hp):
        if not has_square(H) and all(not H[i]&H[j] for i,j in marked):
            if not has_octagon(induced(n,edges(H)-marked)):
                assert len(set(map(len,gp)))>1
    stats['nontrivial compressions']+=1
    stats['projected linkages']+=len(gp)

def graphs(n):
    G=[0]*n
    rank=list(range(4,n))+list(range(4))
    req=[2]*4+[3]*(n-4)
    def generate(k):
        if k==n:
            check(G,n);return
        i=rank[k]
        later=rank[k+1:]
        need=req[i]-G[i].bit_count()
        def next_edge(j,want):
            if want>len(later)-j:return
            if j==len(later):
                if all(G[v].bit_count()+len(later)-1>=req[v] for v in later):
                    generate(k+1)
                return
            v=later[j]
            next_edge(j+1,want)
            if any(G[w]&G[v] for w in bits(G[i])):return
            G[i]|=1<<v;G[v]|=1<<i
            next_edge(j+1,want-1)
            G[i]^=1<<v;G[v]^=1<<i
        next_edge(0,need)
    generate(0)

for n in range(4,9):graphs(n)

# Larger two-contact examples for the compression operation only.
# The internal example need not avoid octagons or meet any order test.
outer={edge(a,b) for a,b in zip([4,0,5,1,2,3],[0,5,1,2,3,4])}|{(4,5)}
inner={edge(i,(i+1)%5) for i in range(5)}
inner|={edge(i,5+i) for i in range(5)}
inner|={edge(5+i,5+(i+2)%5) for i in range(5)}
inner.remove((0,5))
for a,b in sorted(outer):
    for left,right in [(0,0),(0,1),(1,0),(1,1)]:
        replacement={0:a,5:b}
        n=6
        for x in range(10):
            if (x==0 and not left) or (x==5 and not right):continue
            replacement[x]=n;n+=1
        new=outer-{(a,b)}
        new|={edge(replacement[x],replacement[y]) for x,y in inner}
        if left:new.add(edge(a,replacement[0]))
        if right:new.add(edge(b,replacement[5]))
        host=induced(n,new)
        assert not has_square(host)
        check(host,n)
assert stats['nontrivial compressions']==28

# Check every reduced word through length eight acts nontrivially.
alphabet=range(3)
words=[()]
for k in range(8):
    words += [w+(i,) for w in words if len(w)==k for i in alphabet
              if not w or w[-1]!=i]
def act(w,i):
    if w and w[0]==i:return w[1:]
    return (i,)+w if len(w)<8 else w
for w in words:
    for i in alphabet:
        assert act(act(w,i),i)==w
    v=()
    for i in reversed(w):v=act(v,i)
    assert v==w
stats['nonempty reduced words']=len(words)-1
for name,count in sorted(stats.items()):print(name,count)
