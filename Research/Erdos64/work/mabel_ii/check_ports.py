"""Exact visit corrections with parity caps, and an independent enumerator
for a minimum routing with fixed and optional endpoints. No graph pricing.
"""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx
from check_forest import ek, edges, flags, split_graph, verify, cancel


def optima(g,f,d,t,caps):
    opts = []
    for x,y in combinations(sorted(d),2):
        for p in nx.all_simple_paths(g,x,y):
            es = edges(p)
            ordinary = set(p[1:-1])-flags(p,f)
            if es & f and not ordinary & d:
                opts.append((p,es,ordinary))
    opts.sort(key=lambda q:len(q[0]))
    best = len(g.edges)+1
    wins = []
    def search(i,used,ordinary,paths,left):
        nonlocal wins,best
        if all(left[v]==0 for v in t) and not any(x%2 for x in left.values()):
            if len(used)<best:
                best = len(used)
                wins = []
            wins.append(paths)
            return
        if len(used)+sum(value%2 for value in left.values())//2>best:
            return
        for j in range(i,len(opts)):
            p,es,u = opts[j]
            if len(used)+len(es)>best:
                break
            x,y = p[0],p[-1]
            if not left[x] or not left[y] or used & es or ordinary & u:
                continue
            left[x]-=1
            left[y]-=1
            search(j+1,used|es,ordinary|u,paths+[p],left)
            left[x]+=1
            left[y]+=1
    search(0,set(),set(),[],dict(caps)|{v:1 for v in t})
    return wins


def solve_small():
    rng = Random(387021)
    attempted = feasible = checked = shared = separate = 0
    for g in nx.graph_atlas_g():
        if len(g)<4 or len(g)>7 or len(g.edges)>10 or not nx.is_connected(g):
            continue
        for k in range(5):
            x,y,z,u = rng.sample(list(g),4)
            t = {x,y}
            d = t|{z,u}
            caps = {z:2,u:2} if k%2==0 else {z:1,u:3}
            f = {ek(*e) for e in g.edges if rng.randrange(3)==0}
            wins = optima(g,f,d,t,caps)
            attempted+=1
            feasible+=bool(wins)
            for paths in wins:
                verify(paths,f,d,t,caps)
                w,*_ = split_graph(paths)
                assert nx.is_forest(w)
                checked+=1
                separate+=any(not t & {p[0],p[-1]} for p in paths)
                shared+=any(w.degree[u]>=4 for u in w)
    assert separate and shared
    print("Parity-cap instances",attempted,"feasible",feasible,"all optimal routings",checked)
    print("Minima with interior sharing",shared,"using an optional pair",separate)


def parity_deletions():
    rng = Random(99231)
    stats = Counter()
    for _ in range(8000):
        n = 14
        t = set(range(4))
        d = t|{4,5,6}
        paths = []
        used = set()
        occupied = set()
        f = set()
        pairs = [(i,4+rng.randrange(3)) for i in t]
        if rng.random()<.5:
            pairs.append((4,5))
        for x,y in pairs:
            for j in range(80):
                p = [x]+rng.sample(sorted(set(range(n))-{x,y}),rng.randrange(2,8))+[y]
                es = edges(p)
                if not (used & es):
                    break
            else:
                break
            used |= es
            f.add(ek(*p[:2]))
            for a,b,c in zip(p,p[1:],p[2:]):
                if b in d|occupied or rng.getrandbits(1):
                    f |= {ek(a,b),ek(b,c)}
                else:
                    occupied.add(b)
            paths.append(p)
        if len(paths)==len(pairs):
            caps = Counter(x for p in pairs for x in p if x not in t)
            verify(paths,f,d,t,caps)
            stats['inputs']+=1
            cancel(paths,f,d,t,stats,quotas=caps)
    assert min(stats[k] for k in ['dropped','retained_optional','endloops','loops'])>0
    print("Parity-preserving circuit removal",dict(sorted(stats.items())))


def attachment():
    # Real graph, no formal joins. Some initially optional endpoints on the
    # old support are used an odd number of times. Every off-support
    # endpoint has even count. Check no new bridge after installing.
    rng = Random(72132)
    checked = 0
    for _ in range(1500):
        w = nx.cycle_graph(12)
        free = [13,14,15]
        pairs = []
        for y in free:
            take = rng.randint(1,5)
            pairs.extend([(rng.randrange(12),y) for _ in range(2*take)])
        for _ in range(4):
            pairs.append(tuple(rng.sample(range(12),2)))
        rng.shuffle(pairs)
        for j,(x,y) in enumerate(pairs):
            nx.add_path(w,[x,(j,1),(j,2),(j,3),y])
        assert nx.is_connected(w) and not list(nx.bridges(w))
        checked += len(pairs)
    print("Genuine attachments checked",checked)


if __name__=="__main__":
    assert __debug__
    solve_small()
    parity_deletions()
    attachment()
