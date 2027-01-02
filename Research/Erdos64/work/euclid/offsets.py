"""One-hub exact offset formula for an explicitly given base graph.

The base must already be dyadic-free. A color bit 0 identifies at the hub.
A bit 1 keeps the terminal and adds one edge to the hub. Terminal labels
are real bivalent sites. Only degree and power checks are done here.
"""
import argparse
from itertools import combinations
import json
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver


def ispower(n):
    return n>=4 and n&(n-1)==0


def build(g, terminals, signs):
    t=set(terminals)
    assert len(t)>=3 and all(g.degree(x)==2 for x in t)
    zero={x for x in t if not signs[x]}
    new=max(g)+1
    F=nx.Graph()
    F.add_nodes_from((set(g)-zero)|{new})
    for x,y in g.edges():
        a=new if x in zero else x
        b=new if y in zero else y
        if a==b or F.has_edge(a,b):
            return None
        F.add_edge(a,b)
    for x in t-zero:
        if F.has_edge(new,x):
            return None
        F.add_edge(new,x)
    assert all(F.degree(x)==g.degree(x)+int(x in t) for x in set(g)-zero)
    assert F.degree(new)==len(t)+len(zero)
    assert len(F)==len(g)+1-len(zero)
    return F


def formula(g, terminals):
    t=set(terminals)
    assert min(g)>=0
    clauses=set()
    records={}
    # SAT variable vertex+1 is true for keeping a terminal.
    for x,y in combinations(sorted(t),2):
        if g.has_edge(x,y):
            clauses.add((x+1,))
            clauses.add((y+1,))
        elif set(g[x])&set(g[y]):
            clauses.add((x+1,y+1))
        for p in nx.all_simple_paths(g,x,y):
            bag=tuple(sorted(t.intersection(p[1:-1])))
            for r in range(3):
                if not ispower(len(p)-1+r):
                    continue
                key=(x,y,r)
                acc=records.setdefault(key,set())
                if any(set(q)<=set(bag) for q in acc):
                    continue
                acc.difference_update([q for q in acc if set(bag)<set(q)])
                acc.add(bag)
    for (x,y,r),sets in records.items():
        for bag in sets:
            for u in range(2):
                if 0<=r-u<=1:
                    clauses.add(((-1 if u else 1)*(x+1),
                                 (-1 if r-u else 1)*(y+1),
                                 *(-z-1 for z in bag)))
    return sorted(clauses),records


def sat(clauses):
    with Solver(name="g4",bootstrap_with=clauses) as solver:
        if solver.solve():
            return {x-1 for x in solver.get_model() if x>0}
    return None


def evaluate(clauses,sign):
    return all(any(bool(sign[abs(x)-1])==(x>0) for x in c) for c in clauses)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("file",help="JSON with vertices, edges, terminals")
    data=json.loads(Path(p.parse_args().file).read_text())
    g=nx.Graph()
    g.add_nodes_from(range(data["vertices"]))
    g.add_edges_from(data["edges"])
    assert not any(ispower(len(q)) for q in nx.simple_cycles(g))
    t=sorted(data["terminals"])
    cs,rs=formula(g,t)
    good=sat(cs)
    if good is not None:
        G=build(g,t,{v:v in good for v in t})
        assert G is not None and not any(ispower(len(q)) for q in nx.simple_cycles(G))
    print(json.dumps({"clauses":cs,"satisfiable":good is not None,
                      "retained":None if good is None else sorted(good.intersection(t))}))
