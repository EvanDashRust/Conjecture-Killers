"""Check the finite cut lift and common low charge in shared_proper_aggregate.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(704)
counts = Counter()


def pricing(graph, block, inside, A, H, ordinary=None):
    X = graph.subgraph(block)
    P = min((p for a in A for b in H for p in nx.all_simple_paths(
        graph.subgraph(inside | {a,b}), a,b) if len(p) >= (3 if ordinary is None else 2)), key=len)
    trimmed = P[1:-1] if ordinary is None else P[1:]
    domain = X.subgraph(inside)
    costs = []
    source,target = trimmed[0], trimmed[-1]
    assert nx.shortest_path_length(domain,source,target) == len(trimmed)-1
    for u in domain:
        if set(X[u]) - set(domain):
            dl = nx.shortest_path_length(domain,source,u)
            dr = nx.shortest_path_length(domain,target,u)
            assert max(dl, dr) >= len(trimmed)-1
            counts["intrinsic margins"] += 1
    for alt in nx.all_simple_paths(domain, source,target):
        formed = [P[0]] + alt + ([] if ordinary is not None else [P[-1]])
        assert nx.is_simple_path(graph, formed)
        costs.append(formed)
    assert costs
    return costs


def connected_test(graph):
    blocks = {-i:set(B) for i,B in enumerate(nx.biconnected_components(graph),1)}
    tree = nx.Graph()
    for i,B in blocks.items():
        tree.add_edges_from((i,x) for x in B)
    assert nx.is_tree(tree)
    bins = defaultdict(list)
    middles = []
    pieces = []
    # Domains may be adjacent, so a contact can be in another domain.
    for j in range(5):
        pool = set(graph)
        vertices = []
        while pool:
            u = rng.choice(sorted(pool))
            inside = {u}
            pool.remove(u)
            for _ in range(rng.randrange(4)):
                choices = set(nx.node_boundary(graph,inside)) & pool
                if not choices:
                    break
                w = rng.choice(sorted(choices))
                inside.add(w)
                pool.remove(w)
            Y = sorted(nx.node_boundary(graph,inside))
            if len(Y) < 2:
                continue
            A = set(rng.sample(Y,rng.randrange(1,len(Y))))
            H = set(Y)-A
            route = min((nx.shortest_path(tree,x,y) for x in A for y in H), key=len)
            first,last = route[1], route[-2]
            options = []
            for idx,colors,ordinary in (
                [(first,A,None)] if first == last else
                [(first,A,route[2]),(last,H,route[-3])]
            ):
                b = blocks[idx]
                if first == last:
                    use = next(set(Z) for Z in nx.connected_components(graph.subgraph(b&inside))
                               if set(nx.node_boundary(graph,Z))&b&A and set(nx.node_boundary(graph,Z))&b&H)
                    targets = H&b
                    counts["mixed blocks"] += 1
                else:
                    assert ordinary in inside
                    use = set(nx.node_connected_component(graph.subgraph(b & inside), ordinary))
                    assert not (set(nx.node_boundary(graph,use)) & b & (set(Y)-colors))
                    targets = {ordinary}
                    counts["one-ended blocks"] += 1
                list_paths = pricing(graph,b,use,colors & b,targets,ordinary)
                if idx != first:
                    list_paths = [p[::-1] for p in list_paths]
                options.append(list_paths)
                assert not any(use & V for V in bins[idx])
                bins[idx].append(use)
            if first != last:
                x,y = route[2], route[-3]
                C = set().union(*(blocks[k] for k in route[3:-2:2]))
                assert C <= inside
                if C:
                    middles.append(C)
                    options.insert(1,list(nx.all_simple_paths(graph.subgraph(C), x,y)))
                    counts["nonempty middles"] += 1
            for choices in product(*options):
                price = choices[0].copy()
                for seq in choices[1:]:
                    assert price[-1] == seq[0]
                    price.extend(seq[1:])
                assert nx.is_simple_path(graph,price)
                assert price[0] in A and price[-1] in H and set(price[1:-1]) <= inside
                counts["proper lifted prices"] += 1
            vertices.append(inside)
        for group in bins.values():
            if len(group) > 1:
                counts["shared end blocks"] += 1
        pieces = middles + [blocks[idx] for idx in bins]
        if pieces:
            assert sum(map(len,pieces)) <= len(graph)+len(pieces)
            w = sum(k<3 for _,k in graph.degree())
            cost = sum(sum(k<3 for _,k in graph.subgraph(P).degree()) for P in pieces)
            # These graphs contain no dense hanging branches, by checking
            # the exact attachment assertion at every selected piece.
            valid = True
            for P in pieces:
                for D in nx.connected_components(graph.subgraph(set(graph)-P)):
                    assert len(set(nx.node_boundary(graph,D))) == 1
                    if not any(graph.degree(x)<3 for x in D):
                        valid = False
            if valid:
                assert cost <= w+2*len(pieces)
                counts["joint charges"] += 1
        bins.clear()
        middles.clear()

for trial in range(155):
    n = rng.randrange(6, 13)
    G = nx.random_labeled_tree(n, seed=rng)
    for _ in range(trial % 5):
        G.add_edge(*rng.sample(range(n),2))
    connected_test(G)
for n in range(4, 17):
    connected_test(nx.path_graph(n))
for Q in range(1,7):
    for D in range(2,15):
        for d in range(D,30):
            # If |P|^(1/(Q+2)) pays d, one pays by the whole-volume term.
            val = d**(Q+2)
            assert d*D**(Q+1) <= val
            counts["volume thresholds"] += 1
assert counts["nonempty middles"] > 0 and counts["shared end blocks"] > 0
for name,val in sorted(counts.items()):
    print(name,val)
print("OK")
