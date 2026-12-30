"""Finite physical tile bookkeeping. No assumed values of the theoretical constants."""
from collections import Counter
from itertools import combinations
import networkx as nx

counts=Counter()
for g in nx.graph_atlas_g():
    if len(g)<3 or not nx.is_connected(g) or g.number_of_edges()>len(g)+2:
        continue
    limit=max([4]+[len(c)+1 for c in nx.simple_cycles(g)])
    for s,t in combinations(sorted(g),2):
        P=max(nx.all_simple_paths(g,s,t),key=len)
        if len(P)<4:
            continue
        ids={v:i for i,v in enumerate(P)}
        groups=[]
        for W in nx.connected_components(g.subgraph(set(g)-set(P))):
            f={ids[u] for v in W for u in g[v] if u in ids}
            assert max(f)-min(f)<limit
            groups.append((set(W),min(f),max(f)))
        assert all(abs(ids[x]-ids[y])<limit for x,y in g.edges() if x in ids and y in ids)
        for B in (2,3):
            used=set()
            sums={0}
            count_def=0
            for i in range(0,len(P)-1,B):
                j=min(i+B,len(P)-1)
                sites=set(P[i:j+1])
                for W,l,h in groups:
                    if i<=l and h<=j and not W & used:
                        sites.update(W)
                H=g.subgraph(sites)
                lost={u for u in H if H.degree(u)!=g.degree(u)}
                assert all(u in ids and min(ids[u]-i,j-ids[u])<limit for u in lost)
                assert not used & (sites-{P[i]})
                used.update(sites)
                count_def+=sum(g.degree(x)<3 for x in H)
                lengths={len(q)-1 for q in nx.all_simple_paths(H,P[i],P[j])}
                assert max(lengths)==j-i
                sums={a+b for a in sums for b in lengths}
                counts['tiles']+=1
            assert count_def<=2*sum(d<3 for _,d in g.degree())
            actual={len(q)-1 for q in nx.all_simple_paths(g,s,t)}
            assert sums<=actual
            counts['independent sums']+=1
for key,num in sorted(counts.items()):
    print(key,num)
