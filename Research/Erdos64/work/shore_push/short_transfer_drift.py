"""Exact finite-state extrema for linear words of actual disjoint short-cycle cells."""
from itertools import permutations, product
from collections import deque
import networkx as nx
from short_cell_transfers import tiles, transit


def alphabet():
    letters={}
    for word,g,m in tiles():
        if word.startswith('Mhc') and len(g)==14:
            continue  # Every attachment already supplies a local dyadic.
        for a,b in permutations(m,2):
            t=transit(g,a,b)
            for x,y in product(range(2),repeat=2):
                raw=tuple(tuple(sorted(t[i^x,j^y])) for i,j in product(range(2),repeat=2))
                letters.setdefault((len(g)>8,raw),(word,a,b,x,y))
    return letters


def extend(state,raw):
    dm,dh=state
    low=[]; high=[]
    for j in range(2):
        low.append(min((dm if i else 0)+min(row)+(u^j) for i,u in product(range(2),repeat=2)
                       if (row:=raw[2*i+u])))
        high.append(max((dh if i else 0)+max(row)+(u^j) for i,u in product(range(2),repeat=2)
                        if (row:=raw[2*i+u])))
    return (low[1]-low[0],high[1]-high[0]), high[0]-2*low[0]


def graph():
    letters=alphabet()
    q=nx.DiGraph()
    todo=deque([(0,0,False)])
    seen=set(todo)
    while todo:
        s=todo.popleft()
        for (rich,raw),name in letters.items():
            if s[-1] and rich:
                continue
            pair,weight=extend(s[:2],raw)
            v=pair+(rich,)
            if v not in seen:
                seen.add(v);todo.append(v)
            if not q.has_edge(s,v) or weight<q[s][v]['weight']:
                q.add_edge(s,v,weight=weight,letter=name)
    return q


if __name__=='__main__':
    q=graph()
    if nx.negative_edge_cycle(q):
        c=nx.find_negative_cycle(q,(0,0,False))
        print('negative cycle',[(u,v,q[u][v]) for u,v in zip(c,c[1:])])
    else:
        dist=nx.single_source_bellman_ford_path_length(q,(0,0,False))
        print('vertices',len(q),'edges',q.number_of_edges(),'potential',dist)
