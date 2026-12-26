"""Local controls for the stable modulus and prescribed path argument.

These checks concern finite identities and connectivity only. The size
hypotheses in the expander proof are asymptotic. Python standard library.
"""
from collections import deque
from itertools import combinations, product
from math import gcd
from random import Random
from sys import version_info

rng = Random(643104)


def keys(n):
    return list(combinations(range(n), 2))


def adjacency(n, edges):
    g = [set() for _ in range(n)]
    for x,y in edges:
        assert y not in g[x] and x != y
        g[x].add(y)
        g[y].add(x)
    return g


def ear(g,x,y,d):
    walk=[x]
    for _ in range(d-1):
        z=len(g)
        g.append({x})
        g[x].add(z)
        walk.append(z)
        x=z
    assert x!=y and x not in g[y]
    g[x].add(y)
    g[y].add(x)
    return walk+[y]


def paths(g,x,y):
    def extend(p):
        if p[-1]==y:
            yield p
        else:
            for z in g[p[-1]]-set(p):
                yield from extend(p+[z])
    yield from extend([x])


def circuit(g,walk):
    return (len(walk)>3 and walk[-1]==walk[0] and
            len(set(walk))==len(walk)-1 and
            all(y in g[x] for x,y in zip(walk,walk[1:])))


def edge(x,y):
    return (min(x,y),max(x,y))


def modulus(n,prices):
    # Fundamental cycles use a star at 0 in K_n.
    w={e:min(a) for e,a in prices.items()}
    cycles=[w[0,i]+w[i,j]+w[0,j] for i,j in keys(n) if i]
    h=gcd(*cycles,*(2*a for a in w.values()),
          *(s-w[e] for e,p in prices.items() for s in p))
    phi=[0]+[w[0,i]%h for i in range(1,n)]
    return h,phi


def test_paths():
    edges=keys(4)
    tests=traces=cycles=0
    def samples():
        for w in product(range(1,5),repeat=6):
            yield {e:[t] for e,t in zip(edges,w)}
        for _ in range(400):
            base=rng.randint(1,5)
            yield {e:[i*base for i in rng.sample(range(1,5),2)]
                   for e in edges}
    for table in samples():
        g=adjacency(4,[])
        for (x,y),prices in table.items():
            for s in prices:
                ear(g,x,y,s)
        h,phi=modulus(4,table)
        assert all(2*p%h==0 for p in phi)
        cum=0
        for x,y in edges:
            for p in paths(g,x,y):
                assert (len(p)-1-phi[x]-phi[y])%h==0
                anchors=[v for v in p if v<4]
                assert len(set(anchors))==len(anchors)
                traces+=1
                if len(anchors)>=3:
                    for s in table[x,y]:
                        c=len(p)-1+s
                        assert c%h==0
                        cum=gcd(cum,c)
                        cycles+=1
        # On these skeletons the simple lifted cycle sums recover h.
        assert cum==h
        tests+=1
    print("K4 slot systems",tests,"physical paths",traces,
          "lifted cycle totals",cycles)


def restriction():
    # Keep old anchors 0,1,2,3. Replace a K5 edge in the new K4 by a
    # passage through the fifth old anchor or a choice of both routes.
    strict=tests=0
    for _ in range(20000):
        a=rng.randint(1,12)
        bits=[rng.randrange(2) for i in range(5)]
        w={e:[a*(2*rng.randint(1,4)+(bits[e[0]]^bits[e[1]]))]
           for e in keys(5)}
        h,phi=modulus(5,w)
        x,y=rng.choice(keys(4))
        new={e:list(w[e]) for e in keys(4)}
        if rng.randrange(2):
            new[x,y]=[]
        new[x,y].append(w[x,4][0]+w[y,4][0])
        k,p=modulus(4,new)
        assert k%h==0 and all((p[i]-phi[i])%h==0 for i in range(4))
        strict+=k>h
        tests+=1
    print("nested skeleton tests",tests,"strict increases",strict)


