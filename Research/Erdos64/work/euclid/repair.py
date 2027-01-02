"""Exact degree-two suppression and separating split matcher.

The input is an explicit simple undirected graph J of minimum degree two.
A successful repair preserves every cycle length, even on a host that
already has dyadic cycles. No minimality is assumed by this program.
"""
from itertools import product
import json
import argparse
from pathlib import Path
import networkx as nx


def credit(J):
    assert not J.is_directed() and not J.is_multigraph() and len(J)
    assert not nx.number_of_selfloops(J) and min(dict(J.degree).values())>=2
    low=sorted(v for v in J if J.degree(v)==2)
    high=sorted(v for v in J if J.degree(v)>=4)
    links=nx.Graph()
    links.add_nodes_from(low)
    links.add_nodes_from(high)
    free=[]
    for x in low:
        a,b=sorted(J[x])
        without=J.subgraph(set(J)-{x})
        if not nx.has_path(without,a,b):
            free.append(x)
            continue
        for v in high:
            if v==a or v==b:
                continue
            rem=J.subgraph(set(J)-{v,x})
            if nx.has_path(rem,a,b):
                continue
            parts=[set(J[v]) & w for w in nx.connected_components(rem)]
            left=set(J[v]) & nx.node_connected_component(rem,a)
            right=set(J[v]) & nx.node_connected_component(rem,b)
            for p in parts:
                if p and p!=left and p!=right:
                    left |= p
            # The remaining parts can be assigned to either side.
            if len(left)<2 or J.degree(v)-len(left)<2:
                # Move arbitrary whole spare components, preserving the two
                # prescribed components. One extra neighbor suffices on each.
                base=set(J[v]) & nx.node_connected_component(rem,a)
                spare=[p for p in parts if p and p!=base and p!=right]
                left=set(base)
                if len(left)<2 and spare:
                    left |= spare[0]
            if len(left)>=2 and J.degree(v)-len(left)>=2:
                links.add_edge(x,v,left=frozenset(left))
    return low,free,links


def maximum(J):
    low,free,links=credit(J)
    top=set(low)
    mate=nx.bipartite.maximum_matching(links,top_nodes=top)
    chosen={x:(mate[x],links[x][mate[x]]["left"]) for x in low if x in mate}
    # Alternating forest from every unmatched nonfree demand.
    demands=top-set(free)
    A=demands-set(chosen)
    B=set()
    while True:
        prev=len(A)
        B.update(v for x in A for v in links[x])
        assert all(v in mate for v in B)
        A.update(mate[v] for v in B)
        if len(A)==prev:
            break
    assert len(A)-len(B)==len(demands)-len(chosen)
    return free,chosen,A,B


def transform(J,free,chosen):
    # Original integer indices are preserved for one copy of each gate.
    alt={v:i+max(J)+1 for i,(v,L) in enumerate(chosen.values())}
    assert len(alt)==len(chosen)
    left={v:L for v,L in chosen.values()}
    def lift(v,w):
        return alt[v] if v in alt and w not in left[v] else v
    K=nx.Graph()
    K.add_nodes_from(J)
    K.add_edges_from((lift(v,w),lift(w,v)) for v,w in J.edges())
    K.add_edges_from(alt.items())
    assert K.size()==J.size()+len(alt)
    assert min(K.degree(x) for x in K)>=2
    for x in sorted(set(free)|set(chosen)):
        a,b=K[x]
        assert not K.has_edge(a,b)
        K.remove_node(x)
        K.add_edge(a,b)
    assert len(K)==len(J)-len(free) and K.size()==J.size()-len(free)
    assert sum(d==2 for v,d in K.degree)==sum(d==2 for v,d in J.degree)-len(free)-len(chosen)
    return K


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("graph",help="JSON with vertices and edges, indexed from zero")
    data=json.loads(Path(p.parse_args().graph).read_text())
    J=nx.Graph()
    J.add_nodes_from(range(data["vertices"]))
    J.add_edges_from(data["edges"])
    assert J.size()==len(data["edges"]) and len(J)==data["vertices"]
    free,m,A,B=maximum(J)
    K=transform(J,free,m)
    print(json.dumps({"free":free,"matched":[(x,v,sorted(L)) for x,(v,L) in m.items()],
                      "deficit":len(A)-len(B),"demand":sorted(A),"neighbors":sorted(B),
                      "vertices":sorted(K),"edges":sorted(K.edges())}))
