"""Full-edge normal trail controls, including high-degree internal visits."""
from collections import Counter
from functools import lru_cache
from check_independent_roots import data, formulas, p2

assert __debug__
counts=Counter()


def contains(p,q):
    return any(p[i:i+len(q)] in (q,q[::-1]) for i in range(len(p)-len(q)+1))


def split(p,prescribed):
    units=[]
    i=0
    while i<len(p)-1:
        match=next((q for q in prescribed if p[i:i+len(q)] in (q,q[::-1])),None)
        j=i+len(match)-1 if match else i+1
        units.append(p[i:j+1])
        i=j
    pieces=[]
    current=units[0]
    for q in units[1:]:
        assert current[-1]==q[0]
        if set(current).intersection(q[1:]):
            pieces.append(current)
            current=q
        else:
            current+=q[1:]
    pieces.append(current)
    assert all(len(q)==len(set(q)) for q in pieces)
    assert sum(len(q)-1 for q in pieces)==len(p)-1
    assert len(pieces)-1<=len(p)-len(set(p))
    for q in prescribed:
        if contains(p,q):assert any(contains(piece,q) for piece in pieces)
    return pieces


def all_edge_systems(n,E):
    # Enumerate the transitions directly without a forest or marking test.
    from itertools import product
    from check_independent_roots import local
    lists=[[] for i in range(n)]
    for j,(x,y) in enumerate(E):
        lists[x].append(j);lists[y].append(j)
    for choices in product(*(list(local(v)) for v in lists)):
        mate={}
        for v,P in enumerate(choices):
            for x,y in P:
                mate[v,x]=y;mate[v,y]=x
        unused=set(range(len(E)))
        paths=[]
        for v,row in enumerate(lists):
            for j in row:
                if j not in unused or (v,j) in mate:continue
                p=[v];t=j
                while True:
                    x,y=E[t]
                    unused.remove(t)
                    p.append(x+y-p[-1])
                    if (p[-1],t) not in mate:break
                    t=mate[p[-1],t]
                paths.append(tuple(p))
        if not unused:
            yield paths


def host(n,E,prescribed):
    g=data(n,E)
    roots={v for v in range(n) if len(g[v])%2==0}
    assert all(not roots.intersection(g[v]) for v in roots)
    assert all(x[0] in roots and x[-1] in roots and x[0]<x[-1] for x in prescribed)
    s=max(0,len(roots)-1)
    sigma=sum(max(0,len(j)-3) for j in g)
    samples=list(all_edge_systems(n,E))
    counts["full trail systems"]+=len(samples)
    for swap in (False,True):
        raw=trimmed=0
        for bits in range(1<<len(prescribed)):
            desired={w for i,w in enumerate(prescribed) if bits>>i&1}
            _,_,M=formulas(roots,desired,swap)

            @lru_cache(None)
            def scalar(w):
                return int(not w or p2(len(w)+swap))

            @lru_cache(None)
            def amounts(P):
                w=P[1:-1];d=len(w)
                unmarked=scalar(w)
                marked=double=0
                for i in range(2,d+1):
                    marked^=M(w[:i][::-1])*scalar(w[i:])
                    marked^=M(w[d-i:])*scalar(w[:d-i])
                    for j in range(i,d-1):
                        double^=M(w[:i][::-1])*scalar(w[i:j])*M(w[j:])
                return unmarked,marked,double

            r=t=0
            for paths in samples:
                unfiltered=1
                poly=1
                for P in paths:
                    a,b,c=amounts(P)
                    unfiltered&=a^b^c
                    if len(P)!=len(set(P)):
                        a=0
                    poly=(poly*a)^((poly*b)<<1)^((poly*c)<<2)
                r^=unfiltered
                t^=(poly&((1<<(s+1))-1)).bit_count()%2
                if poly&((1<<(s+1))-1):
                    repeated=sum(len(P)-len(set(P)) for P in paths)
                    assert repeated<=sigma+2*s
                    if repeated:
                        counts["surviving repeated systems"]+=1
                        pieces=[q for P in paths for q in split(P,prescribed)]
                        assert len(pieces)<=len(paths)+sigma+2*s
            assert r==t==int(bits==0)
            raw^=r
            trimmed^=t
        assert raw==trimmed==1
        counts["joint marker tests"]+=1


def main():
    host(7,[(0,i) for i in range(1,7)],[])
    tree=[(0,1),(1,2),(0,3),(0,4),(0,5),(1,6),(2,7),(2,8),(2,9)]
    host(10,tree,[(0,1,2)])
    # Pentagon with triangles at sites 0 and 2; these are the only
    # even roots after one leaf is added to each remaining bivalent.
    E=[(i,(i+1)%5) for i in range(5)]
    E.extend([(0,5),(5,6),(6,0),(2,7),(7,8),(8,2)])
    E.extend((x,9+i) for i,x in enumerate((1,3,4,5,6,7,8)))
    host(16,E,[(0,1,2)])
    host(16,E,[(0,4,3,2)])
    # Four bivalent roots around a common degree-five center.
    E=[(0,i) for i in range(1,6)]+[(i,i+5) for i in range(1,5)]
    host(10,E,[(1,0,2),(3,0,4)])
    print(sorted(counts.items()))
    print("OK")


if __name__=="__main__":
    main()