def components(g,absent=(),lost=()):
    unseen=set(range(len(g)))-set(absent)
    out=[]
    while unseen:
        start=unseen.pop()
        found={start}
        q=[start]
        for v in q:
            for w in g[v]&unseen:
                if edge(v,w) not in lost:
                    found.add(w)
                    unseen.remove(w)
                    q.append(w)
        out.append(found)
    return out


def cuts():
    count=tests=separated=obstructions=0
    for n in range(4,7):
        es=keys(n)
        for bits in range(1<<len(es)):
            if 2*bits.bit_count()<3*n:
                continue
            use=[e for i,e in enumerate(es) if bits>>i&1]
            g=adjacency(n,use)
            if min(map(len,g))<3 or any(len(components(g,p))>1 for p in es):
                continue
            count+=1
            for e,f in combinations(use,2):
                tests+=1
                assert len(components(g,(),(e,f)))==1
                if set(e)&set(f):
                    continue
                bad=False
                for v in range(n):
                    parts=components(g,(v,),(e,f))
                    if len(parts)==1:
                        continue
                    z=min(parts,key=len)
                    border=set().union(*(g[i] for i in z))-z
                    assert len(z)<=n/2 and len(border)==3
                    assert z&set(e) and z&set(f)
                    assert len(components(g,border))>=1
                    bad=True
                if bad:
                    obstructions+=1
                else:
                    separated+=1
            for e in use:
                for v in range(n):
                    assert len(components(g,(v,),(e,)))==1
    print("three-connected labelled graphs",count,"edge pairs",tests,
          "independent pairs robust",separated,"one-site failures",obstructions)

def paired_spokes():
    # Opposite sides of two copied passages, sharing exactly the final label.
    # Use a genuine x,y return in K4 with the copied slots dropped.
    samples=0
    for h in range(3,50):
        if h&(h-1)==0:
            continue
        two=h&-h
        for q in ([0,h//2] if h%2==0 else [0]):
            phi=[0,q,0,q]
            for k in (1,2,3):
                W=h*k+q
                for _ in range(15):
                    loc=rng.randrange(1,W)
                    a=(1<<rng.randrange(0,5))*max(1,two//2)
                    g=adjacency(4,[])
                    tours={}
                    for x,y in keys(4):
                        l=h+(phi[x]+phi[y])%h
                        tours[x,y]=ear(g,x,y,W if (x,y) in ((0,1),(2,3)) else l)
                    v=len(g)
                    g.append(set())
                    j=tours[0,1][loc]
                    z=tours[2,3][loc]
                    out=ear(g,j,v,a)
                    ret=ear(g,v,z,a)
                    walk=(tours[0,1][:loc]+out+ret[1:]+tours[2,3][loc+1:]
                          +tours[0,3][::-1][1:])
                    assert circuit(g,walk)
                    assert (len(walk)-1-2*a)%h==0
                    assert any(pow(2,s,h)==(len(walk)-1)%h for s in range(100,100+h))
                    samples+=1
    print("literal two-spoke cycles and target residues",samples)


def signed():
    cases=maximum=0
    for _ in range(30000):
        a=rng.randint(1,25)
        frequent=[rng.randint(1,150)*a for _ in range(rng.randint(2,10))]
        s=min(frequent)
        d=gcd(*frequent)
        M=max(frequent)
        ways={0:[]}
        q=deque([0])
        while d%s not in ways:
            x=q.popleft()
            for y in frequent+[-j for j in frequent]:
                v=(x+y)%s
                if v not in ways:
                    ways[v]=ways[x]+[y]
                    q.append(v)
        route=ways[d%s]
        assert len(route)<s
        k=(d-sum(route))//s
        assert abs(k)<=M+1
        route=route+[s if k>=0 else -s]*abs(k)
        assert len(route)<=2*M+2 and sum(route)==d
        lo=sum(-x for x in route if x<0)
        hi=sum(x for x in route if x>0)
        assert hi==lo+d
        cases+=1
        maximum=max(maximum,len(route))
    print("signed selections",cases,"max copies used",maximum)


if __name__=="__main__":
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    test_paths()
    restriction()
    cuts()
    paired_spokes()
    signed()
    print("PASS. Finite controls only.")
