"""Direct finite comparison controls for series_interfaces.md."""
from collections import Counter,defaultdict
from itertools import combinations, product
from random import Random

rng=Random(62952)
stats=Counter()


def parts(V,E):
    todo=set(V)
    g=defaultdict(set)
    for u,v in E:
        if u in todo and v in todo:
            g[u].add(v);g[v].add(u)
    out=[]
    while todo:
        x=todo.pop()
        C={x};stack=[x]
        while stack:
            y=stack.pop()
            for z in g[y]&todo:
                stack.append(z);C.add(z);todo.remove(z)
        out.append(frozenset(C))
    return out


def block(V,E):
    return (len(V)>=3 and min(Counter(v for e in E for v in e).values())>=2 and
            all(len(parts(V-{x},E))==1 for x in V))


def cycles(E):
    # Indexed multigraph, allowing digons.
    g=defaultdict(list)
    for i,(x,y) in enumerate(E):
        assert x!=y
        g[x].append((y,i))
        g[y].append((x,i))
    def go(x,V,P):
        for y,i in g[x]:
            if y<s or i in P:
                continue
            if y==s:
                if i>P[0]:
                    yield frozenset(P+[i])
            elif y not in V:
                yield from go(y,V|{y},P+[i])
    for s in g:
        yield from go(s,{s},[])


def charge(E,k,t):
    V={x for e in E for x in e}
    assert block(V,E)
    cs=tuple(cycles(E))
    groups=defaultdict(set)
    for i in range(len(E)):
        groups[tuple(j for j,c in enumerate(cs) if i in c)].add(i)
    def signature(C):
        return (tuple(sorted(i for i in C if k[i])),sum(t[i] for i in C))
    orig=Counter(map(signature,cs))
    if len(cs)==1:
        return max(0,sum(t)-sum(k)),max(0,sum(t)-sum(k))
    activate=defaultdict(list)
    expected=0
    for C in groups.values():
        beta=0;witnesses=[]
        rem=[e for i,e in enumerate(E) if i not in C]
        U=parts(V,rem)
        assert len(U)==len(C)
        for P in U:
            if len(P)==1:
                beta+=1;continue
            for x in P:
                if len(parts(P-{x},rem))>1:
                    witnesses.append(x)
                    for i in C:
                        sides=parts(V-{x},E[:i]+E[i+1:])
                        assert len(sides)==2
                        assert all(sum(x in e and (set(e)-{x})<=S for e in E)>=2
                                   for S in sides)
        # Independent block count from the remaining cycles.
        parent=[]
        for c in cs:
            if c&C:
                continue
            hits=[a for a in parent if a&c]
            parent=[a for a in parent if not a&c]+[c.union(*hits)]
        b=len(parent)
        assert b==len(C)-beta+len(witnesses)
        amount=sum(t[i]-k[i] for i in C)
        expected+=max(0,amount-b)
        rng.shuffle(witnesses)
        for x in witnesses[:max(0,amount-len(C)+beta)]:
            activate[x].append(min(C))
        stats['witnesses']+=len(witnesses)

    h=defaultdict(list)
    for i,(a,b) in enumerate(E):
        h[a].append((b,i));h[b].append((a,i))
    # Direct old path suppression.
    def strands(edges):
        H=defaultdict(list)
        for i,(a,b) in enumerate(edges):
            H[a].append((b,i));H[b].append((a,i))
        seen=set();S=[]
        for x in H:
            if len(H[x])==2:
                continue
            for y,j in H[x]:
                if j in seen:
                    continue
                chain=[j];seen.add(j)
                while len(H[y])==2:
                    (y,j),=[p for p in H[y] if p[1]!=j]
                    assert j not in seen
                    chain.append(j);seen.add(j)
                assert x!=y
                S.append((x,y,chain))
        assert len(seen)==len(edges)
        return S
    old=sum(max(0,sum(t[i]-k[i] for i in c)-1) for _,_,c in strands(E))
    assert old>=expected
    # Expand all selected articulation witnesses and check every actual cycle.
    lifted={}
    added=[]
    for x in V:
        CUT=activate[x]
        H=parts(V-{x},[e for i,e in enumerate(E) if i not in CUT])
        assert len(H)==1+len(CUT)
        m={z:(x,i) for i,B in enumerate(H) for z in B}
        for y,j in h[x]:
            lifted[x,j]=m[y]
        for i in CUT:
            y,z=E[i]
            added.append((m[y],m[z],i))
    E2=[(lifted[x,i],lifted[y,i]) for i,(x,y) in enumerate(E)]
    E2.extend((a,b) for a,b,i in added)
    C2=list(cycles(E2))
    assert {frozenset(i for i in C if i<len(E)) for C in C2}==set(cs)
    assert len(C2)==len(cs)
    for C in C2:
        for j,(a,b,i) in enumerate(added):
            assert (len(E)+j in C)==(i in C)
    stats['simultaneous_splits']+=len(added)>1
    stats['splits']+=len(added)
    stats['strict_saves']+=old>expected
    # Allocate the actual list of piece names and paid units per class.
    ss=strands(E2)
    fresh=[None]*len(ss)
    carried=defaultdict(list)
    for j,(_,_,C) in enumerate(ss):
        old_i=C[0] if C[0]<len(E) else added[C[0]-len(E)][2]
        name=tuple(j for j,c in enumerate(cs) if old_i in c)
        assert all((i if i<len(E) else added[i-len(E)][2]) in groups[name] for i in C)
        carried[name].append(j)
    for name,links in carried.items():
        labels=[(i,z) for i in groups[name] for z in range(k[i])]
        total=sum(t[i] for i in groups[name])
        rng.shuffle(labels)
        packs=[labels[j::len(links)] for j in range(len(links))]
        allot=[int(not p) for p in packs]
        total-=sum(allot)
        assert total>=0
        for j,p in enumerate(packs):
            more=min(total,len(p)+1-allot[j])
            allot[j]+=more;total-=more
        allot[0]+=total
        for i,idx in enumerate(links):
            fresh[idx]=(packs[i],allot[i])
    assert all(a is not None for a in fresh)
    assert sum(max(0,v-len(p)-1) for p,v in fresh)==expected
    assert sum(t)==sum(v for p,v in fresh)
    assert sum(k)==sum(len(p) for p,v in fresh)
    T=[(x,y) for x,y,_ in ss]
    assert len(V)-len(E)==len({x for a in T for x in a})-len(T)
    got=Counter()
    for c in cycles(T):
        labels={i for e in c for i,j in fresh[e][0]}
        for i in labels:
            assert sum(a==i for e in c for a,b in fresh[e][0])==k[i]
        got[tuple(sorted(labels)),sum(fresh[e][1] for e in c)]+=1
    assert got==orig
    stats['cycle_tables']+=len(got)
    stats['layouts']+=1
    return old,expected

