"""Exact length-preserving tree splits in a 2-connected graph.

Real vertices have nonnegative integer IDs. No quotient is assumed simple
after a surgery: every degree and possible double edge is checked.
"""
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import argparse
import networkx as nx


def classes(J):
    assert not J.is_directed() and not J.is_multigraph()
    assert len(J)>=3 and nx.is_biconnected(J) and not nx.number_of_selfloops(J)
    assert all(isinstance(v,int) and v>=0 for v in J)
    groups=defaultdict(set)
    for x in J:
        if J.degree(x)!=2:
            continue
        a=min(J[x])
        h=J.copy()
        h.remove_edge(x,a)
        key=frozenset(tuple(sorted(e)) for e in [(x,a),*nx.bridges(h)])
        groups[key].add(x)
    ans=[]
    for key,sites in sorted(groups.items(),key=lambda kv:min(kv[1])):
        x=min(sites)
        h=J.subgraph(set(J)-{x})
        credits=[]
        for v in sorted(nx.articulation_points(h)):
            parts=list(nx.connected_components(h.subgraph(set(h)-{v})))
            assert len(parts)==2
            if min(len(set(h[v])&set(part)) for part in parts)>=2:
                credits.append(v)
        ans.append((sorted(sites),credits))
    return ans


def maximal_assignment(J):
    return {x:v for xs,vs in classes(J) for x,v in zip(xs,vs)}


def surgery(J,assignment):
    grouped=defaultdict(list)
    for x,v in assignment.items():
        assert J.degree(x)==2 and J.degree(v)>=4 and v not in J[x]
        grouped[v].append(x)
    first=max(J)+1
    new_edges=[]
    dispatch={}
    back={x:x for x in J}
    for v,xs in grouped.items():
        C=J.subgraph(set(J)-{v}).copy()
        links=[]
        for x in xs:
            a=min(J[x])
            links.append((x,a))
            C.remove_edge(x,a)
        parts=list(nx.connected_components(C))
        assert len(parts)==len(xs)+1
        rep={}
        for i,S in enumerate(parts):
            y=v if i==0 else first
            if i:
                first+=1
            back[y]=v
            for u in S:
                rep[u]=y
        for w in J[v]:
            dispatch[v,w]=rep[w]
        new_edges.extend((rep[x],rep[a]) for x,a in links)
    G=nx.Graph()
    for v,w in J.edges():
        G.add_edge(dispatch.get((v,w),v),dispatch.get((w,v),w))
    G.add_edges_from(new_edges)
    assert G.size()==J.size()+len(assignment) and len(G)==len(J)+len(assignment)
    assert all(G.degree(v)>=3 for v in G if back[v] in grouped)
    expanded=G.copy()
    for x in sorted(assignment):
        a,b=G[x]
        assert a!=b and not G.has_edge(a,b)
        G.remove_node(x)
        G.add_edge(a,b)
    assert G.size()==J.size() and len(G)==len(J)
    assert min(dict(G.degree).values())>=2 and nx.is_biconnected(G)
    return G,expanded,back


def deficit(J):
    return sum(max(0,len(x)-len(p)) for x,p in classes(J))


def census(graph):
    return {i:sum(d==i for x,d in graph.degree) for i in sorted({d for x,d in graph.degree})}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("file",help="JSON object with vertices and edges, integer vertices from zero")
    data=json.loads(Path(p.parse_args().file).read_text())
    J=nx.Graph()
    J.add_nodes_from(range(data["vertices"]))
    J.add_edges_from(data["edges"])
    assert len(J)==data["vertices"] and J.size()==len(data["edges"])
    chosen=maximal_assignment(J)
    F,_,_=surgery(J,chosen)
    print(json.dumps({"classes":[{"bivalents":x,"credits":v} for x,v in classes(J)],
                      "assignment":chosen,"deficit":deficit(J),"degree_counts":census(F),
                      "sites":sorted(F),"edges":sorted(F.edges())}))
