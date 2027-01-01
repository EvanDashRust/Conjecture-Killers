"""Check smoothing on literal sockets, loops, digons and multiple revisits."""
from collections import Counter,defaultdict
from itertools import permutations,product
from random import Random

rng=Random(640055)
counts=Counter()


def pairings(v):
    if not v:
        yield ()
        return
    a=v[0]
    for ps in pairings(v[1:]):
        yield ps
    for i,b in enumerate(v[1:],1):
        for ps in pairings(v[1:i]+v[i+1:]):
            yield ((a,b),)+ps


def options(s):
    if len(s)==2:
        return [((s[0],s[1]),)]
    assert len(s)==4 and len(set(x//5 for x in s))==1
    i=s[0]//5
    miss=next(x for x in range(i*5,i*5+5) if x not in s)
    a,b,c,d=(i*5+(miss+j)%5 for j in range(1,5))
    return [((a,b),(c,d)),((a,d),(b,c)),((a,c),(b,d))]


def flip(pairs):
    return {x:y for a,b in pairs for x,y in [(a,b),(b,a)]}


def order(ps,turns):
    mates=flip(ps)
    switch=flip(s for ps in turns.values() for s in ps)
    x=ps[0][0]
    out=[]
    while True:
        out.append((x,switch[x]))
        x=mates[switch[x]]
        if x==out[0][0]:
            break
        assert len(out)<=len(ps)
    return out if len(out)==len(ps) else None


def arcs(x,y):
    assert x!=y and x//5==y//5
    out=[]
    for step in (-1,1):
        p=[x]
        while p[-1]!=y:
            p.append(5*(x//5)+(p[-1]+step)%5)
        out.append(p)
    return sorted(out,key=len)


def verify(ps,kinds,visits,parts):
    mates=flip(ps)
    byedge={frozenset(e):z for e,z in zip(ps,kinds)}
    nextnode=max(mates)+1
    nextnode+=5
    edges=set()
    for v in parts:
        for i in range(5):
            edges.add(frozenset([5*v+i,5*v+(i+1)%5]))
    menus=[]
    for x,y in visits:
        choices=arcs(x,y)
        if len(parts[x//5])==4:
            choices=choices[:1]
        menus.append(choices)
        e=frozenset((y,mates[y]))
        z=byedge[e]
        links=[]
        for d in range(5-2*z,8-3*z):
            chain=[y]+list(range(nextnode,nextnode+d-1))+[mates[y]]
            nextnode+=d-1
            for a,b in zip(chain,chain[1:]):
                key=frozenset((a,b))
                assert key not in edges
                edges.add(key)
            links.append(chain)
        menus.append(links)
    ways={0:[]}
    for options in menus:
        ways={n+len(q)-1:p+q[:-1] for n,p in ways.items() for q in options}
    r=sum(len(v)==4 for v in parts.values())
    j=len(ps)
    z=sum(kinds)
    if 2*j-z>=2:
        assert set(range(7*j-2*z-r,10*j-3*z-4*r+1))<=ways.keys()
    if 2 not in kinds:
        assert 8*j-3*z in ways
    for k,tour in ways.items():
        assert len(tour)==k and len(set(tour))==k
        assert all(frozenset((u,v)) in edges for u,v in zip(tour,tour[1:]+tour[:1]))
        counts["literal cycles"]+=1
    counts["double visits"]+=r
    counts["supports with loops"]+=any(a//5==b//5 for a,b in ps)


def handle(ps,kinds):
    supported=[]
    cols=[]
    for mask in range(1,1<<len(ps)):
        chosen=tuple(e for i,e in enumerate(ps) if mask>>i&1)
        parts=defaultdict(list)
        for x,y in chosen:
            parts[x//5].append(x)
            parts[y//5].append(y)
        if any(len(v)%2 for v in parts.values()):
            continue
        ksubset=tuple(z for i,z in enumerate(kinds) if mask>>i&1)
        if max(map(len,parts.values()))==2:
            if order(chosen,{v:options(l)[0] for v,l in parts.items()}):
                cols.append(mask)
        supports=None
        for vals in product(*(options(l) for l in parts.values())):
            cand=dict(zip(parts,vals))
            if not order(chosen,cand):
                continue
            for indices in [list(cand),list(cand)[::-1]]:
                temp=cand.copy()
                for v in indices:
                    if len(parts[v])==4:
                        works=[]
                        for variant in options(parts[v])[:2]:
                            alt=temp.copy()
                            alt[v]=variant
                            if order(chosen,alt):
                                works.append(variant)
                        assert works
                        if len(works)==1:
                            counts["forced at a turn"]+=1
                        temp[v]=works[-1]
                        assert order(chosen,temp)
                supports=order(chosen,temp)
        if supports:
            verify(chosen,ksubset,supports,parts)
            supported.append(mask)
    counts["connected supports"]+=len(supported)
    return cols


def ranks(p,ps,weights,cols):
    even=Counter()
    scores={z:2*z.bit_count()-(1<<(z.bit_count()-1).bit_length()) for z in cols}
    def visit(start,occupied,score):
        even[occupied]+=1
        yield score
        for i in range(start,len(cols)):
            c=cols[i]
            if not occupied&c:
                yield from visit(i+1,occupied|c,score+scores[c])
    poly=0
    for i in visit(0,0,0):
        poly^=1<<i
    assert all(v%2==1 for v in even.values())
    rank=len(even).bit_length()-1
    assert len(even)==1<<rank
    assert poly&1
    cap=sum(sum(x//5==v for e in ps for x in e)//2 for v in range(p))
    Z=sum(weights)
    if any(8*(1<<(e.bit_count()-1).bit_length())-10*e.bit_count()+
           3*sum(z for i,z in enumerate(weights) if e>>i&1)<=0 for e in cols):
        return
    deg=poly.bit_length()-1
    transformed=0
    for i in range(deg+1):
        if not poly>>i&1:
            continue
        t=i
        while True:
            transformed^=1<<t
            if not t:
                break
            t=(t-1)&i
    val=(transformed&-transformed).bit_length()-1
    assert 10*rank-3*Z<=8*val<=8*deg<=6*cap+3*Z
    assert not rank or 10*rank<6*cap+6*Z
    counts["positive rank valuations"]+=rank>0


def selected(p,links):
    types=[]
    for a,b in links:
        # Never duplicate an actual rim edge by a direct price.
        isadjacent=a//5==b//5 and (a-b)%5 in (1,4)
        types.append(rng.randrange(2 if isadjacent else 3))
    cols=handle(links,types)
    ranks(p,links,types,cols)
    counts["pairing inputs"]+=1


def crossings():
    # Two closed circuits may share many labels. A splice replaces
    # an arc of ring A by a segment of B. No edge of either ring repeats.
    for n in range(5,14):
        for _ in range(30):
            labels=list(range(n))
            rng.shuffle(labels)
            path1=[(5*i,5*((i+1)%n)+1) for i in range(n)]
            path2=[(5*labels[i]+2,5*labels[(i+1)%n]+3) for i in range(n)]
            y=labels.index(0)
            arr=path2[y:]+path2[:y]
            for k in range(1,n):
                m=arr[k][0]//5
                pos={j:[] for j in range(n)}
                rings=path1[m:]+arr[:k]
                for x,z in rings:
                    pos[x//5].append(x)
                    pos[z//5].append(z)
                pos={i:s for i,s in pos.items() if s}
                assert all(len(g) in [2,4] for g in pos.values())
                b=sum(len(g)==4 for g in pos.values())
                assert b<=min(n-m,k)
                pairs={}
                mate=flip(rings)
                for i,(a,c) in enumerate(rings):
                    v=a//5
                    assert rings[i-1][1]//5==v
                    pairs[v]=pairs.get(v,())+((rings[i-1][1],a),)
                assert order(rings,pairs)
                for v,g in pos.items():
                    if len(g)==4:
                        opt=options(g)
                        test=pairs.copy()
                        test[v]=opt[0]
                        if not order(rings,test):
                            test[v]=opt[1]
                        assert order(rings,test)
                        pairs=test
                route=order(rings,pairs)
                kinds=tuple(rng.randrange(3) for x in rings)
                verify(rings,kinds,route,pos)
                counts["splices"]+=1


if __name__=="__main__":
    for p in (1,2):
        for ps in pairings(list(range(5*p))):
            selected(p,ps)
    for p in [3,4]:
        for _ in range(160):
            vertices=list(range(5*p))
            rng.shuffle(vertices)
            selected(p,list(zip(vertices[::2],vertices[1::2])))
    crossings()
    assert counts["forced at a turn"] and counts["double visits"]
    assert 2*(1-1/2**17)**(2**19-1)<1
    print("physical and arithmetic checks",sorted(counts.items()))
