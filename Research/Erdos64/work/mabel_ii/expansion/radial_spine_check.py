"""Local checks for radial_label_spine and radial_rigid_fans."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import random

import networkx as nx

rng = random.Random(836)
stats = Counter()


def tree_choices(k, mode):
    P = 8
    B = (P+1)*(6*k*k+1)*2**k
    width = 2*k if mode else 1
    children = [set(range(i, i+width)) for i in range(0, B+2, width)]
    children.extend({i} for i in range(2*k))
    assert len(set().union(*children)) > B
    children.pop(max(range(len(children)), key=lambda i: len(children[i])))
    large = [U for U in children if len(U)>=2*k]
    seen = set()
    if len(large)>=k:
        for U in large[:k]:
            seen.add(min(U-seen))
        assert len(seen) == k
        stats["large branch selections"] += 1
    else:
        for U in children:
            if U-seen:
                seen.add(min(U-seen))
            if len(seen)>=3*k:
                break
        assert len(seen)>=3*k
        stats["small branch selections"] += 1


def dfs_supports(G):
    r = min(G)
    T = nx.dfs_tree(G, r)
    labels = set(range(len(G),len(G)+rng.randint(3,6)))
    H = G.copy()
    q0 = min(labels)
    H.add_edge(r,q0)
    for v in sorted(set(G)-{r}):
        H.add_edge(v,rng.choice(sorted(labels)))
    labels.intersection_update(H)
    if len(labels)<2:
        return
    prices = set()
    for x,y in combinations(sorted(labels),2):
        J = H.subgraph(set(G)|{x,y})
        prices.update(len(p)-1 for p in nx.all_simple_paths(J,x,y))
    g,P = min(prices),max(prices)
    assert g>=3
    colors = {}
    for x in reversed(list(nx.topological_sort(T))):
        own = set(H[x]) & (labels-{q0})
        colors[x] = own.union(*(colors[v] for v in T[x]))
    R,branches=[r],[]
    while T[R[-1]]:
        u = R[-1]
        heavy = max(T[u],key=lambda c:len(colors[c]))
        if not colors[heavy]:
            break
        for v in T[u]:
            if v!=heavy and colors[v]:
                branches.append((v,{v}|nx.descendants(T,v)))
        R.append(heavy)
    assert set(H[R[-1]]) & (labels-{q0})
    assert len(R)-1<=P-2
    used = set()
    pairs = []
    for v,U in branches:
        exterior = set(nx.node_boundary(H,U))
        spine = exterior & set(R)
        assert spine and exterior <= labels | set(R)
        for x,y in combinations(exterior,2):
            for p in nx.all_simple_paths(H.subgraph(U|{x,y}),x,y):
                if len(p)>2:
                    assert len(p)-1<=P
                    stats["proper branch passages"] += 1
        if not colors[v]-used:
            continue
        x = min(colors[v]-used)
        used.add(x)
        walks = [p for y in spine for p in nx.all_simple_paths(H.subgraph(U|{x,y}),x,y)
                 if len(p)>2]
        shortest,longest=min(walks,key=len),max(walks,key=len)
        d,b = len(shortest)-1,len(longest)-1
        weight=max(0,g-d)
        for lam in (Fraction(2), Fraction(9,4)):
            costly = [len(p)-1 for y in (labels & exterior)-{x}
                      for p in nx.all_simple_paths(H.subgraph(U|{x,y}),x,y) if len(p)>2]
            actual = max(costly+[b+lam*weight])
            assert all(g<=t<=P for t in costly)
            if actual>P:
                assert weight>0 and b==lam*d-(lam*g-actual)
                stats["weighted changes with strict forcing"] += 1
        pairs.append((shortest,longest))
    for A,B in combinations(pairs,2):
        for p,q in zip(A,B):
            i,j=R.index(p[-1]),R.index(q[-1])
            along=R[i:j+1] if i<=j else R[j:i+1][::-1]
            result=p[:-1]+along+q[-2::-1]
            assert nx.is_simple_path(H,result) and result[0]!=result[-1]
            assert set(result[1:-1]) <= set(G)
            assert g<=len(result)-1<=P
            stats["paired minimum or maximum"] += 1
    stats["colored DFS trees"] += 1


def arrivals(G):
    for s,t in combinations(G,2):
        paths=list(nx.all_simple_paths(G,s,t))
        menu=sorted({len(p)-1 for p in paths})
        for a,b in zip(menu,menu[1:]):
            if b-a<=1:
                continue
            low=[p for p in paths if len(p)-1<=a]
            F=nx.Graph()
            for p in low:
                nx.add_path(F,p)
            misses=set(G)-set(F)
            if b>=3*a+2:
                assert misses
            for W in nx.connected_components(G.subgraph(misses)):
                labels=set(nx.node_boundary(G,W))
                assert labels <= set(F) and len(labels)>=2
                for x,y in combinations(labels,2):
                    best=a+1
                    for u,v in [(x,y),(y,x)]:
                        for A in nx.all_simple_paths(F,s,u,cutoff=a):
                            for B in nx.all_simple_paths(F,t,v,cutoff=a):
                                if set(A).isdisjoint(B):
                                    best=min(best,len(A)+len(B)-2)
                    assert best<=a
                    if not any({x,y} <= set(p) for p in low):
                        stats["different low witnesses"]+=1
                    for p in nx.all_simple_paths(G.subgraph(W|{x,y}),x,y):
                        if len(p)>2:
                            assert b-a<=len(p)-1<=menu[-1]
                            stats["actual gap exits"]+=1
                    stats["two-contact arrival comparisons"]+=1


def fixed_label_cases():
    for _ in range(1200):
        menus=[[rng.randrange(2,120) for _ in range(rng.randrange(1,9))]
               for _ in range(rng.randrange(2,9))]
        M=max(min(A) for A in menus)
        for lam in (Fraction(2),Fraction(21,10)):
            B=max(max(A)+lam*(M-min(A)) for A in menus)
            assert B-lam*M == max(max(A)-lam*min(A) for A in menus)
            stats["constant per-label alignments"]+=1
    for p in range(20,61):
        # x to d along a rail, back through w and the exterior core.
        G=nx.path_graph(p+1)
        nx.add_path(G,[0,p+1,p+2,p])
        u,v=p-3,p-1
        for y,x in [(u,p+3),(v,p+5)]:
            nx.add_path(G,[y,x,x+1])
        short=[p+4,p+3,*range(u,v+1),p+5,p+6]
        long=[p+4,p+3,*range(u,-1,-1),p+1,p+2,p,p-1,p+5,p+6]
        assert nx.is_simple_path(G,short) and nx.is_simple_path(G,long)
        assert len(long)-1 > 3*(len(short)-1)
        stats["paired strip routes"]+=1
    for s in range(1,20):
        B=2*(s+1)**2
        for _ in range(40):
            values=[0]*rng.randint(1,s+1)
            for _ in range(rng.randint(0,B)):
                values[rng.randrange(len(values))]+=1
            removed=max(values)
            assert sum(values)-removed+s<=B
            stats["retained component debts"]+=1


def arithmetic():
    for _ in range(10000):
        P=rng.randint(2,100000)
        g=rng.randint(2,P)
        d=rng.randint(1,P)
        b=rng.randint(d,P)
        E=rng.randint(0,100)
        lam=Fraction(rng.randint(200,300),100)
        w=max(g-d,0)
        if P+E < lam*g <= max(P,b+lam*w)+E:
            assert d<g and b>=lam*d-E
            stats["rational weight deductions"]+=1
        for k in [2,1+int(P**.5)]:
            B=(P+1)*(6*k*k+1)*2**k
            u=B+P+3
            M=1+E+(1+P.bit_length())*u*(u-1)//2
            assert M.bit_length() <= 2*k+12*P.bit_length()+12
            stats["bit-length comparisons"]+=1


def zigzags():
    for n in range(2,16):
        for _ in range(5):
            t=rng.randint(n,3*n+2)
            G=nx.path_graph(20*t)
            axes=[(i,j) for i,j in product(range(t//2),range(t//2,t)) if rng.random()<.28]
            for color in range(t):
                entries=[(i,j) for i,j in axes if (i+j)%t==color]
                lst=[]
                for x,y in entries:
                    coords=[(20*x+i,20*y+18-i) for i in range(rng.randint(2,10))]
                    paths=[]
                    for i,j in coords:
                        z=G.number_of_nodes()
                        path=[i,*range(z,z+rng.randint(1,4)),j]
                        nx.add_path(G,path)
                        paths.append(path)
                    total=sum(len(p)-1 for p in paths)
                    if len(paths)%2:
                        paths.remove(min(paths,key=len))
                    assert sum(len(p)-1 for p in paths)*2>=total
                    for k,p in enumerate(paths):
                        if k%2:
                            p=p[::-1]
                        if lst:
                            a,b=lst[-1],p[0]
                            step=1 if a<b else -1
                            lst.extend(range(a+step,b,step))
                        lst.extend(p)
                    assert lst[-1]//20==x
                if lst:
                    assert nx.is_simple_path(G,lst)
                    stats["joined zigzag paths"]+=1


if __name__=="__main__":
    for k in range(2,6):
        for mode in [False,True]:
            tree_choices(k,mode)
    for H in nx.graph_atlas_g():
        if 4<=len(H)<=7 and nx.is_connected(H) and H.size()<=10:
            dfs_supports(H)
            if nx.is_biconnected(H):
                arrivals(H)
    arithmetic()
    fixed_label_cases()
    zigzags()
    for name in sorted(stats):
        print(name,stats[name])
    print("All checks passed")
