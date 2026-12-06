"""Exact two-ring interference on disjoint geodesic intervals of two edges."""
from itertools import combinations
import json
import networkx as nx


def simple_lengths(g):
    out=set()
    for s in g:
        todo=[(v,[s,v]) for v in g[s] if v>s]
        while todo:
            u,path=todo.pop()
            if len(path)>=3 and s in g[u] and path[1]<u:out.add(len(path))
            todo.extend((v,path+[v]) for v in g[u] if v>s and v not in path)
    return out


def profiles(b,left=2,right=2):
    results=[]
    for k in (1,2,3):
        for a in range(1,8-left-k):
            for d in range(1,8-right-k):
                for rev in range(1 if k==1 else 2):
                    g=nx.path_graph(b+right+1)
                    arm=[0]+list(range(20,26-left))+[left]
                    other=[b]+list(range(30,36-right))+[b+right]
                    shared=arm[a:a+k]
                    other[d:d+k]=shared[::-1] if rev else shared
                    nx.add_path(g,arm);nx.add_path(g,other)
                    if nx.shortest_path_length(g,0,b+right)!=b+right:continue
                    if simple_lengths(g)&{3,4,5,6,8,16}:continue
                    results.append((a,d,k,rev))
    parts={frozenset(range(a,a+k)) for a,d,k,rev in results}
    maximum=max((len(s) for r in range(len(parts)+1) for s in combinations(parts,r)
                 if sum(map(len,s))==len(set().union(*s))),default=0)
    return dict(start_gap=b,left=left,right=right,contacts=results,maximum_blocked=maximum)


if __name__=='__main__':
    print(json.dumps([profiles(a+h,a,b) for a,b in ((2,2),(2,3),(3,2),(3,3))
                      for h in range(1,8-a-b)],separators=(',',':')))
