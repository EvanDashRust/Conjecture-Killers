"""Finite controls for the edit ratio, surviving windows and the folded cell wave.

Run python -B expander_ring_checks.py. The graphs need not be dyadic-free.
Only consequences before the final dyadic or numerical tests are checked.
"""
from itertools import pairwise
from random import Random

import networkx as nx


def edge(a, b):
    return (a,b) if a < b else (b,a)


def cycle_edges(vertices):
    return {edge(a,b) for a,b in pairwise(vertices+[vertices[0]])}


def cycles(graph):
    def visit(path):
        last = path[-1]
        for w in sorted(graph[last]):
            if w == path[0] and len(path)>=3 and path[1]<last:
                yield cycle_edges(path)
            elif w>path[0] and w not in path:
                yield from visit(path+[w])
    return [
        c for a in sorted(graph) for c in visit([a])]


def rank(rows):
    basis={}
    for row in rows:
        x=set(row)
        while x:
            p=max(x)
            if p not in basis:
                basis[p]=x
                break
            x^=basis[p]
    return len(basis)


def random_graph(rng):
    n=rng.randint(5,8)
    X=nx.Graph()
    X.add_nodes_from(range(n))
    H=X.copy()
    for i in range(1,n):
        j=rng.randrange(i)
        H.add_edge(i,j)
        X.add_edge(i,j)
    for i in range(n):
        for j in range(i):
            z=rng.randrange(10)
            if z<4:
                X.add_edge(i,j)
            if z<2:
                H.add_edge(i,j)
    return X,H


def wave():
    rng=Random(750270)
    total=folds=rounds=exposed=0
    for _ in range(800):
        X,H=random_graph(rng)
        gen=cycles(X)
        dim=len(X.edges)-len(X)+1
        s=next(t for t in range(3,len(X)+1)
               if rank([c for c in gen if len(c)<=t])==dim)
        B={v for v in H if X.degree(v)>H.degree(v) or rng.randrange(3)}
        L=nx.Graph()
        L.add_nodes_from(B)
        for a in sorted(B):
            for b in sorted(B):
                if a>b and not nx.has_path(L,a,b):
                    p=nx.shortest_path(H,a,b)
                    if len(p)<=s+1:
                        L.add_edges_from(pairwise(p))
        assert len(L.edges)<=s*len(B)
        for a,b in X.edges:
            if not H.has_edge(a,b):
                assert nx.has_path(L,a,b)
        saved={edge(a,b) for a,b in L.edges}
        assert rank([c for c in cycles(H) if len(c-saved)<=s])==len(H.edges)-len(H)+1
        total+=1
        for group in nx.connected_components(L):
            contacts=sorted(B & group)
            if len(contacts)<2:
                continue
            rng.shuffle(contacts)
            cut=rng.randrange(1,len(contacts))
            A,D=set(contacts[:cut]),set(contacts[cut:])
            for U in nx.connected_components(H.subgraph(set(H)-A-D)):
                x,y=-1,-2
                ren=lambda v:x if v in A else y if v in D else v
                e=edge(x,y)
                J=nx.Graph([e])
                J.add_nodes_from(U)
                J.add_edges_from((ren(a),ren(b)) for a,b in H.edges
                                 if a in U or b in U)
                if not nx.is_biconnected(J):
                    continue
                folds+=1
                cheap={e}|{edge(ren(a),ren(b)) for a,b in saved if a in U or b in U}
                cjs=cycles(J)
                short=[c for c in cjs if len(c-cheap)<=s]
                assert rank(short)==len(J.edges)-len(J)+1
                all_edges={edge(a,b) for a,b in J.edges}
                reached={e}
                j=0
                while reached!=all_edges:
                    sites=set().union(*reached)
                    frontier=sites & set().union(*(all_edges-reached))
                    extension=set().union(*(c for c in short if c&reached))
                    assert 4*len(extension-reached)>=len(frontier)>0
                    reached|=extension
                    j+=1
                    rounds+=1
                    witnessed=set().union(*(c for c in cjs if e in c and len(c-cheap)<=j*s))
                    assert reached<=witnessed
                    exposed+=len(reached)
    assert folds and rounds
    print("forest fold rounds witnessed",total,folds,rounds,exposed)


