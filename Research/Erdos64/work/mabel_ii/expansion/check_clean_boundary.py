"""Local inequalities for inherited shortest paths. Physical fixtures only."""
from collections import Counter
from itertools import combinations,combinations_with_replacement
from random import Random
import networkx as nx
T=Counter()


def data(g,o):
    d=nx.single_source_shortest_path_length(g,o)
    p={x:{y for y in g[x] if d[y]<d[x]} for x in g}
    dom={}
    for v in sorted(g,key=d.get):
        dom[v]={v}
        if v!=o:
            dom[v]|=set.intersection(*(dom[x] for x in p[v]))
    top=lambda nodes:max(nodes,key=d.get)
    j={v:d[v]-d[top(dom[v]-{v})] for v in g if v!=o}
    assert not set(j.values())&{2,4,8}
    deep=[{v,w} for v,w in g.edges if d[v]==d[w] and d[v]-d[top(dom[v]&dom[w])]>2]
    tri=[set(t) for t in nx.enumerate_all_cliques(g) if len(t)==3]
    return d,p,dom,j,{v for v in j if j[v]>=5},deep+tri


def local(g,K,closed,info):
    d,p,dom,j,_,_=info
    ch={v:set() for v in K}
    for v in K:
        if len(p[v])==1 and p[v]<=K:
            ch[next(iter(p[v]))].add(v)
    q={a:len(v) for a,v in ch.items()}
    D=sum(max(0,x-1) for x in q.values())
    assert sum(t==0 for t in q.values())==len(K)-sum(q.values())+D
    count=0
    for a,u in ch.items():
        b=q[a]
        if b<2:continue
        branch={w:v for v in u for w in ch[v]}
        W=set(branch)
        w=len(W)
        DA=sum(max(0,q[v]-1) for v in u)
        assert w<=b+DA
        Wc=W&closed
        adj={x:Wc&set(g[x]) for x in Wc}
        groups=[]
        for v in closed:
            sites=p[v]&Wc
            if len(sites)<2:continue
            assert j[v]==3 and a in dom[v] and d[v]==d[a]+3
            assert len({branch[x] for x in sites})==len(sites)
            groups.append(sites)
        m2=sum(len(V)==2 for V in groups)
        hits=Counter(x for m in groups for x in m)
        f=sum(hits[x]+len(adj[x])>=2 for x in Wc)
        heavy={x for x in Wc if len(adj[x])>=2}
        F=len(heavy)
        assert len({branch[x] for x in heavy})==F
        assert all(len(adj[x]&heavy)<=1 for x in heavy)
        chosen={min(adj[x]-heavy) for x in heavy}
        assert len({branch[x] for x in chosen|heavy})==2*F
        P=0
        for V in groups:
            assert sum(bool(adj[x]) for x in V)<=1
            if len(V)>=3:
                assert V.isdisjoint(chosen)
                P+=any(len(adj[x])==1 for x in V)
        assert f<=m2+F+P and 2*F+3*P<=w
        assert len(groups)<=w and P<=2*b-3
        assert 81*(f-m2)<=54*(b-1)+26*DA
        T["positive"]+=f>m2
        T["large"]+=P
        T["heavy"]+=F
        T["groups"]+=len(groups)
        T["stars"]+=1
        count+=w
    assert count<=3*D
    return q,D


def regions(g,o,rng):
    info=data(g,o)
    d,p,dom,j,X,bad=info
    pool=sorted(v for v in g if g.degree(v)>=3 and v not in X)
    T["roots"]+=1
    def subsets():
        if len(pool)<=7:
            for i in range(1,len(pool)+1):
                yield from combinations(pool,i)
        elif pool:
            yield pool
            for _ in range(18):
                yield rng.sample(pool,rng.randint(1,len(pool)))
    for row in subsets():
        S=set(row)
        closed=S.union(*(set(g[x]) for x in S))
        if closed&X or any(h<=closed for h in bad):continue
        B=closed-S
        K=set(closed)
        for v in B:
            for _ in range(2):
                if len(p[v])!=1:break
                v=next(iter(p[v]));K.add(v)
        q,D=local(g,K,closed,info)
        t=sum(len(p[v]&closed)==1 and len(p[v])>=2 for v in B)
        assert all(q[a]>0 for a in K-closed)
        assert D<=81*len(B)
        assert len(S)<=7*D+t<=568*len(B)
        T["regions"]+=1
        T["extra"]+=len(K-closed)
        T["partial"]+=t
        T["cut"]+=len(list(nx.edge_boundary(g,S)))>len(B)


