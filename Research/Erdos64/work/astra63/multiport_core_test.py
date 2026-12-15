"""Enumerate cubic multigraph skeletons up to six vertices, then four subdivisions."""
import networkx as nx
from itertools import combinations_with_replacement
from multiport_kill_test import score


def covers(G, left):
    if not left:
        yield []
        return
    a,*rest = left
    for i,b in enumerate(rest):
        if G.has_edge(a,b):
            for extra in covers(G,rest[:i]+rest[i+1:]):
                yield [(a,b)]+extra


def cores():
    yield 2,[(0,1)]*3
    for G in nx.graph_atlas_g():
        n = len(G)
        if n not in (4,6) or not nx.is_biconnected(G) or max(dict(G.degree()).values()) > 3:
            continue
        for doubled in covers(G,[v for v in G if G.degree(v)==2]):
            yield n,list(G.edges())+doubled


def graphs(n,edges):
    for positions in combinations_with_replacement(range(len(edges)),4):
        adj = [set() for _ in range(n+4)]
        site=n
        for i,(a,b) in enumerate(edges):
            for k in range(positions.count(i)):
                adj[a].add(site)
                adj[site].add(a)
                a=site
                site+=1
            if b in adj[a]:
                break
            adj[a].add(b)
            adj[b].add(a)
        else:
            yield adj


def run():
    totals = {}
    best = {}
    for n,edges in cores():
        for adj in graphs(n,edges):
            r=score(adj)
            if r is None:
                continue
            gross,full,menus,states = r
            complete = all(len(m)==m[-1]-m[0]+1 for m in menus.values())
            from math import gcd
            primitive = all(gcd(*(i-m[0] for i in m))==1 for m in menus.values())
            key = (n,complete,primitive,gross>0)
            totals[key]=totals.get(key,0)+1
            if gross > 0:
                criterion = (gross+full, gross)
                old=best.get((complete,primitive))
                if old is None or criterion < old[0]:
                    best[complete,primitive] = (criterion,gross,full,sorted((i,j) for i,nb in enumerate(adj) for j in nb if i<j),menus,states)
    for k,v in sorted(totals.items()):
        print(k,v)
    for k,v in best.items():
        print("minimum",k,v)


if __name__=="__main__":
    run()
