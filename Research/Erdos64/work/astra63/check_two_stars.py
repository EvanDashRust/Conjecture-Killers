"""Exact controls for two_stars.md. No search over graph orders.

Each positive edge price is the length of a private chain. Parallel
entries in this representation are separate chains, never duplicate
physical edges. Large powers do not require expanding those chains.
"""
from collections import Counter
from itertools import combinations, product

assert __debug__


def power(n):
    return n>0 and n&(n-1)==0


def nextpow(n):
    return 1<<n.bit_length()


def paths(A, x, y):
    stack = [(x, 0, frozenset([x]))]
    while stack:
        v, total, seen = stack.pop()
        if v==y:
            yield total
        else:
            for w,cost in A[v]:
                if w not in seen:
                    stack.append((w,total+cost,seen|{w}))


def insert(A,x,y,k):
    A.setdefault(x,[]).append((y,k))
    A.setdefault(y,[]).append((x,k))


def circuits(E):
    A={}
    out=Counter()
    for x,y,k in E:
        if x in A and y in A:
            out.update(t+k for t in paths(A,x,y))
        insert(A,x,y,k)
    return out,A


def first(p):
    prices=sorted([2*p-1,2*p]+[2*p-2**i for i in range(1,p.bit_length())])
    coeff=Counter()
    for d in prices:
        i=(d+1)//2
        coeff[i]+=1
        if d%2:
            for j in range(i.bit_length()):
                coeff[i-2**j]+=1
    assert {i for i in coeff if coeff[i]%2}=={0}
    E=[]
    number=0

    def split(L,depth):
        nonlocal number
        a,c=number,number+1
        number+=2
        if len(L)==1:
            assert L[0]-2*depth>=3
            E.append((a,c,L[0]-2*depth))
        else:
            for part in (L[:len(L)//2],L[len(L)//2:]):
                b,d=split(part,depth+3)
                E.extend([(a,b,3),(c,d,3)])
        return a,c

    a,c=split(prices,0)
    internal,A=circuits(E)
    assert all(2*p<d<4*p for d in internal)
    assert sorted(paths(A,a,c))==prices
    assert sum(internal.values())==len(prices)*(len(prices)-1)//2
    return E,number,(a,c),prices


def base(p,adjacent):
    D=16*p
    E=16*D
    edges,number,(a,c),prices=first(p)
    v,w=number,number+1
    number+=2
    roots=[(a,c)]
    edges.extend([(v,a,1),(w,c,1)])

    def channel(d):
        nonlocal number
        l,r,s,t,u=range(number,number+5)
        number+=5
        h=(d-p-26)//2
        for i,j in product([l,r,s],[t,u]):
            edges.append((i,j,h))
        available=[]
        ends=[]
        for start,end,length in [(v,l,12),(w,r,13)]:
            ends.append(number)
            chain=[start]+list(range(number,number+5))+[end]
            number+=5
            offsets=[0,1,3,4,8,9,length]
            for x,y,i,j in zip(chain,chain[1:],offsets,offsets[1:]):
                edges.append((x,y,j-i))
                if i in (3,8):
                    available.append((x,y))
        roots.append(tuple(ends))
        return available

    B=channel(D)
    if adjacent:
        edges.append((v,w,1))
    else:
        C=channel(E)

    def shift(reserve,minimum,offset):
        big=nextpow(8*sum(l for _,_,l in edges))
        delta=big+offset-minimum
        assert big//2<delta+2<big
        x,y=reserve.pop()
        edges.append((x,y,delta+1))
        return big

    b=D-p-1
    c0=E-p-1
    if not adjacent:
        shift(C,c0,1-b)
    for i in range(1 if adjacent else 3):
        shift(B,b,-i)
        if not adjacent:
            shift(C,c0,-i)

    # Enumerate every base cycle in a fixed last-edge order. Insert the
    # edges at v last to avoid a long list of searches through dead tips.
    edges.sort(key=lambda item: v in item[:2])
    allcycles,A=circuits(edges)
    assert all(not power(k) for k in allcycles)
    assert min(allcycles)>=p
    assert min(paths(A,v,w))==(1 if adjacent else p+2)
    assert all(len(a) in (2,3) for a in A.values())
    assert len(A)==number
    residual={}
    for i,j,wgt in edges:
        if {i,j}.isdisjoint((v,w)):
            insert(residual,i,j,wgt)
    menus=[]
    for i,(x,y) in enumerate(roots):
        P=Counter(paths(residual,x,y))
        if i==0:
            assert sorted(P.elements())==prices
        else:
            assert all(vv%2==0 for vv in P.values())
        menus.append(Counter({k+2:value for k,value in P.items()}))
    for i,j in combinations(range(len(roots)),2):
        for x,y in product(roots[i],roots[j]):
            assert not any(paths(residual,x,y))
    if adjacent:
        menus.append(Counter({1:1}))
    assert sum(menus,Counter())==Counter(paths(A,v,w))
    for U,V in combinations(menus,2):
        assert any(power(a+b-1) for a,b in product(U,V))
        assert all(not power(a+b) for a,b in product(U,V))
    if not adjacent:
        for m in menus[1:]:
            for i in range(3):
                assert any(power(t+i) for t in m)
    return edges,A,allcycles,menus

def joined(G,removed=()):
    available=set(G)-set(removed)
    if not available:
        return True
    active=[next(iter(available))]
    available.remove(active[0])
    for v in active:
        for u in G[v]&available:
            active.append(u)
            available.remove(u)
    return not available


def topology(E,A):
    # Degree-two chains can be truncated at three steps for the local
    # degree/attachment condition and the biconnectivity check.
    G={i:set() for i in A}

    def link(i,j):
        assert i!=j and i not in G[j]
        G[i].add(j)
        G[j].add(i)

    for a,b,k in E:
        for _ in range(min(k-1,2)):
            i=len(G)
            G[i]=set()
            link(a,i)
            a=i
        link(a,b)
    full={i for i in G if len(G[i])==3}
    Y=set(G)-full
    assert len(Y)>=3
    assert all(len(G[i])==2 and len(G[i]&full)<=1 for i in Y)
    pool=set(full)
    while pool:
        part=[pool.pop()]
        for i in part:
            for j in G[i]&pool:
                part.append(j)
                pool.remove(j)
        assert sum(len(G[i]&full) for i in part)==2*len(part)-2
    assert all(joined(G,[i]) for i in G)
    exact_y=sum(len(v)==2 for v in A.values())+sum(k-1 for _,_,k in E)
    M=nextpow(sum(k for _,_,k in E)+2*exact_y)
    assert not power(12*M)
    return len(G),exact_y.bit_length(),M.bit_length()-1


def small_frame(n):
    # Independent replay of the ring attachment and all its replacements
    # on a cycle with one extra private path of length four.
    G={i:set() for i in range(n+3)}

    def link(i,j):
        assert i!=j and j not in G[i]
        G[i].add(j);G[j].add(i)

    def introduce():
        i=max(G)+1
        G[i]=set()
        return i

    for i in range(n):
        link(i,(i+1)%n)
    for x,y in [(0,n),(n,n+1),(n+1,n+2),(n+2,n//2)]:
        link(x,y)
    Y=[i for i in G if len(G[i])==2]
    ring=[introduce() for _ in Y]
    for i,x in enumerate(Y):
        link(x,ring[i])
        link(ring[i],ring[i-1])
    tested=0
    for j in range(len(ring)+1):
        if j:
            v=ring[j-1]
            old=list(G[v])
            del G[v]
            a,b=tuple(introduce() for _ in range(2))
            for x in old:
                G[x].remove(v)
                y=introduce()
                link(x,y);link(a,y);link(b,y)
        assert all(len(G[i])==3 for i in G)
        for deleted in combinations(G,2):
            assert joined(G,deleted)
            tested+=1
    return tested


def main():
    for p in (256,512,4096):
        for adjacent in (True,False):
            E,A,cycles,menus=base(p,adjacent)
            checks=topology(E,A)
            print("p,adjacent,channel sizes,base cycles,girth,frame data",
                  p,adjacent,[sum(m.values()) for m in menus],
                  sum(cycles.values()),min(cycles),checks)
    print("Small bare frame two-site deletions",
          sum(small_frame(n) for n in range(6,11)))
    print("OK")


if __name__ == "__main__":
    main()
