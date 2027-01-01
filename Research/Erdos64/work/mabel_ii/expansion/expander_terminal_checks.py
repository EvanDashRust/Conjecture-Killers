"""Checks for terminal retention, block projection, and square-to-cube bills.

Run python -B expander_terminal_checks.py with NetworkX.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

import networkx as nx


def robust(graph, terms, bound):
    worst = 0
    for size in range(1,bound+1):
        for ds in combinations(graph,size):
            parts = list(nx.connected_components(nx.restricted_view(graph,ds,[])))
            hits=max([len(set(c)&terms) for c in parts]+[0])
            worst = max(worst,Q(len(terms)-hits,size))
    return worst


def term_projection():
    rng = Random(813111)
    out = Counter()
    for n in (4,6,8,10):
        for trial in range(8):
            G = nx.wheel_graph(n)
            core = set(G)
            terms = set()
            images = set()
            for x in sorted(core):
                if rng.random() < .6:
                    terms.add(x)
                    images.add(x)
                start = len(G)
                count = rng.randint(0,3)
                attach = list(range(start,start+count))
                if attach:
                    nx.add_path(G,[x]+attach)
                for y in attach:
                    if rng.random()<.67:
                        terms.add(y)
                        images.add(x)
            if len(images)<2:
                continue
            roots = G.subgraph(core)
            c=robust(G,terms,2)
            assert robust(roots,images,2)<=c+1
            selected = set()
            for x in sorted(images):
                if x in terms:
                    selected.add(x)
                else:
                    P = G.subgraph((set(G)-core)|{x})
                    selected.add(min(set(nx.node_connected_component(P,x))&terms))
            assert len(selected)==len(images)
            out["terminal sets"]+=1
            out["actual sites"]+=len(terms)
            out["distinct projections"]+=len(images)
    print("Projection retention",dict(out))


def exact_frontier():
    # Test the underlying exterior inclusion without imposing the
    # quantitative concavity conditions on tiny orders.
    rng = Random(619345)
    total = Counter()
    for n in range(3,9):
        for trial in range(8):
            U=set(range(n))
            G = nx.path_graph(n)
            B=set(range(n,n+2))
            for j in sorted(B):
                for x in rng.sample(sorted(U),rng.randint(1,n)):
                    G.add_edge(j,x)
            for D in (set(ds) for size in range(3) for ds in combinations(G,size)):
                comps = list(nx.connected_components(nx.restricted_view(G,D,[])))
                if not comps:
                    continue
                C = max(comps,key=len)
                X = U & C
                inside = set(nx.node_boundary(G,X))
                assert inside <= D|(B&C)
                A = set(G) - set(C) - D
                assert len(U-set(C))<=len(A)+len(D)
                if len(X)==len(U):
                    assert B-D<=C
                total["real boundaries"]+=1
                total["protected contacts"]+=len(B&C)
    print("Ambient terminal tests",dict(total))


def limited_paths():
    rng = Random(98251)
    count = Counter()
    for rep in range(150):
        G = nx.random_labeled_tree(44,seed=rng)
        for _ in range(12):
            x,y = rng.sample(list(G),2)
            G.add_edge(x,y)
        Y=set(rng.sample(list(G),rng.randint(4,12)))
        Z=set(rng.sample(list(G),rng.randint(4,12)))
        l=rng.randint(2,7)
        W=G.copy()
        covered=set()
        while True:
            starts=Y&set(W)
            if not starts:
                break
            paths = nx.multi_source_dijkstra_path(W,starts,weight=None,cutoff=l)
            ends=Z&set(paths)
            if not ends:
                break
            path=paths[rng.choice(sorted(ends))]
            assert len(path)<=l+1 and set(path).isdisjoint(covered)
            covered.update(path)
            W.remove_nodes_from(path)
            count["short disjoint paths"]+=1
        S=Y-covered
        if not S:
            continue
        d=nx.multi_source_dijkstra_path_length(W,S,cutoff=l,weight=None)
        assert set(d).isdisjoint(Z)
        levels=Counter(d.values())
        j=min(range(1,l+1),key=lambda i:levels[i])
        assert l*levels[j]<=len(W)
        U={v for v in d if d[v]<j}
        assert set(nx.node_boundary(G,U)) <= covered|{v for v in d if d[v]==j}
        count["actual narrow layers"]+=1
    print("Damage matching",dict(count))


def area_matchings():
    rng=Random(200604)
    counts=Counter()
    for _ in range(140):
        m=24
        G=nx.random_labeled_tree(m,seed=rng)
        T=sorted(rng.sample(list(G),rng.randint(3,9)))
        R=rng.randint(1,3)
        k=rng.randint(1,5)
        columns={x:set(nx.single_source_shortest_path_length(G,x,cutoff=R)) for x in T}
        def image(J):
            return set().union(*(columns[x] for x in J))
        candidates=(J for j in range(len(T)+1) for J in combinations(T,j))
        D=set(max(candidates,key=lambda J:k*len(J)-len(image(J))))
        residual=set(T)-D
        for j in range(len(residual)+1):
            for J in combinations(residual,j):
                assert len(image(J)-image(D))>=k*len(J)
                counts["residual lists"]+=1
        B=nx.Graph()
        left={(x,v) for x in residual for v in range(k)}
        B.add_nodes_from(left)
        for x,v in left:
            B.add_edges_from(((x,v),y) for y in columns[x]-image(D))
        fit=nx.bipartite.maximum_matching(B,left)
        assert all(q in fit and fit[q] not in image(D) for q in left)
        counts["simultaneous assignments"]+=len(left)
        counts["partial allocations"]+=bool(D and residual)
    print("Area assignment",dict(counts))


def mixing():
    rng=Random(20311401)
    out=Counter()
    for h in (3,4,5,7,9):
        # Use a complete graph on terminals with a fresh subdivision
        # per unordered pair. This tests the real site charge on a
        # walking distribution. It makes no claim of dyadic avoidance.
        M=[[Q(int(i==j)) for j in range(h)] for i in range(h)]
        loads=Counter()
        def energy():
            return sum((z-Q(1,h))**2 for row in M for z in row)
        for step in range(400):
            before=energy()
            if before<=Q(1,h**4):
                break
            # A deterministic best sign vector among these samples.
            signs=[[rng.choice((-1,1)) for i in range(h)] for j in range(8)]
            def project(sig):
                return [sum((v-Q(1,h))*s for v,s in zip(row,sig)) for row in M]
            best=max((project(s) for s in signs),key=lambda V:sum(x*x for x in V))
            order=sorted(range(h),key=lambda i:best[i])
            expected=Q(0)
            for j in range(h//2):
                a,b=order[j],order[h-1-j]
                loads[tuple(sorted((a,b)))]+=1
                expected += sum((x-y)**2 for x,y in zip(M[a],M[b]))/2
                M[a]=M[b]=[(x+y)/2 for x,y in zip(M[a],M[b])]
            assert all(sum(row)==1 for row in M)
            assert all(sum(col)==1 for col in zip(*M))
            assert before-energy()==expected
            out["averaging rounds"]+=1
        assert energy()<=Q(1,h**4)
        assert min(z for row in M for z in row)>=Q(h-1,h*h)
        assert max(loads.values())<=step
        out["mixed terminal sets"]+=1
    print("Exact terminal exchanges",dict(out))


def scales():
    total=0
    for j in range(1,501):
        delta=Q(j,2000)
        tau=delta/4
        e=tau**2/100000
        eta=e/8
        beta=1/(2+eta)
        assert (2+eta)*(1-delta)+delta-(1-eta)<=1-delta+2*eta
        assert 2*tau<delta
        assert 1+eta < (1-delta/16)*(1+delta/2)
        assert 2+eta - (1+delta)*(1-delta/16)<1
        assert beta<Q(1,2)
        assert (1-delta/16)*(1+1/(1-delta)) > 2+delta/2
        total+=1
    print("Rational carrier margins",total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    term_projection()
    exact_frontier()
    limited_paths()
    area_matchings()
    mixing()
    scales()
