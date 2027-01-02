"""Run python -B shared_rank_three_check.py with NetworkX."""
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(60307)


def exercise(G,weighted):
    for a,b in G.edges:
        G[a][b]["cost"]=rng.randint(1,17) if weighted else 1
    totals = [0,0,0]
    for a,b in nx.non_edges(G):
        options = []
        for p in nx.all_simple_paths(G,a,b):
            cost = nx.path_weight(G,p,"cost")
            options.append((cost,frozenset(p[1:-1])))
        if not options:
            continue
        previous = [(0,frozenset())]
        best_old = 0
        for rank in range(1,5):
            best = 10**9
            families = []
            for chosen in combinations(options,rank):
                cost = sum(t for t,I in chosen)
                if cost>best:
                    continue
                used = set()
                for t,I in chosen:
                    if I&used:
                        break
                    used.update(I)
                else:
                    if cost<best:
                        families = []
                        best=cost
                    families.append((chosen,used))
            if not families:
                break
            if rank>=2:
                for oldcost,U in previous:
                    assert oldcost==best_old
                    for current,_ in families:
                        t,V=max(current,key=lambda e:e[0])
                        # Deleting the whole old support outside the chosen
                        # longest path only strengthens the lower bound.
                        removed = U-V
                        assert t==min(d for d,J in options if not (J&removed))
                        assert t*rank>=best
                        totals[rank-2]+=1
            best_old = best
            previous = [(best,U) for _,U in families]
    return totals


def exponents():
    count = 0
    for d in range(1,250):
        for logk in range(1,d//20+1):
            log_rail = 1000-d
            log_rank = 1000-3*logk
            assert log_rank>log_rail+logk+d//2
            count += 1
    return count


def paired_arms():
    count = 0
    for trial in range(50):
        t = rng.randint(3,35)
        G = nx.Graph()
        old = list(range(500))
        nx.add_path(G,old)
        new = 500
        packed = []
        for i in range(5):
            steps = rng.randint(2,t)
            interior=list(range(new,new+steps-1))
            new += len(interior)
            nx.add_path(G,[i]+interior+[499-i])
            packed.append(interior)
        old_packing=set(sum(packed,[]))
        used = set()
        start = 100
        arrivals = 0
        made = 0
        for P in packed:
            arrivals_in_ear = []
            for v in P:
                if rng.randrange(3)==0:
                    continue
                l = rng.randint(1,t)
                arm=[start]+list(range(new,new+l-1))+[v]
                start += 1
                new += l-1
                nx.add_path(G,arm)
                arrivals_in_ear.append(arm)
            arrivals += len(arrivals_in_ear)
            for a,b in zip(arrivals_in_ear[::2],arrivals_in_ear[1::2]):
                path = a+P[P.index(a[-1])+1:P.index(b[-1])]+b[::-1]
                assert nx.is_simple_path(G,path)
                assert len(path)-1<=3*t
                assert not (set(path[1:-1])&set(old))
                assert not (set(path)&used)
                used.update(path)
                count += 1
                made += 1
        assert arrivals<=2*made+len(packed)
    return count


if __name__=="__main__":
    Gs = [G for G in nx.graph_atlas_g() if 4<=len(G)<=6 and nx.is_connected(G)]
    for mode in (False,True):
        data=[exercise(G,mode) for G in Gs]
        print("Weighted",mode,"graphs",len(Gs),"ranks 2,3,4",*map(sum,zip(*data)))
    print("Price separations",exponents())
    print("Disjoint marked pairs",paired_arms())