def add_ok(g,x,y,upper=7):
    if x==y or g.has_edge(x,y):return False
    return not any(len(w) in (3,4,8,16,32) for w in nx.all_simple_paths(g,x,y,cutoff=upper))


def row(widths,L,J):
    g=nx.Graph()
    w=1+len(widths)
    for u,v in enumerate(widths,start=1):
        g.add_edge(0,u)
        for _ in range(v):
            g.add_edge(u,w);w+=1
    for x,y in L:
        if not add_ok(g,x,y):return
        g.add_edge(x,y)
    for group in J:
        g.add_node(w)
        for x in group:
            if not add_ok(g,x,w):return
            g.add_edge(x,w)
        w+=1
    info=data(g,0)
    assert not (info[-1] or info[-2])
    local(g,set(g),set(g),info)
    T["rows"]+=1
    return g


def local_rows():
    # Up to four W sites. Eliminate repeated pairs inside groups
    # first, since they would already give a square.
    for b in range(2,5):
        for widths in combinations_with_replacement(range(1,4),b):
            n=sum(widths)
            if n>4:continue
            lab={1+b+i:x for i,x in enumerate(v for v,k in enumerate(widths) for _ in range(k))}
            poss=[g for k in range(2,b+1) for g in combinations(lab,k)
                  if len(set(lab[x] for x in g))==k]
            Ls=[g for g in poss if len(g)==2]
            def rows(g,i):
                if i==len(poss):
                    allowed=[e for e in Ls if not any(set(e)<=set(z) for z in g)]
                    for nL in range(len(allowed)+1):
                        for L in combinations(allowed,nL):row(widths,L,g)
                    return
                rows(g,i+1)
                if all(len(set(z)&set(poss[i]))<=1 for z in g):
                    rows(g+[poss[i]],i+1)
            rows([],0)
    for b in range(3,30):
        labels=list(range(1+b,1+2*b))
        assert row([1]*b,[(labels[0],x) for x in labels[1:]],[]) is not None
        assert row([1]*b,[(labels[0],labels[-1])],[tuple(labels[:-1])]) is not None
    assert row([1]*4,[(5,6),(6,7),(7,8)],[]) is not None
    assert row([2,2],[(3,5),(4,6)],[(3,6)]) is None
    assert row([1,1,1],[(4,5),(5,6)],[(4,6)]) is None
    assert row([2,2],[],[(3,5),(4,6)]) is None


def main():
    rng=Random(20270101)
    for b in range(5,250):
        for H in range(10*b):
            m=b//2
            assert min(27*(b+m+H),81*(m+2*b-3))<=54*(b-1)+26*H
            T["arithmetic"]+=1
    local_rows()
    for g in nx.graph_atlas_g():
        if len(g)<4 or not nx.is_connected(g): continue
        if any(len(c)==4 for c in nx.simple_cycles(g,length_bound=4)):continue
        if max(dict(g.degree()).values())<3:continue
        T["atlas"]+=1
        for root in g:regions(g,root,rng)
    for i in range(175):
        n=rng.randrange(10,33)
        g=nx.Graph()
        for v in range(1,n):
            g.add_edge(rng.randrange(v) if i%3 else (v-1)//3,v)
        for _ in range(10):
            a,b=rng.sample(range(n),2)
            if add_ok(g,a,b,n):g.add_edge(a,b)
        assert max(nx.core_number(g).values())<=2
        for root in rng.sample(range(n),4):regions(g,root,rng)
    for k,v in sorted(T.items()):
        print(k,v)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
