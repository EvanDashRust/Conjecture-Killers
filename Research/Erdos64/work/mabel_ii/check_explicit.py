"""Explicit local certificates and the uniform even set payment.
Deleting the edges of a specified cycle is essential in the rank formula.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random

import networkx as nx
from check_graphs import mask_edges, bitlist, mask, circuits, edge, three_connected
from check_support import masks
from stress_cubic import graphs


def contact_model():
    stats=Counter()
    for shared in (0,1):
        # 0,1 are the left contacts. The right contacts are 2,3 or 1,2.
        left={0,1}
        right={2,3} if not shared else {1,2}
        contacts=left|right
        slots=[x for x in sorted(contacts) for i in range(2-int(x in left&right))]
        for islands in (1,2):
            # Each contact slot either joins another contact or reaches
            # an arbitrary component. Different incidences to a component
            # retain their own identities. Explicitly label the unique mark.
            N=len(contacts)
            for mate in product(range(N+islands),repeat=N):
                if any(y==x or (y<N and mate[y]!=x) for x,y in enumerate(mate)):
                    continue
                H=nx.Graph()
                for x,y in enumerate(mate):
                    if y>=N:
                        H.add_edge(x,y)
                    elif x<y:
                        H.add_edge(x,y)
                ordinary=[x for x in sorted(contacts) if x not in left&right]
                for other in product(range(N+islands),repeat=len(ordinary)):
                    links=dict(zip(ordinary,other))
                    if any(y==x or (y<N and (links.get(y)!=x or H.has_edge(x,y)))
                           for x,y in links.items()):
                        continue
                    G=H.copy()
                    G.add_edges_from(links.items())
                    if any(y not in G or G.degree(y)<3 for y in range(N,N+islands)):
                        continue
                    assert nx.is_connected(G)
                    stats["models"]+=1
                    good=0
                    for x,y in product(left,right):
                        if x==y or mate[x]==y:
                            continue
                        W=G.copy()
                        W.remove_nodes_from([x,y])
                        if nx.has_path(W,mate[x],mate[y]):
                            good+=1
                    assert good>=2
                    stats["choices_"+str(good)]+=1
    print("Permitted incidence tables",dict(sorted(stats.items())),flush=True)


def bad_probabilities(G,F,verify):
    # In a subcubic graph with any matching, a uniform even set is a
    # vertex-disjoint cycle family, so bad events at a fixed edge are disjoint.
    es=mask_edges(G)
    n=len(G)
    f=mask(es,F)
    adj=[[] for _ in range(n)]
    for i,(a,b) in enumerate(es):
        adj[a].append((b,i))
        adj[b].append((a,i))
    prob={i:Fraction(1,2) for i in bitlist(f)}
    bad=set()
    for ei in prob:
        x,y=es[ei]
        def walk(z,prev,path,marks):
            for b,i in adj[z]:
                if (f>>i)&1 and (b==x or marks or i<ei):
                    continue
                if b==x:
                    c=path|1<<i
                    todo=(1<<n)-1
                    k=0
                    while todo:
                        k+=1
                        u=next(bitlist(todo))
                        todo ^= 1<<u
                        group=[u]
                        for v in group:
                            for w,j in adj[v]:
                                if not (c>>j)&1 and todo>>w&1:
                                    todo ^= 1<<w
                                    group.append(w)
                    assert c not in bad
                    bad.add(c)
                    pr=Fraction(1,1<<(c.bit_count()+1-k))
                    for e in bitlist(c&f):
                        prob[e]-=pr
                elif not prev>>b&1:
                    walk(b,prev|1<<b,path|1<<i,marks+(f>>i&1))
        walk(y,1<<x|1<<y,1<<ei,0)
    if verify:
        all_c=circuits(G,es)
        assert bad=={c for c in all_c if 0<(c&f).bit_count()<3}
        es2,words=masks(G)
        assert es==es2
        paid=Counter()
        for u in words:
            v=u
            while v:
                c=next(h for h in all_c if (v&h)==h)
                if (c&f).bit_count()>=3:
                    for i in bitlist(c&f):
                        paid[i]+=1
                v ^= c
        assert all(prob[i]==Fraction(paid[i],len(words)) for i in prob)
    return prob


def cubic_test():
    rng=Random(5503)
    stats=Counter()
    least=Fraction(1)
    for n in range(8,34,2):
        for seed in range(38):
            G=graphs(seed,n)
            assert three_connected(G)
            for a,b in G.edges:
                G[a][b]['weight']=rng.randint(1,10000)
            M=nx.max_weight_matching(G,maxcardinality=True)
            assert len(M)*2==n
            direct=n<=14
            pr=bad_probabilities(G,M,direct)
            least=min(least,min(pr.values()))
            assert min(pr.values())>=Fraction(1,16)
            stats["graphs"]+=1
            stats["marked"]+=len(M)
            stats["direct_graphs"]+=direct
    G=nx.cubical_graph()
    A=[0,1,2,3]
    M=nx.edge_boundary(G,A)
    assert set(bad_probabilities(G,list(M),True).values())=={Fraction(1,16)}
    print("Uniform even weights",dict(stats),"minimum sampled",least,"cube",Fraction(1,16),flush=True)


def quotient():
    rng=Random(2998)
    stats=Counter()
    for Q in nx.graph_atlas_g():
        if len(Q)<3 or Q.number_of_edges()>12 or not nx.is_connected(Q) or nx.has_bridges(Q):
            continue
        es,words=masks(Q)
        K=nx.Graph()
        i=0
        sites={}
        for x in Q:
            sites[x]=list(range(i,i+1+Q.degree(x)))
            i+=len(sites[x])
            nx.add_path(K,sites[x])
        basis={q:[] for q in Q}
        contact=[]
        for j,(x,y) in enumerate(es):
            a=rng.choice(sites[x])
            b=rng.choice(sites[y])
            K.add_edge(a,b)
            contact.append((a,b))
            basis[x].append((a,j))
            basis[y].append((b,j))
        prices=[rng.randint(1,80) for _ in es]
        es2=mask_edges(K)
        good=mask(es2,contact)
        cs=circuits(K,es2)
        short=4 if nx.is_bipartite(Q) else 3
        assert all((c&good).bit_count()>=short for c in cs)
        loads=Counter()
        best=0
        for f in words:
            use=[contact[j] for j in bitlist(f)]
            best=max(best,sum(prices[j] for j in bitlist(f)))
            for x in Q:
                need=Counter(v for v,j in basis[x] if f>>j&1)
                carry=0
                for a,b in zip(sites[x],sites[x][1:]):
                    carry ^= need[a]&1
                    if carry:
                        use.append((a,b))
                assert carry==(need[sites[x][-1]]&1)
            u=mask(es2,use)
            loads.update(bitlist(u))
            while u:
                c=next(h for h in cs if h&u==h)
                u ^= c
            stats["lifted"]+=1
        assert 3*best>=2*sum(prices)
        assert all(t*2==len(words) for t in loads.values())
        assert all(loads[x]*2==len(words) for x in bitlist(good))
        stats["hosts"]+=1
    for r in range(3,13):
        Q=nx.circular_ladder_graph(r)
        es,words=masks(Q)
        assert 3*max(x.bit_count() for x in words)==2*len(es)
        stats["sharp_prisms"]+=1
    print("Parity correction",dict(stats))


if __name__=="__main__":
    assert __debug__
    contact_model()
    cubic_test()
    quotient()
