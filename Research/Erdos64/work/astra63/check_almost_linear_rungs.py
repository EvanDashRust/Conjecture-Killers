"""Finite controls for the rung promotion proof. No asymptotic verification."""
from collections import defaultdict, Counter
from random import Random
from math import factorial


def edge(a,b):
    return tuple(sorted((a,b)))


def rail_order(order,tape):
    return [(tape,i) for i in order]


def chains(order):
    return [edge(i,j) for i,j in zip(order,order[1:])]


def components(edges):
    g=defaultdict(list)
    for a,b in edges:
        g[a].append(b)
        g[b].append(a)
    assert all(len(v)==2 for v in g.values())
    rem=set(g)
    C=[]
    while rem:
        x=min(rem);order=[x];rem.remove(x)
        y=g[x][0]
        while y!=x:
            assert y in rem
            rem.remove(y)
            z=next(w for w in g[y] if w!=order[-1])
            order.append(y)
            y=z
        C.append(order)
    return C


def sizes(edges):
    out=[]
    for c in components(edges):
        n=sum(a[0]!=b[0] for a,b in zip(c,c[1:]+c[:1]))
        assert n>0 and n%2==0
        out.append(n)
    return sorted(out)


def verify_links(edges,P,Q):
    C=components(edges)
    marks={v:i for i,c in enumerate(C) for v in c}
    active={a[1] for a,b in edges if a[0]!=b[0]}
    total=0
    for z,cyclic in ((P,True),(Q,False)):
        idx=[j for j,v in enumerate(z) if v[1] in active]
        gaps=list(zip(idx,idx[1:]))
        if cyclic:gaps.append((idx[-1],idx[0]+len(z)))
        for i,j in gaps:
            path=(z+z)[i:j+1]
            states={e in edges for e in chains(path)}
            assert len(states)==1
            if marks[path[0]]!=marks[path[-1]]:
                assert states=={False}
                assert not any(p in marks for p in path[1:-1])
                total+=1
    return total


def construct(groups,desired,rng):
    # P matches alternate pairs within each requested circuit, Q the other
    # pairs. Reordering whole pairs creates specified free gaps.
    n=sum(map(len,groups));tapes=[];edges=set()
    for flag in (0,1):
        mates={}
        for g in groups:
            z=g[flag:]+g[:flag]
            for i,j in zip(z[::2],z[1::2]):
                mates[i]=j;mates[j]=i
                edges.add(edge((flag,i),(flag,j)))
        unused=set(range(n));chunks=[]
        for a,b in desired[flag]:
            block=[mates[a],a,b,mates[b]]
            assert len(set(block))==4 and set(block)<=unused
            unused.difference_update(block)
            chunks.append(block)
        while unused:
            i=min(unused);j=mates[i]
            unused.remove(i);unused.remove(j)
            chunks.append([i,j])
        rng.shuffle(chunks)
        tape=rail_order([i for a in chunks for i in a],flag)
        tapes.append(tape)
    edges.update(edge((0,i),(1,i))for i in range(n))
    return edges,tapes


def install(trial,rng):
    # One large circuit is used two or more times with adequate spacing,
    # alternating with different small circuits. Open arcs can remove one
    # or three consecutive rungs, exposing one P and one Q tip.
    H=16
    t=2+rng.randrange(4)
    N=48*t
    groups=[list(range(N))]
    for i in range(t):
        groups.append(list(range(N+H*i,N+H*(i+1))))
    E0=sorted(map(len,groups));total=sum(E0)
    visits=[];drop=[]
    for i in range(t):
        for first in (48*i,N+H*i):
            w=rng.choice((1,3))
            j=first+rng.randrange(5)
            a=j+(j%2==0)
            # In increasing logical order from odd a, the next paired gap
            # is Q, then P, so the first exposed tip is P and last is Q.
            visits.append((a,a+w-1))
            items=[(0,a)]
            for r in range(w):
                v=a+r
                items.append((1-(r%2),v))
                if r+1<w:items.append((1-(r%2),v+1))
            drop.extend(chains(items))
    desired=[[],[]]
    for i in range(len(visits)):
        j=(i+1)%len(visits)
        side=i%2
        desired[side].append((visits[i][side],visits[j][side]))
    E,(P,Q)=construct(groups,desired,rng)
    assert sizes(E)==E0
    before=verify_links(E,P,Q)
    assert set(drop)<=E
    E.difference_update(drop)
    for side,z in enumerate((P,Q)):
        for a,b in desired[side]:
            a,b=(side,a),(side,b)
            assert z.index(b)==z.index(a)+1
            assert edge(a,b) not in E
            E.add(edge(a,b))
    after=verify_links(E,P,Q)
    S=sizes(E)
    assert min(S)>=1.5*H
    lost=sum(b-a+1 for a,b in visits)
    assert sum(S)==total-lost
    assert lost<=6*t
    return t,len(S),before,after


def main():
    rng=Random(123456);C=Counter()
    for trial in range(500):
        t,k,before,after=install(trial,rng)
        C[t,k]+=1
    print("Repeated large-circuit visits, output component count, trials")
    for e,k in sorted(C.items()):print(*e,k)
    assert factorial(12)*3**13<2**51
    h=2**128
    assert h>=2*10**20*2**51
    for j in range(500):
        assert (j+1)**12*2**j <= 2**51*3**j
        assert h*3**j>=200*(j+1)**2*2**j
    print("Bin-size and rectangle floors passed")
    print("No asymptotic exponent or recursive bound inferred from these tests")


if __name__=="__main__":main()