def windows():
    rng=Random(7556)
    total=changes=0
    for _ in range(1000):
        n=rng.randint(18,120)
        old=list(range(n))
        es=cycle_edges(old)
        W=rng.randint(2,9)
        blocks=[]
        pos=0
        while pos<n:
            q=min(n,pos+rng.randint(1,W))
            if rng.randrange(7):
                block={edge(j,(j+1)%n) for j in range(pos,q)}
                blocks.append((block,n+pos))
            pos=q
        last=old[:]
        for _ in range(rng.randint(1,6)):
            if len(last)<8:
                break
            a=rng.randrange(len(last))
            last=last[a:]+last[:a]
            k=rng.randint(1,len(last)//3)
            last=last[k:]
            if rng.randrange(2):
                new=rng.randrange(n,n*2)
                if new not in last:
                    last.append(new)
            if rng.randrange(2):
                stop=rng.randrange(1,len(last))
                last[:stop]=last[:stop][::-1]
            f=cycle_edges(last)
            t=len(f-es)
            J=sum(len(b) for b,y in blocks)
            assert sum(bool(b&f and b-f) for b,y in blocks)<=2*t
            usable=[(min(b),y) for b,y in blocks if b<=f and y not in last]
            assert W*(len(usable)+3*t)>=J-(n-len(last)+t)
            h=last[:]
            for (u,v),y in usable:
                i=h.index(u)
                if h[(i+1)%len(h)]==v:
                    h.insert(i+1,y)
                else:
                    assert h[i-1]==v
                    h.insert(i,y)
                changes+=1
            assert len(set(h))==len(h)==len(last)+len(usable)
            total+=1
    print("window stages and actual independent insertions",total,changes)


def growth():
    # Direct, interleaving, interruption, ordinary and mixed lower margins.
    for r in (100,170,3000):
        for scale in range(1,50):
            A=100*r*scale
            d=100*r*A
            b=10**4*d
            R=10**9*d
            for u,v in ((A,6*r),(2*d,4*r),(20*d,8*r),
                        (2*b,5*r),(R-b-1202*d,6*r)):
                assert u>=v*scale
    # Sparse exponents measured in units of delta. For 4<x,
    # g=x-1 and all costs are strictly smaller.
    for i in range(1,500):
        x=4+i/100
        assert max(3,2,(x+2)/2)<x-1
        assert 1<x/2
    print("edit margins and powers ok")


def ladder():
    count=0
    for k in range(3,21):
        rungs=[edge(i,i+k) for i in range(k)]
        e=rungs[0]
        full=[cycle_edges(list(range(i,j+1))+list(range(j+k,i+k-1,-1)))
              for i in range(k) for j in range(i+1,k)]
        local=[c for c in full if len(c)<=4]
        reached={e}
        for j in range(1,k):
            reached|=set().union(*(c for c in local if c&reached))
            cert=set().union(*(c for c in full if e in c and len(c)<=4*j))
            assert reached<=cert and reached.intersection(rungs)==set(rungs[:j+1])
            count+=1
    print("ladder marker rounds",count)


def triples():
    count=0
    for left in range(3):
        for right in range(3):
            for x in range(1,5):
                for y in range(1,5):
                    H=nx.cycle_graph(6)
                    A={6+i for i in range(x)}
                    D={12+i for i in range(y)}
                    for kind,base,mid in ((left,6,0),(right,12,3)):
                        v=list(range(base,base+6))
                        if kind:
                            v[-kind:]=list(range(mid,mid+kind))
                        else:
                            H.add_edge(base+5,mid)
                        H.add_edges_from(cycle_edges(v))
                    V=set(H)-A-D
                    U=nx.node_connected_component(H.subgraph(V),1)
                    targets=nx.Graph()
                    red=lambda v:-1 if v in A else -2 if v in D else v
                    targets.add_edges_from((red(a),red(b)) for a,b in H.edges
                                           if a in U or b in U)
                    targets.add_edge(-1,-2)
                    assert nx.is_biconnected(targets)
                    count+=1
    print("proper triple cores",count)


if __name__=="__main__":
    wave()
    ladder()
    triples()
    windows()
    growth()
