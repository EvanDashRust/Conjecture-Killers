"""Finite matching covers, contact rounding, suppressed incidences and interval tests."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng=Random(64778)
count=Counter()


def ports():
    for _ in range(480):
        s=rng.randrange(1,22)
        pairs=rng.randrange(1,20)
        n=2*pairs+s
        g=nx.cycle_graph(n)
        edges={(2*i,2*i+1) for i in range(pairs)}
        for v in range(2*pairs,n):
            possible=[u for u in g if v!=u and not g.has_edge(v,u)]
            if g.degree(v)==2 and possible:
                g.add_edge(v,rng.choice(possible))
        if min(g.degree(i) for i in range(2*pairs,n))<3:
            continue
        physical=g.copy()
        for i,j in sorted(edges):
            physical.remove_edge(i,j)
            physical.add_edges_from([(i,n+i),(i,n+j),(j,n+i),(j,n+j),(n+i,n+j)])
        assert nx.is_biconnected(physical)
        seen=set()
        verts={u for u in g if g.degree(u)>2 or u>=2*pairs}
        links=0
        eligible=True
        for u in sorted(verts):
            for v in g[u]:
                if (u,v) in seen:
                    continue
                seq=[u,v]
                while seq[-1] not in verts:
                    seq.append(next(t for t in g[seq[-1]] if t!=seq[-2]))
                for x,y in zip(seq,seq[1:]):
                    seen.add((x,y))
                    seen.add((y,x))
                end=seq[-1]
                assert end!=u
                interior=set(seq[1:-1])
                for x,y in zip(seq,seq[1:]):
                    if tuple(sorted((x,y))) in edges:
                        interior.update({n+x,n+y})
                cost=lambda x,y: 1+int(tuple(sorted((x,y))) in edges)
                necessary=(physical.degree(u)-cost(u,v)<3 or
                           physical.degree(end)-cost(end,seq[-2])<3)
                z=physical.copy()
                if interior:
                    z.remove_nodes_from(interior)
                else:
                    z.remove_edge(u,v)
                assert necessary==(min(dict(z.degree()).values())<3)
                count['endpoint necessity tests']+=1
                if not necessary:
                    eligible=False
                    count['smaller full graphs']+=1
                links+=1
        if eligible:
            s3=sum(g.degree(i)==3 for i in range(2*pairs,n))
            assert len(verts)-s+4*(s-s3)<=3*s3
            assert links<=6*s3
            count['passing configurations']+=1
        assert len(seen)==2*g.size()


def interval_seed():
    for _ in range(500):
        t=rng.randint(2,16)
        bags=[]
        for i in range(14):
            length=rng.randrange(t,t*4+1)
            a={1,2,length}
            while True:
                a.add(rng.randrange(1,length+1))
                b=sorted(a)
                if max(y-x for x,y in zip(b,b[1:]))<=t:
                    break
            bags.append(b)
        bags.sort(key=max)
        seed={0}
        for a,b in zip(bags[:8:2],bags[1:8:2]):
            part=max(([x for x in a if i<=x<i+t] for i in range(1,max(a)+1,t)),key=len)
            seed={s+x+y for s in seed for x in part for y in [1,2]}
        l,h=max(((l,h) for l in seed for h in seed if l<=h and
                  all(x in seed for x in range(l,h+1))),key=lambda x:x[1]-x[0])
        if h-l<t:
            continue
        for b in bags[8:]:
            exact={x+y for x in seed for y in b}
            l+=min(b)
            h+=max(b)
            assert all(x in exact for x in range(l,h+1))
            seed=exact
            count['seed interval advances']+=1
        p=sum(map(max,bags))
        assert (p-h)*14<=8*p and (l-sum(map(min,bags)))*14<=8*p


def cut(g,side):
    h=nx.Graph()
    h.add_nodes_from(g)
    h.add_edges_from((v,u) for v in side for u in g[v] if u not in side)
    m=nx.bipartite.maximum_matching(h,top_nodes=side)
    z=nx.bipartite.to_vertex_cover(h,m,top_nodes=side)
    assert all(m[v] in side-z for v in z-side)
    return z


def rounding():
    for _ in range(100):
        g=nx.cycle_graph(18)
        for _ in range(rng.randint(0,18)):
            g.add_edge(*rng.sample(range(18),2))
        for i in range(6):
            g.add_edge(i*3,i*3+2)
        cells=[set(range(3*i,3*i+3)) for i in range(6)]
        for _ in range(14):
            keep=rng.sample(cells,rng.randint(2,5))
            u=set.union(*keep)
            z=cut(g,u)
            w=z|u
            count['crossing covers']+=1
            count['external matched labels']+=len(z-u)
            a=set(rng.sample(sorted(w),rng.randint(1,len(w)//2)))
            t={v for x in a for v in g[x] if v in w-a}
            d=w-a-t
            f=set()
            lost=set()
            for cell in keep:
                if len(cell&a)>=len(cell&d):
                    f.update(cell)
                    minority=cell&d
                else:
                    minority=cell&a
                bad={x for x in minority if set(g[x])-cell}
                assert len(bad)<=3*len(t&cell)
                lost|=bad
            common=t|lost
            assert len(u&a)*2>=len(a)-len(t)
            assert len(u&d)*2>=len(d)-len(t)
            if not f or f==u:
                continue
            for group,side in [(f,a),(u-f,d)]:
                paid=common|(z&group)|((z-u)&side)
                assert all(x in paid or y in paid for x in group for y in g[x] if y not in group)
            assert len(cut(g,f))+len(cut(g,u-f))<=len(z)+2*len(common)
            count['two assigned covers']+=1

    # Large nontrivial cell examples at rho=1/2 and lambda=1/8.
    for u in [64,80,100,120]:
        g=nx.complete_graph(u)
        g.add_edges_from((x,u) for x in range(u//2))
        g.add_edge(u,u+1)
        c1=set(range(u//2))
        c2=set(range(u//2,u))
        assert all(len(cut(g,w))**2*64>len(w) for w in [c1,c2])
        assert cut(g,c1|c2)=={u}
        assert u>=64
        assert (u//2)**2>=u//2
        count['minimal two-cell examples']+=1


if __name__=='__main__':
    assert __debug__
    ports()
    interval_seed()
    rounding()
    for k,v in sorted(count.items()):
        print(k,v)