if __name__=="__main__":
    V=set("xyzABCrstuv")
    E=["xy","xz","xA","yA","xB","zB","yC","zC","rA","sB","tC"]
    E.extend(x+y for x,y in product("rst","uv"))
    for mode in (0,1):
        # Q after xB contracts, then J after the doubled xz contracts.
        EE=[e.replace("B","x").replace("z","H" if mode else "z")
            .replace("x","H" if mode else "x") for e in E if e not in {"rA","xB"}]
        EE=[e for e in EE if e[0]!=e[1]]
        if mode:
            assert len(EE)==13 and len(set("".join(EE)))==9
        for k in range(1,len(EE)+1):
            for T in combinations(EE,k):
                deg=Counter("".join(T))
                if mode and "HC" in T:
                    deg["H"]+=1
                assert min(deg.values())<=1 or list(deg.values()).count(2)>=2
                assert k==len(EE) or deg["r"]<2 or deg["A"]<2 or any(
                       deg[x]<3 for x in deg if x not in "rA")
                stats['quotient_tests']+=1
    assert all(len(parts(V-set(p),E))==1 for p in combinations(V,2))
    for d in range(3,len(E)):
        for U in combinations(E,d):
            sites={x for e in U for x in e}
            if not block(sites,U):
                continue
            k=[int(e!="rA") for e in U]
            t=[1 if e=="xB" else 2 for e in U]
            old,new=charge(U,k,t)
            stats['fixture_supports']+=1
            assert old>=2
            if new<2:
                stats['fixture_descent']+=1
                if list(U)==E[:8]:
                    assert new==1
                    stats['displayed_descent']+=1
    assert stats['displayed_descent']==1
    for n in range(3,7):
        V=set(range(n))
        es=list(combinations(range(n),2))
        for l in range(n,len(es)+1):
            for E in combinations(es,l):
                if not block(V,E):
                    continue
                # For n=6 sample a deterministic fraction after connectivity.
                if n==6 and rng.randrange(9):
                    continue
                k=[rng.randrange(4) for e in E]
                t=[rng.randrange(n+1) if x else rng.randrange(1,n+1) for x in k]
                charge(E,k,t)
    # Several possible splits at one site, and one class with many split sites.
    for size in range(3,7):
        wheel=[e for i in range(1,size+1)
               for e in ((0,2*i-1),(0,2*i),(2*i-1,2*i))]
        wheel+=[(2*i,2*i+1) for i in range(1,size)]
        chain=[e for i in range(size)
               for e in ((i,i+1),(i,i+size+1),(i+1,i+size+1))]
        chain.append((size,0))
        for E in (wheel,chain):
            k=[rng.randrange(1,4) for e in E]
            t=[v+size+1 for v in k]
            charge(E,k,t)
            stats['long_split_examples']+=1
    # Direct physical counts for deleting the bivalent between the outside
    # contacts and splitting the shared joint. No price menus intervene.
    for _ in range(180):
        A=list(range(2,rng.randint(5,8)))
        B=list(range(8,rng.randint(11,14)))
        Ea=[tuple(e) for e in combinations(A,2) if rng.random()<.37]
        Eb=[tuple(e) for e in combinations(B,2) if rng.random()<.37]
        Xa=[(0,i) for i in rng.sample(A,rng.randint(2,len(A)))]
        Xb=[(0,i) for i in rng.sample(B,rng.randint(2,len(B)))]
        initial=Ea+Eb+Xa+Xb+[(1,A[0]),(1,B[0])]
        final=Ea+Eb+Xa+[(1,i) for _,i in Xb]+[(0,1),(A[0],B[0])]
        assert Counter(map(len,cycles(initial)))==Counter(map(len,cycles(final)))
        stats['direct_splits']+=1
    for key,num in sorted(stats.items()):
        print(key,num)
