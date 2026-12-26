"""Direct checks for finite_descent.md, using only the Python standard library.

Compute complete labelled disjoint-path signatures, including a zero path
at a merged site. Check positive witnesses independently of parity_caps.cpp.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from pathlib import Path

PORTS = (1,8,9,10,11,12,13,14)
SEED = [(1,2),(2,3),(6,7),(4,5),(1,7),(3,6),(2,5),(4,7)]
REFLECT = dict(zip(PORTS, (1,9,8,14,13,12,11,10)))


def graph(n, edges):
    g = {x:set() for x in range(1,n+1)}
    for x,y in edges:
        assert x!=y and x not in g[y]
        g[x].add(y)
        g[y].add(x)
    return g


def chain(seq):
    return list(zip(seq,seq[1:]))


def tail(a,b):
    return graph(7+a+b, SEED + chain([3,*range(8,8+a),4])
                 + chain([5,*range(8+a,8+a+b),6]))


def cycles(g):
    out=set()
    def search(x,v,used):
        for w in g[v]:
            if w==x and len(used)>2:
                out.add(len(used))
            elif w>x and w not in used:
                search(x,w,used|{w})
    for x in g:
        search(x,x,{x})
    return sorted(out)


def power(n):
    return n>=4 and n&(n-1)==0


def paths(g,v,w):
    def grow(x,used):
        if x==w:
            yield frozenset(used)
            return
        for y in g[x]-used:
            yield from grow(y,used|{y})
    return set(grow(v,{v}))


def systems(g, mapping):
    routes={e:paths(g,mapping[e[0]],mapping[e[1]]) for e in combinations(sorted(mapping),2)}
    out=defaultdict(set)
    def extend(available,P,used):
        if P:
            out[P].add(len(used)-len(P))
        for x,y in combinations(available,2):
            remain=[v for v in available if v>x and v!=y]
            for vs in routes[x,y]:
                if vs.isdisjoint(used):
                    extend(remain,P+((x,y),),used|vs)
    extend(sorted(mapping),(),set())
    return out


@cache
def matchings(T):
    if not T:
        return ((),)
    return tuple(((T[0],y),)+R for y in T[1:]
                 for R in matchings(tuple(x for x in T[1:] if x!=y)))


def labels(P):
    return tuple(sorted(v for e in P for v in e))


def linked(P,Q):
    # Connectivity of the union, including coincident pairs.
    reached={P[0][0]}
    while True:
        new=reached|{v for e in P+Q if reached.intersection(e) for v in e}
        if new==reached:
            return len(new)==2*len(P)
        reached=new


def possible_by_exterior(sig):
    out=defaultdict(set)
    for P,values in sig.items():
        for Q in matchings(labels(P)):
            if linked(P,Q):
                out[Q].update(values)
    return out


def sign(c,x):
    return (c>>PORTS.index(x))&1


def validate(old,n,edges,assignment,expected):
    g=graph(n,edges)
    f={x:i for x,i in zip(PORTS,assignment) if i}
    omissions=len(PORTS)-len(f)
    d=Counter(f.values())
    assert omissions+sum(max(0,3-len(g[i])-d[i]) for i in g)<=1
    assert not any(map(power,cycles(g)))
    sig=systems(g,f)
    passing=[]
    # Stronger same-pairing condition, independent of alternate matchings.
    for c in range(128):
        bad=any((w+sum(sign(c,x) for x in labels(P)))%2==0
                for P,A in sig.items() for w in A-old.get(P,set()))
        if not bad:
            assert all(sign(c,x)!=sign(c,y) for x,y in combinations(f,2) if f[x]==f[y])
            passing.append(c)
    assert passing==expected
    print('witness order',n,'same pairing masks',*passing,
          'systems by visits',sorted(Counter(map(len,sig)).items()))
    return f


def positives(old):
    # Port assignment is indexed by PORTS. Zero means an omitted incidence.
    A=[(1,9),(1,10),(2,3),(2,11),(3,11),(4,5),(5,6),(6,7),
       (7,8),(8,9),(9,10),(10,11)]
    B=[(1,4),(2,7),(2,8),(3,9),(3,10),(4,5),(5,6),(6,11),(7,8),
       (7,9),(7,12),(8,10),(9,12),(10,11),(11,12)]
    C=[(1,8),(1,9),(2,3),(2,10),(3,4),(4,5),(5,6),(6,7),(7,11),
       (8,9),(8,12),(9,10),(10,13),(11,12),(11,13),(12,13)]
    for n,e,q,expected,reflected in [
        (11,A,(1,2,3,4,5,6,7,8),[83],[85]),
        (12,B,(2,3,0,1,1,4,5,6),[82,86],[84,86]),
        (13,C,(1,0,2,3,4,5,6,7),[80,82],[80,84])]:
        f=validate(old,n,e,q,expected)
        validate(old,n,e,tuple(f.get(REFLECT[x],0) for x in PORTS),reflected)
    receipt=Path(__file__).with_name('parity_caps.txt').read_text(encoding='utf8').splitlines()
    minima={int(l.split()[1]):int(l.split()[3]) for l in receipt if l.startswith('mask ')}
    assert minima=={80:13,82:12,83:11,84:12,85:11,86:12}
    assert sum(len(v) for P,v in old.items() if len(P)==1)==204
    assert sum(len(v) for P,v in old.items() if len(P)==2)==707
    assert sum(c.bit_count()%3==1 for c in range(128))==43
    assert {c for c in minima if c.bit_count()%3==1}=={83,85,86}
    extension={83:{2,3,7,9,10,12,14},85:{2,4,6,8,10,12,14},
               86:{1,2,4,6,8,10,12,14}}
    J=tail(2,5)
    for c,T in extension.items():
        mono=sum((x in T)==(y in T) for x in J for y in J[x] if x<y)
        mono+=sum((x in T)==sign(c,x) for x in PORTS)
        assert mono==(3 if c==86 else 2)


def short_bridge():
    old=graph(9,SEED+[(3,8),(8,9),(9,4)])
    f={v:v for v in (1,5,6,8,9)}
    cap=graph(6,[(1,2),(2,3),(3,1),(3,4),(4,5),(5,6),(6,4)])
    h={1:1,6:2,8:5,9:6}
    assert all(len(old[v])+(v in f)==3 for v in old)
    assert all(len(cap[v])+(v in h.values())==3 for v in cap)
    assert not any(map(power,cycles(old)+cycles(cap)))
    A=systems(old,f);B=systems(cap,h)
    losses={P:W-A.get(P,set()) for P,W in B.items() if W-A.get(P,set())}
    assert losses=={((1,6),):{1},((8,9),):{2},((6,8),):{3},((6,9),):{4},
                    ((1,6),(8,9)):{2}}
    oldx=possible_by_exterior(A);newx=possible_by_exterior(B)
    missing={(P,w) for P,W in newx.items() for w in W-oldx.get(P,set())}
    assert len(missing)==6
    assert all((w+(9 in labels(P)))%2 for P,w in missing)
    print('nine to six, missing internal cases',len(losses),'exterior cases',len(missing))

    # The second cap uses a different matching for its only extra
    # two-path price. Whichever exterior pairing is present, retain it.
    paircap=graph(8,[(2,3),(1,5),(4,8),(5,7),(2,5),
                     (6,8),(7,8),(1,6),(4,7),(3,6)])
    f8={1:1,9:2,5:3,6:4}
    assert all(len(paircap[v])+(v in f8.values())==3 for v in paircap)
    assert not any(map(power,cycles(paircap)))
    eight=systems(paircap,f8)
    exc={P:W-A.get(P,set()) for P,W in eight.items() if W-A.get(P,set())}
    assert exc=={((1,6),):{4},((1,9),):{2},((5,9),):{1},((6,9),):{4},
                 ((1,9),(5,6)):{5}}
    assert 5 in A[((1,5),(6,9))] and 5 in A[((1,6),(5,9))]
    ex8=possible_by_exterior(eight)
    bad={(Q,w) for Q,W in ex8.items() for w in W-oldx.get(Q,())}
    assert bad=={(((1,6),),4),(((1,9),),2),(((5,9),),1),(((6,9),),4)}
    print('nine to eight, missing internal cases',len(exc),'exterior cases',len(bad))


def check_augmented(g,old):
    # Deleting up to two tail sites or attachment links, with the
    # common apex surviving, still permits every survivor to reach it.
    tests=0
    for k in range(3):
        for cut in combinations(g,k):
            left=set(g)-set(cut)
            for j in range(3-k):
                for links in combinations(PORTS,j):
                    reach=left.intersection(PORTS)-set(links)
                    todo=list(reach)
                    for x in todo:
                        add=(g[x]&left)-reach
                        todo.extend(add)
                        reach.update(add)
                    assert reach==left
                    tests+=1
            if k<=1:
                todo=[min(left)]
                for x in todo:
                    todo.extend((g[x]&left)-set(todo))
                assert set(todo)==left
    assert all(len(g)-1 not in old.get(((1,x),),()) for x in PORTS if x!=1)
    print('tail and apex mixed cuts',tests)


def path_prices(Q,w,c):
    # Intended arcs of a physical exterior path, with gaps that are too
    # long to participate in an old dyadic. All arithmetic is exact.
    D=1<<15
    arcs=list(Q)
    parts=[(x,) for x in PORTS if x not in labels(Q)]+arcs
    last=next(p for p in parts if 1 in p)
    groups=[p for p in parts if p!=last]+[last]
    if groups[-1][0]==1:
        groups[-1]=tuple(reversed(groups[-1]))
    assert groups[-1][-1]==1
    sizes={}
    for p in arcs[:-1]:
        sizes[p]=3*D//64+(sign(c,p[0])^sign(c,p[1]))
    sizes[arcs[-1]]=D-w-2*len(arcs)-sum(sizes.values())
    assert all((s+sign(c,x)+sign(c,y))%2==0 and s>=3 for (x,y),s in sizes.items())
    gaps=[0]*(len(groups)-1)
    total=sum(sizes.values())+32
    chord=None
    for i in reversed(range(len(gaps))):
        t=1<<total.bit_length()
        e=sign(c,groups[i][-1])^sign(c,groups[i+1][0])
        if i==0 and len(groups[0])==1:
            gaps[i]=12*t+e
            chord=(5*t+1,7*t+e)
        else:
            gaps[i]=3*t+e
        total+=gaps[i]
    def layout():
        positions={}
        now=0
        for j,p in enumerate(groups):
            positions[p[0]]=now
            if len(p)==2:
                now+=sizes[tuple(sorted(p))]
                positions[p[1]]=now
            if j<len(gaps):now+=gaps[j]
        assert all((z-now+sign(c,x)+sign(c,1))%2==0 for x,z in positions.items())
        return positions
    yield layout(),D
    if chord is not None:
        assert not power(chord[0]+1)
        gaps[0]=chord[1]
        yield layout(),D


def controls(old):
    # On a path a used set of terminals has just one disjoint pairing.
    T=0
    for k in range(1,5):
        for S in combinations(PORTS,2*k):
            for Q in matchings(S):
                for w in (-1,0):
                    c=0 if not w else 1<<PORTS.index(min(S))
                    for positions,D in path_prices(Q,w,c):
                        T+=1
                        assert sum(abs(positions[x]-positions[y])+2 for x,y in Q)+w==D
                        for n in range(2,9,2):
                            for d in combinations(positions,n):
                                P=tuple(sorted(tuple(sorted(e)) for e in zip(d[::2],d[1::2])))
                                price=n+sum(abs(positions[x]-positions[y]) for x,y in P)
                                assert all(not power(price+l) for l in old.get(P,()))
    print('weighted path controls including chord alternatives',T)


def two_visits(old):
    # Eight distinct ports in their displayed order, plus one chord.
    # At mask 83 all eligible singles lift, two visits can fail.
    g=graph(8,chain(list(range(1,9)))+[(6,8)])
    f=dict(zip(PORTS,range(1,9)))
    assert not any(map(power,cycles(g)))
    assert [v for v in g if len(g[v])<2]==[1]
    rec=systems(g,f)
    assert all((w+sum(sign(83,x) for x in labels(P)))%2
               for P,S in rec.items() if len(P)==1 for w in S-old.get(P,()))
    P=((1,8),(9,10))
    Q=((1,10),(8,9))
    assert linked(P,Q) and 2 in rec[P] and 2 not in possible_by_exterior(old).get(Q,())
    ext=possible_by_exterior(old)
    for loc,D in path_prices(Q,2,83):
        assert sum(abs(loc[x]-loc[y])+2 for x,y in Q)+2==D
        for n in range(2,9,2):
            for d in combinations(loc,n):
                R=tuple(sorted(tuple(sorted(e)) for e in zip(d[::2],d[1::2])))
                cost=n+sum(abs(loc[x]-loc[y]) for x,y in R)
                assert all(not power(cost+v) for v in ext.get(R,()))
    print('mask 83 eight sites, all singles pass and paired price two fails')


def sharp():
    g=tail(8,8)
    # Identify vertices 2 and 7 and discard the resulting duplicate to 1.
    h={v:set() for v in g if v!=7}
    for x in h:
        for y in g[x]:
            y=2 if y==7 else y
            h[x].add(y);h[y].add(x)
    assert not any(map(power,cycles(g)+cycles(h)))
    P=[v for v in g if len(g[v])==2]
    assert [v for v in h if len(h[v])+int(v in P)<3]==[1]
    missing=set()
    for x,y in combinations(P,2):
        orig={len(t)-1 for t in paths(g,x,y)}
        missing|={len(t)-1 for t in paths(h,x,y)}-orig
    assert min(missing)==4
    print('eight-port chains, first missing single price',min(missing))


if __name__=='__main__':
    assert __debug__
    K=tail(2,5)
    assert not any(map(power,cycles(K)))
    old=systems(K,{v:v for v in PORTS})
    positives(old)
    short_bridge()
    check_augmented(K,old)
    controls(possible_by_exterior(old))
    two_visits(old)
    sharp()
    print('PASS. Positive lifts, arithmetic and local controls.')
