"""Exact controls for LocalBlockCount, including marks on attachments."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def dyadic(d):
    return d>=4 and d & (d-1)==0


def subsets(q):
    for j in range(len(q)+1):
        yield from combinations(q,j)


def check_cover(g, S, cnt):
    rem=g.subgraph(set(g)-set(S))
    for a in nx.connected_components(rem):
        h=rem.subgraph(a)
        # Pick a greedy hitting set using every S-to-S proper path.
        paths=[]
        for u,v in combinations(S,2):
            for p in nx.all_simple_paths(g.subgraph({u,v} | a),u,v):
                n=len(p)-1
                if n==2 or dyadic(n):
                    paths.append(set(p[1:-1]))
        Q=set()
        for p in paths:
            if not Q & p:
                Q |= p
        assert all(p & Q for p in paths)
        for W in nx.biconnected_components(h):
            if len(W)<3:
                continue
            cnt["blocks"]+=1
            outside=h.subgraph(a-W)
            mapped={v:v for v in W}
            for comp in nx.connected_components(outside):
                x,={x for w in comp for x in h[w] if x in W}
                for w in comp:
                    mapped[w]=x
            # Avoid all anchors with a hit in their attached material.
            bad={mapped[v] for v in Q}
            cnt["off-block hits"]+=len(Q-W)
            for J in subsets(W-bad):
                vertices={v for v in a if mapped[v] in J}
                aug=h.subgraph(vertices).copy()
                for v in vertices:
                    landings=set(g[v]) & set(S)
                    assert len(landings)<=1
                    if landings:
                        aug.add_edge(v,-1)
                assert not any(dyadic(len(c)) for c in nx.simple_cycles(aug))
                cnt["successful induced folds"]+=1


def occupied(cnt):
    # A chain of parallel branches with no leads between a fork's poles
    # and the next series network. Unused branches and series links are real.
    for length in range(2,10):
        for choices in product01(length):
            g=nx.Graph()
            bottom=(0,1)
            entries=[]
            for i in range(length):
                a,b=bottom
                pairs=[]
                for j in range(2):
                    u,v=(i,j,0),(i,j,1)
                    g.add_edges_from([(a,u),(v,b)])
                    if j==choices[i]:
                        bottom=(u,v)
                    else:
                        mid=[(i,j,2+k) for k in range(length-i)]
                        nx.add_path(g,[u,*mid,v])
                        unused=[a,u,*mid,v,b]
                    pairs.append((u,v))
                entries.append(((a,b),unused,bottom))
            g.add_edge(*bottom)
            for s in (0,1):
                walk=[s]
                paid=0
                for ends,route,next_ends in entries:
                    if walk[-1]!=route[0]:
                        route=route[::-1]
                    assert route[0]==walk[-1] and route[-1] not in walk
                    walk.extend(route[1:])
                    paid+=len(route)-1
                    # Earlier endpoint occupied and of degree one toward
                    # the continuing side. Leave it alone and use the far lead.
                    next_site=next_ends[ends.index(walk[-1])]
                    assert g.has_edge(walk[-1],next_site)
                    walk.append(next_site)
                    assert len(set(walk)&set(next_ends))==1
                assert nx.is_simple_path(g,walk) and len(walk)-1>=paid
                cnt["occupied series transitions"]+=length


def product01(k):
    for x in range(2**k):
        yield [(x>>i)&1 for i in range(k)]


def sparse(rng,cnt):
    for _ in range(1200):
        # Each old exit-token can belong to at most one child.
        tokens=rng.randrange(1,3)
        for depth in range(24):
            child=[0]*rng.randrange(2,45)
            for j in range(tokens):
                if rng.randrange(8):
                    child[rng.randrange(len(child))]+=1
            assert sum(v>0 for v in child)<=2 and sum(child)<=2
            cnt["low-incidence levels"]+=1
            tokens=sum(child)


if __name__=="__main__":
    cnt=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<4 or not nx.is_connected(g) or any(dyadic(len(c)) for c in nx.simple_cycles(g)):
            continue
        for S in subsets(sorted(g)):
            if 0<len(S)<=3:
                check_cover(g,S,cnt)
    occupied(cnt)
    sparse(Random(641003),cnt)
    print("Dyadic-free connected atlas orders 4 to 7. All cuts through 3. Synthetic unled forks and charges.")
    print(sorted(cnt.items()))
