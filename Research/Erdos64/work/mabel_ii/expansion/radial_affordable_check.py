"""Finite controls for affordable skeletons, marked ladders, moving hubs."""
from collections import Counter
from itertools import combinations, permutations, product
import random

import networkx as nx

C = Counter()
rng = random.Random(883)


def add(chain, piece):
    if chain:
        assert chain[-1] == piece[0]
        chain.extend(piece[1:])
    else:
        chain.extend(piece)


def tower():
    for depth in range(1,10):
        for choices in product([1,2],repeat=depth):
            prices = {0,1}
            for inc in choices:
                prices |= {p+inc for p in prices}
            assert len(prices) == 2 + sum(choices)
            assert set(range(depth+2)) <= prices
            C["active ancestor sums"] += 1
    for m in range(2000,7000):
        S = 2**(((m-1)//64).bit_length()-1)
        assert m/128 <= S < m/64
        assert (m-8*S-6)*20 >= 14*m
        C["parallel width margins"] += 1


def positions():
    for n in range(1,8):
        for p in permutations(range(n)):
            ends = [x+n+1 for x in p]
            ranks = []
            for j in range(n):
                ranks.append(1+max([ranks[i] for i in range(j)
                                   if ends[i]<ends[j]]+[0]))
            for h in set(ranks):
                labels = [i-ends[i] for i in range(n) if ranks[i]==h]
                assert len(labels)==len(set(labels))
            C["strict chain bin counts"] += 1
    for n in range(3,24):
        for flip in [False,True]:
            m = n*12+5
            left = sorted(rng.sample(range(1,m//3),n))
            right = sorted(rng.sample(range(2*m//3,m),n),reverse=flip)
            G = nx.path_graph(m+1)
            ears = []
            H = nx.Graph()
            nx.add_path(H, list(range(min(left),max(left)+1)))
            nx.add_path(H, list(range(min(right),max(right)+1)))
            path = []
            for i,(a,b) in enumerate(zip(left,right)):
                ear = [a]+[(i,j) for j in range(rng.randrange(5))]+[b]
                ears.append(ear)
                nx.add_path(G,ear)
                nx.add_path(H,ear)
                if i%2: ear = ear[::-1]
                if i:
                    step = 1 if ear[0]>path[-1] else -1
                    add(path,list(range(path[-1],ear[0]+step,step)))
                add(path,ear)
            assert nx.is_biconnected(H)
            assert nx.is_simple_path(H,path)
            C["actual marked zigzags"] += 1
            if not flip and n%2:
                through = list(range(left[0]))+path+list(range(right[-1]+1,m+1))
                assert nx.is_simple_path(G,through)
                C["direct terminal lifts"] += 1


def incidence(G,C):
    return {frozenset((u,v)) for u,v in zip(C,C[1:]+C[:1])}


def ranks():
    for n in range(4,15):
        T = nx.wheel_graph(n)
        X = nx.Graph()
        labels = {}
        for i,(a,b) in enumerate(T.edges()):
            route = [a,("in",i),("out",i),b]
            nx.add_path(X,route)
            labels[frozenset((a,route[1]))] = frozenset((a,b))
            if i%3==0:
                alt = [a,("alt",i),b]
                nx.add_path(X,alt)
                labels[frozenset((a,alt[1]))] = frozenset((a,b))
        projected = []
        for cycle in nx.cycle_basis(X):
            bits = set()
            for e in incidence(X,cycle):
                if e in labels:
                    bits ^= {labels[e]}
            if bits:
                J = nx.Graph(tuple(tuple(pair) for pair in bits))
                assert nx.is_connected(J) and all(d==2 for _,d in J.degree)
                assert J.number_of_edges() <= len(cycle)
            projected.append(bits)
            C["physical cycle projections"] += 1
        pivots = {}
        for row in projected:
            while row:
                p = max(row,key=lambda e: tuple(sorted(e)))
                if p not in pivots:
                    pivots[p] = row
                    break
                row ^= pivots[p]
        assert len(pivots)==T.number_of_edges()-n+1
        C["surjective rank calculations"] += 1



def repair():
    for n in range(5,12):
        for j in range(12):
            T = nx.wheel_graph(n+1)
            for a,b in combinations(range(1,n+1),2):
                if rng.random() < .17:
                    T.add_edge(a,b)
            H = nx.cycle_graph(list(range(1,n+1)))
            J = H.copy()
            for cut in combinations(H,2):
                K = nx.subgraph_view(T,filter_node=lambda v: v not in cut)
                base = min(set(H)-set(cut))
                for v in H:
                    if v not in cut:
                        nx.add_path(J,nx.shortest_path(K,base,v))
                C["two-site repairs"] += 1
            for cut in combinations(J,2):
                K = nx.subgraph_view(J,filter_node=lambda v: v not in cut)
                layer = set(H)-set(cut)
                assert layer <= nx.node_connected_component(K,min(layer))
                C["inseparable old site lists"] += 1


def punctures():
    # Linked local pieces with large internal distances when their two
    # centers are removed. Their actual projections can share outside links.
    for r in range(3,8):
        G = nx.Graph()
        hubs = []
        for i in range(9):
            stations = [(i,j) for j in range(24*r+1)]
            y,z = ("y",i),("z",i)
            nx.add_path(G,stations)
            G.add_edge(y,z)
            for j,u in enumerate(stations):
                G.add_edge(y if j%2 else z,u)
            hubs += [y,z]
        for i in range(9):
            G.add_edge(("z",i),("y",(i+1)%9))
            G.add_edge((i,24*r),((i+1)%9,0))
        taken = set()
        for i in range(9):
            Y = {("y",i),("z",i)}
            J = nx.subgraph_view(G,filter_node=lambda u:u not in Y)
            K = nx.subgraph_view(G,filter_node=lambda u:u not in hubs)
            for j in range(3*r,21*r+1,4*r):
                x = (i,j)
                old = set(nx.single_source_shortest_path_length(J,x,cutoff=r))
                new = set(nx.single_source_shortest_path_length(K,x,cutoff=r))
                assert not old & taken
                assert new <= old
                assert nx.shortest_path_length(K,x,(i,j+r))==r
                assert nx.shortest_path_length(G,x,(i,j+r))<=3
                taken |= old
                C["moving deletion ball tests"] += 1


if __name__=="__main__":
    tower()
    positions()
    ranks()
    repair()
    punctures()
    for key in sorted(C):
        print(key,C[key])
    print("All checks passed")
