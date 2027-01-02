"""Finite checks for the analytic all-level repair bound."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def checks():
    cnt=Counter()
    for i in range(10,81):
        w=1<<i
        b=256*w
        q=(1<<16)*b*b
        assert 8192*(w//16)==2*b
        assert 100*(6*b+6)*8300+404*q<=600*q
        assert 216*(q-4*b)>=200*q
        assert 100*(3*b+3)*8500+303*q<=400*q
        assert 308*(q-4*b)>=300*q
        for j in [1,252*q-1,252*q,252*q+1,256*q]:
            p=(256*q if j<=252*q else 512*q)-j
            assert 4*q<=p<=300*q
            cnt["single-arm endpoints"]+=1
        for j in [1,122*q-1,122*q,122*q+1,128*q]:
            p=(128*q if j<=122*q else 256*q)-j
            assert 6*q<=p<=200*q
            cnt['dyadic endpoints']+=1
    for w in (1024,2048,4096,8192):
        b=256*w
        # 5b is always a period. Work on multiples of 5 only.
        count=sum(2*i%b<=w//64 for i in range(5,5*b+1,5))
        assert count>=w//128
        cnt["periods"]+=1
    # Verify the outside count directly on small forests at all possible
    # permitted radii and greedy orders. Long paths make small cuts sharp.
    rng=Random(641311)
    for _ in range(80):
        T=nx.path_graph(40) if rng.randrange(2) else nx.random_labeled_tree(40,seed=rng)
        T.remove_edges_from(rng.sample(list(T.edges),rng.randrange(8)))
        reach=dict(nx.all_pairs_shortest_path_length(T))
        for r in range(7):
            order=list(T)
            rng.shuffle(order)
            stations=[]
            for p in order:
                if all(reach[p].get(y,100)>2*r for y in stations):
                    stations.append(p)
            n=len(stations)
            c=sum(bool(set(stations)&U) for U in nx.connected_components(T))
            balls=[{w for w,d in reach[p].items() if d<=r} for p in stations]
            assert all(not a&b for a,b in combinations(balls,2))
            assert n+(n-c)*r<=len(set().union(*balls))
            cnt["external counts"]+=1
    T=nx.balanced_tree(2,6)
    d=dict(nx.all_pairs_shortest_path_length(T))
    for r in range(1,6):
        balls={u:{v for v in T if d[u][v]<=r} for u in T}
        assert all(nx.is_connected(T.subgraph(x)) for x in balls.values())
        for a,b in combinations(T,2):
            assert bool(balls[a]&balls[b])==(d[a][b]<=2*r)
            cnt["tree pairs"]+=1
    print(sorted(cnt.items()))


if __name__=="__main__":
    checks()
