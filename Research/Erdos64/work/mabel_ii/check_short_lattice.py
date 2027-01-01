"""Signed circuit certificates at the local length bound."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

import networkx as nx

rng=Random(646464)
tally=Counter()


def edge(a,b):
    return (a,b) if a<b else (b,a)


def eliminate(rows):
    reduced={}
    for s in rows:
        while s:
            k=s.bit_length()-1
            if k not in reduced:
                reduced[k]=s
                break
            s^=reduced[k]
    return len(reduced)


def shortcut(T,w,extra):
    es=sorted(w)
    ids={e:i for i,e in enumerate(es)}
    k=len(ids)
    for e in sorted(extra):
        ids[e,"extra"]=k
        k+=1
    edgeprices=[w[e] for e in es]+[extra[e] for e in sorted(extra)]
    G=nx.Graph()
    G.add_nodes_from(T)
    for e in es:
        G.add_edge(*e,weight=w[e])

    def weight(p):
        return sum(w[edge(a,b)] for a,b in zip(p,p[1:]))

    def vector(p):
        return [ids[edge(a,b)] for a,b in zip(p,p[1:])]

    @lru_cache(None)
    def alt(e,f):
        a,b=e
        G.remove_edge(*e)
        if f is not None:
            G.remove_edge(*f)
        p=nx.shortest_path(G,a,b,weight="weight")
        G.add_edge(*e,weight=w[e])
        if f is not None:
            G.add_edge(*f,weight=w[f])
        return p
    diameter=max(d for _,row in nx.all_pairs_dijkstra_path_length(G) for d in row.values())
    reach=max(weight(alt(e,f)) for e in es for f in es if e!=f)
    W=max(edgeprices)
    limit=max(2*reach,reach+W,2*diameter+min(W,diameter))
    records={}
    def cycle(p,replace=None):
        assert p[0]==p[-1] and len(p)>=4
        assert len(set(p[:-1]))==len(p)-1 and nx.is_simple_path(G,p[:-1])
        assert G.has_edge(*p[-2:])
        v=vector(p)
        if replace:
            v[v.index(ids[replace])]=ids[replace,"extra"]
        assert sum(edgeprices[j] for j in v)<=limit
        records[sum(1<<j for j in v)]=1
        tally["actual cycles"]+=1
        return v

    def check(target,terms):
        out=Counter()
        for a,seq in terms:
            for e in seq:
                out[e]+=a
        assert not any(out[j]-2*target.count(j) for j in range(k))

    def signed(a,op):
        return [(a*d,c) for d,c in op]

    for e in es:
        x,y=e
        P=alt(e,None)
        length=weight(P)
        assert length<=reach
        old=cycle(P+[x])
        ears=[]
        for f in zip(P,P[1:]):
            t=edge(*f)
            A=alt(e,t)
            j=P.index(f[0])
            at=[(i,P.index(v)) for i,v in enumerate(A) if v in P]
            left,right=next((a,b) for a,b in zip(at,at[1:]) if a[1]<=j<b[1])
            i,u=left
            k2,v=right
            ears.append((u,v,A[i:k2+1]))

        def sub(u,v,a):
            assert u<v and a[0]==P[u] and a[-1]==P[v]
            assert not(set(a[1:-1])&set(P))
            interval=P[u:v+1]
            assert weight(a)-weight(interval)<=reach-length
            local=cycle(a+interval[-2::-1])
            swap=cycle(P[:u]+a+P[v+1:]+[x])
            expr=[(1,old),(1,local),(-1,swap)]
            check(vector(interval),expr)
            return expr

        # All overlaps including those not needed in a minimal cover.
        def overlap(L,R):
            u,v,a=L
            l,r,b=R
            assert u<l<v<r
            left=sub(*L)
            right=sub(*R)
            meet=set(a)&set(b)
            if not meet:
                tally["disjoint crossings"]+=1
                loop=a+P[v+1:r+1]+b[-2::-1]+P[l-1:u:-1]+[P[u]]
                expr=[left[1],right[1],(-1,cycle(loop))]
            else:
                tally["intersecting crossings"]+=1
                z=next(v for v in a if v in meet)
                i,j=a.index(z),b.index(z)
                def simple(p):
                    path=[]
                    for v in p:
                        if v in path:
                            path=path[:path.index(v)+1]
                        else:
                            path.append(v)
                    return path
                cap=simple(b[:j]+a[i:])
                hull=simple(a[:i]+b[j:])
                gaps=(weight(a)-weight(P[u:v+1]),weight(b)-weight(P[l:r+1]))
                assert weight(hull)-weight(P[u:r+1])>=max(gaps)
                assert weight(cap)-weight(P[l:v+1])<=min(gaps)
                expr=sub(l,v,cap)
            check(vector(P[l:v+1]),expr)
            return expr

        ears.sort()
        for a,b in combinations(ears,2):
            if a[0]<b[0]<a[1]<b[1]:
                overlap(a,b)
        family=[]
        at=0
        while at<len(P)-1:
            fix=max((a for a in ears if a[0]<=at<a[1]),key=lambda x:x[1])
            family.append(fix)
            at=fix[1]
        expr=[(2,old)]
        for i,a in enumerate(family):
            expr+=signed(-1,sub(*a))
            if i and family[i-1][1]>a[0]:
                expr+=overlap(family[i-1],a)
        check([ids[e]],expr)
        assert sum(abs(q) for q,_ in expr)<=6*(len(P)-1)-1
        tally["doubled"]+=1
        if e in extra:
            altcycle=cycle(P+[x],e)
            check([ids[e,"extra"]],[(2,altcycle),(-2,old)]+expr)
            expr2=[(q,[ids[e,"extra"] if j==ids[e] else j for j in c]) for q,c in expr]
            assert all(sum(edgeprices[j] for j in c)<=limit for _,c in expr2)
            check([ids[e,"extra"]],expr2)
            tally["doubled"]+=1
    # Fill the remaining binary quotient via tight edges.
    tree=nx.single_source_dijkstra_path(G,0)
    taken={edge(*p[-2:]) for p in tree.values() if len(p)>1}
    for e in set(es)-taken:
        x,y=e
        if nx.shortest_path_length(G,x,y,weight="weight")<w[e]:
            path=nx.shortest_path(G,x,y,weight="weight")
        else:
            a=tree[x]
            b=tree[y]
            j=0
            while j+1<min(len(a),len(b)) and a[j+1]==b[j+1]:
                j+=1
            path=a[j:][::-1]+b[j+1:]
        cycle(path+[x])
    assert eliminate(records)==k-len(T)+1
    tally["full lattice"]+=1


def critical():
    # Both completions have high enough connectivity; long chords of a
    # cheap path give literal crossing and meeting bypasses.
    for i in range(72):
        g=nx.complete_graph(8)
        w={e:80 for e in g.edges}
        for j in range(6):
            w[j,j+1]=2
        # Center 7 offers repeated ear ties, then perturb them.
        for j in range(7):
            w[j,7]=10+rng.randint(-4,4)
        w[0,4]=rng.randint(8,19)
        w[2,6]=rng.randint(8,19)
        shortcut(g,w,{(0,6):123})
    for k in range(3,9):
        g=nx.Graph()
        m=2*k+1
        for i in range(m):
            for j in range(4):
                for l in range(4):
                    g.add_edge(4*i+j,4*((i+1)%m)+l)
        assert nx.diameter(g)==k
        # The only ways in which two lost edges can affect routes use
        # one or two vertices in the common intermediate classes.
        for e in list(g.edges):
            for f in list(g.edges):
                if e==f:
                    continue
                g.remove_edge(*e)
                g.remove_edge(*f)
                assert nx.shortest_path_length(g,*e)==3
                g.add_edge(*e)
                g.add_edge(*f)
        possible={0}
        for steps in range(1,m+1):
            possible={(res+move)%m for res in possible for move in (-1,1)}
            if steps%2==1:
                assert (0 in possible)==(steps==m)
        tally["sharp blowups"]+=1


if __name__=="__main__":
    for g in nx.graph_atlas_g():
        if len(g)<4 or min(dict(g.degree).values())<3 or nx.edge_connectivity(g)<3:
            continue
        tally["atlas"]+=1
        tally["vertex cut below three"]+=nx.node_connectivity(g)<3
        for mode in range(3):
            w={edge(*e):(1 if mode==0 else rng.randint(1,18)) for e in g.edges}
            extra={e:v+rng.randint(1,12) for e,v in w.items() if mode==2 and rng.randrange(2)}
            shortcut(g,w,extra)
    critical()
    assert tally["disjoint crossings"] and tally["intersecting crossings"]
    print("short-cycle integer span",sorted(tally.items()))
