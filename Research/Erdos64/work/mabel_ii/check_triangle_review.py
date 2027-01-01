"""Independent finite reductions for finite_triangles.md and triangle_gap.md."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import ceil, floor, log2

import networkx as nx
import check_triangle_gap as screen


@lru_cache(None)
def sparse(k):
    return [sum(1<<i for i in ix) for j in range(k+1)
            for ix in combinations(range(24),j)]


def direct():
    rows=set()
    for z,cap in enumerate((18,9,8)):
        for a in range(z%2,cap+1,2):
            b=(a+3*z)//2-3
            for x in range(1,b):
                if (x-z)%2:
                    continue
                y=b-x
                for v in sparse(y):
                    rhs=11*v+2*(x-y)-6+3*z
                    if rhs<0 or rhs%5 or (rhs//5).bit_count()>x:
                        continue
                    u=rhs//5
                    n=4*u+3*a-x
                    if n%22:
                        continue
                    s=n//22
                    m=8*s-a
                    if m<max(4,s) or s<0:
                        continue
                    r=m-(m+z)//2+1
                    if 4*v==3*r-2*s+y:
                        rows.add((z,s,a,m,r,x,y,u,v))
    return rows


def permitted(j,k):
    return (j,k)!=(3,3) and 0<=k<=j and j>=3 and not any(
        2*j-k<=2**q<=3*j-2*k for q in range(2,(3*j).bit_length()+1))


def second_bound(row):
    # Enumerate directly by residual rank, minimizing the correction
    # power via lambda <= length. No need to use the |err| cutoff.
    z,s,a,m,r,x,y,u,v=row
    rank_floor=m
    for q in range(r+1):
        if q==r:
            rank_floor=min(rank_floor,max((r+1)//2,2*r-3*s))
            continue
        for w in range(s+1):
            score=max((q+1)//2,2*q-3*(s-w))
            cost=3*max(r-q,w,3)-2*w
            first=4*(cost//8+1)
            if first+score>=rank_floor:
                continue
            while first.bit_count()>2*first-cost:
                first+=4
            rank_floor=min(rank_floor,score+first)
    for deg in range((m-1)//2,rank_floor-1,-1):
        for n in range(2*deg+1,m+1):
            for k in range(max(0,s+n-m),s+1):
                power=2*n-k-deg
                if power>=4 and power%4==0 and power.bit_count()<=n-2*deg:
                    return True
    return False


def families(row):
    z,s,a,m,r,x,y,u,v=row
    possible=set()
    powers=[1<<i for i in range(1,m.bit_length())]
    for lost in range(x):
        for pieces in range(1,x-lost+1):
            for ds in combinations_with_replacement(powers,pieces):
                if sum(ds)!=u-lost:
                    continue
                for charges in product(range(1,x+1),repeat=pieces):
                    omitted2=x-lost-sum(charges)
                    if omitted2<0 or omitted2%2 or omitted2>2*min(s,lost):
                        continue
                    available=s-omitted2//2
                    def trial(i,k):
                        q=4*ds[i]+2*k-charges[i]
                        if q%3:
                            return None
                        j=q//3
                        if ds[i]<j<=2*ds[i] and permitted(j,k):
                            return j,k
                    choices=[]
                    for i in range(pieces):
                        choices.append([t for k in range(available+1)
                                        if (t:=trial(i,k)) is not None])
                    for items in product(*choices):
                        if sum(k for j,k in items)==available and sum(j for j,k in items)==m-lost:
                            possible.add(tuple(sorted(items)))
    return possible


@lru_cache(None)
def types(j,k):
    # Test all cyclic separations, including both orientations.
    ret={}
    for i in range(1,j):
        ret[i]=set()
        for x,y in product([0,1],repeat=2):
            for others in range(i):
                r=k-x-y-others
                if 0<=r<j-i:
                    ret[i].add(((i+1,x+y+others),(j-i+1,x+y+r)))
    return ret


@lru_cache(None)
def cap(t,u):
    m,n=t[0],u[0]
    # No need to compute an independent large upper bound when only the
    # trivial minimum of the orders is used in the original test.
    if screen.cross(t,u)==min(m,n):
        return min(m,n)
    ok=set()
    for a,f in types(*t).items():
        for b,g in types(*u).items():
            if any(all(permitted(i+j,k+l) for (i,k),(j,l) in product(left,right))
                   for left,right in product(f,g)):
                ok.add((a,b))
    if not ok:
        return 1
    for (i,j),(a,b) in combinations(sorted(ok),2):
        if ((i-a)%m,(j-b)%n) in ok:
            return min(m,n)
    return 2


def test_family(row,f):
    z,s,a,m,r,x,y,u,v=row
    missed=m-sum(j for j,k in f)
    for idx,pair in enumerate(f):
        j,k=pair
        high=3*j-2*k
        low=2*j-k
        d=1<<floor(log2(low))
        e=2*d-high
        b=low-d
        upper=z+3*missed
        for k2,t in enumerate(f):
            if idx!=k2:
                val=cap(pair,t)
                assert val<=screen.cross(pair,t)
                upper+=val
        if pair==(5,0) and upper<5:
            return True
        if d<8 or e>3 or b+3>d//2 or b<=0:
            continue
        if floor(9*(b-1)/4)>high-d or 2*(b+3)>=low:
            continue
        if 2*ceil(j/3)-k<b:
            continue
        qmax=min(j,upper)
        qmax-=(j-qmax)%2
        closed=0 if z==0 and j<m else k//2
        if j-qmax-2*closed-k>=b:
            return True
    return False


def raw_cases(n,k):
    records=Counter()
    for ss in combinations(range(n),k):
        rig=set(ss)
        def open_cycle(i,j,w):
            h=j-i+1
            on=sum(v in rig for v in range(i,j+1))
            return permitted(h+w,on) and permitted(n+2-h+w,k-on+(i in rig)+(j in rig))
        for tips in combinations(range(n),3):
            if not all(open_cycle(a,b,1) for a,b in combinations(tips,2)):
                continue
            records["triples"]+=1
            g=nx.cycle_graph(n)
            for i in tips:
                g.add_edge(n,i)
            h=nx.Graph()
            h.add_nodes_from(sorted(set(g)-set(tips)-{n}))
            for a,b in combinations(h.nodes,2):
                if not g.has_edge(a,b) and open_cycle(a,b,0):
                    h.add_edge(a,b)
            def match(f):
                if not f:
                    yield ()
                    return
                # Pick a vertex of least remaining degree.
                u=min(f,key=lambda v:f.degree[v])
                for v in sorted(f[u]):
                    for rest in match(f.subgraph(set(f)-{u,v})):
                        yield ((u,v),)+rest
            for ds in match(h):
                records["matchings"]+=1
                G=g.copy()
                G.add_edges_from(ds)
                assert all(a==3 for _,a in G.degree)
                bad=None
                for c in nx.simple_cycles(G):
                    if not permitted(len(c),len(set(c)&rig)):
                        bad=c
                        break
                assert bad
                q=len(set(bad)&rig)
                if (len(bad),q)==(3,3):
                    records["rigid triangle"]+=1
                    continue
                # Build all actual triangle replacements and close one simple cycle.
                steps=sorted(x for x in bad if x not in rig)
                base=len(bad)+len(steps)
                power=1<<(base-1).bit_length()
                assert base<=power<=base+len(steps)
                longer=set(steps[:power-base])
                A=nx.Graph()
                def end(u,v):
                    return (u,) if u in rig else (u,v)
                for i in G:
                    if i not in rig:
                        nx.add_cycle(A,[(i,j) for j in G[i]])
                for i,j in G.edges:
                    A.add_edge(end(i,j),end(j,i))
                ring=[]
                for i,w in enumerate(bad):
                    p=bad[i-1]
                    q=bad[(i+1)%len(bad)]
                    ring.append(end(w,p))
                    if w not in rig:
                        if w in longer:
                            r=next(y for y in G[w] if y not in {p,q})
                            ring.append(end(w,r))
                        ring.append(end(w,q))
                assert len(set(ring))==len(ring)==power and power>=4
                assert all(A.has_edge(a,b) for a,b in zip(ring,ring[1:]+ring[:1]))
                records["explicit dyadic"]+=1
    return records


def residual():
    tally=Counter()
    for g in nx.graph_atlas_g():
        if not len(g) or max(dict(g.degree).values())>3:
            continue
        basis=nx.cycle_basis(g)
        edges={tuple(sorted(e)):i for i,e in enumerate(g.edges)}
        def code(c):
            return sum(1<<edges[tuple(sorted((a,b)))] for a,b in zip(c,c[1:]+c[:1]))
        lst=[0]
        for c in basis:
            lst+=[x^code(c) for x in lst]
        sets=[]
        for x in lst:
            sites=set()
            for e,j in edges.items():
                if x>>j&1:
                    sites.update(e)
            sets.append((2*x.bit_count(),sum(1<<j for j in sites)))
        for mask in range(1<<len(g)):
            poly=0
            for tot,sites in sets:
                poly^=1<<(tot-(sites&mask).bit_count())
            # Divide multiplicity by evaluating P at 1+t over F2.
            tr=0
            for j in range(poly.bit_length()):
                if not poly>>j&1:
                    continue
                idx=j
                while True:
                    tr^=1<<idx
                    if not idx:break
                    idx=(idx-1)&j
            q=len(basis)
            lower=max((q+1)//2,2*q-3*mask.bit_count())
            assert not (tr & ((1<<lower)-1))
            tally["valuation cases"]+=1
            if q and tr and ((tr&-tr).bit_length()-1)==lower:
                tally["positive rank sharp"]+=1
    return tally


if __name__=="__main__":
    independent=direct()
    assert independent==set(screen.first())
    accepted=[u for u in sorted(independent) if second_bound(u)]
    assert accepted==sorted(u for u in independent if screen.second(u))
    cnt=0
    final=[]
    for u in accepted:
        fs=families(u)
        assert fs==set(screen.top_rows(u))
        cnt+=len(fs)
        for f in sorted(fs):
            if not test_family(u,f):
                final.append((u[3],u[1],f))
    print("24-bit row check",len(independent),"second valuation",len(accepted),
          "families",cnt,"last cases",final)
    assert final==[(8,3,((7,3),)),(14,4,((13,4),))]
    for n,k in [(7,3),(13,4)]:
        totals=raw_cases(n,k)
        assert totals["explicit dyadic"]==totals["matchings"]==(26 if n==13 else 0)
        print(n,sorted(totals.items()))
    print(sorted(residual().items()))
    assert 2*1023**4095<1024**4095
    assert 22-262144 < -63*4096
