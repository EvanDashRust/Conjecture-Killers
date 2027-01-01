"""Exact enumeration and constructive checks of the shared-visit routing.
W splits only terminal uses. Paths are still simple after labels are restored.
"""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def ek(x,y):
    return (x,y) if x<y else (y,x)


def edges(path):
    return {ek(x,y) for x,y in zip(path,path[1:])}


def flags(path,f):
    return {v for x,v,y in zip(path,path[1:],path[2:])
            if ek(x,v) in f and ek(v,y) in f}


def verify(paths,f,d,t,quotas=None):
    used = set()
    ords = set()
    ends = []
    optional = Counter()
    for p in paths:
        assert len(p)==len(set(p))>=2
        assert p[0] in d and p[-1] in d
        if quotas is None:
            assert {p[0],p[-1]} & t
        else:
            optional.update(x for x in (p[0],p[-1]) if x not in t)
        es = edges(p)
        assert es & f and not (es & used)
        used |= es
        un = set(p[1:-1])-flags(p,f)
        assert not un & (ords | d)
        ords |= un
        ends.extend([v for v in (p[0],p[-1]) if v in t])
    assert sorted(ends)==sorted(t)
    if quotas is not None:
        assert set(optional) <= set(quotas)
        for v,n in quotas.items():
            assert 0<=optional[v]<=n and (optional[v]-n)%2==0
    return used


def split_graph(paths):
    w = nx.Graph()
    mate = {}
    terminal = {}
    for i,p in enumerate(paths):
        s,r = ~int(2*i), ~int(2*i+1)
        terminal[s],terminal[r] = p[0],p[-1]
        q = (s,)+tuple(p[1:-1])+(r,)
        nx.add_path(w,q)
        for a,b,c in zip(q,q[1:],q[2:]):
            mate[b,a] = c
            mate[b,c] = a
    return w,mate,terminal


def cancel(paths,f,d,t,stats,quotas=None):
    w,mate,term = split_graph(paths)
    cycles = nx.cycle_basis(w)
    if not cycles:
        return False
    for cycle in cycles:
        stats["deletions"]+=1
        m = mate.copy()
        for a,b,c in zip(cycle[-1:]+cycle[:-1],cycle,cycle[1:]+cycle[:1]):
            x,y = m.pop((b,a)),m.pop((b,c))
            if x==c:
                assert y==a
            else:
                assert ek(b,term.get(x,x)) in f or ek(b,term.get(y,y)) in f
                m[b,x],m[b,y] = y,x
                stats["joins"]+=1
        todo = set(term)
        out = []
        while todo:
            start = min(todo)
            todo.remove(start)
            prev = start
            v = next(iter(w[start]))
            p = [term[start]]
            while v not in term:
                assert len(p)<=w.number_of_edges()
                p.append(v)
                prev,v = v,m[v,prev]
            todo.remove(v)
            p.append(term[v])
            if not t & {p[0],p[-1]}:
                if quotas is None or p[0]==p[-1]:
                    stats["dropped"]+=1
                    continue
                stats["retained_optional"]+=1
            assert p[0]!=p[-1] and edges(p)&f
            while len(p)!=len(set(p)):
                # Eliminate a loop in the physical vertex identities, even
                # when the repeated site is the original terminal itself.
                i,j = next((i,j) for j in range(1,len(p))
                           for i in range(j) if p[i]==p[j])
                stats["endloops" if i==0 or j==len(p)-1 else "loops"]+=1
                p = p[:i+1]+p[j+1:]
                assert edges(p)&f
            out.append(p)
        original = {e for p in paths for e in edges(p)}
        assert verify(out,f,d,t,quotas) < original
    return True


def exact(g,f,d,t):
    # Enumerate all globally optimal edge-disjoint feasible families.
    choices = {}
    for x in t:
        bank = []
        for y in d-{x}:
            for p in nx.all_simple_paths(g,x,y):
                es = edges(p)
                if es & f:
                    un = set(p[1:-1])-flags(p,f)
                    if not (un & d):
                        bank.append((tuple(p),es,un))
        choices[x] = sorted(bank,key=lambda r:len(r[0]))
    best = g.number_of_edges()+1
    win = []
    def search(todo, used, un, paths):
        nonlocal best,win
        if not todo:
            if len(used)<best:
                best = len(used)
                win = []
            win.append(paths)
            return
        x = min(todo)
        for p,es,u in choices[x]:
            if len(used)+len(es)>best:
                break
            if p[-1] in t-todo or es & used or un & u:
                continue
            search(todo-{x,p[-1]},used|es,un|u,paths+[p])
    search(t,set(),set(),[])
    return win


def min_test():
    rng = Random(1980312)
    cases = solved = opted = sharing = 0
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_connected(g):
            continue
        for _ in range(3):
            k = rng.randint(2,min(len(g),5))
            d = set(rng.sample(list(g),k))
            t = set(rng.sample(sorted(d),rng.randint(1,k)))
            f = {ek(*e) for e in g.edges if rng.randrange(4)==0}
            cases += 1
            opt = exact(g,f,d,t)
            if opt:
                solved += 1
            for paths in opt:
                opted += 1
                used = verify(paths,f,d,t)
                w,_,_ = split_graph(paths)
                assert w.number_of_edges()==len(used)
                assert nx.is_forest(w)
                high = [q for _,q in w.degree if q>=4]
                assert sum(high)<=4*len(t)
                sharing += bool(high)
                # A shorter F connection confined to one unshared segment
                # would contradict length optimality even when its price is high.
                for p in paths:
                    for x,y in combinations(range(1,len(p)-1),2):
                        u,v = p[x],p[y]
                        if u in d or v in d or w.degree[u]>2 or w.degree[v]>2:
                            continue
                        if ek(u,v) in f-used:
                            assert y-x<=1
    assert sharing>0
    print("Atlas routing instances",cases,"feasible",solved,
          "all minima",opted,"with shared interior",sharing)


def cancellation_test():
    stats = Counter()
    rng = Random(197189)
    for _ in range(18000):
        k = rng.randrange(2,6)
        t = set(range(k))
        d = set(range(k+2))
        used = set()
        plain = set()
        f = set()
        paths = []
        for i in range(k):
            for j in range(40):
                q = [x for x in range(k+7) if x!=i]
                end = k+rng.randrange(2)
                q.remove(end)
                p = [i]+rng.sample(q,rng.randrange(2,7))+[end]
                es = edges(p)
                if not (es & used):
                    break
            else:
                break
            used |= es
            for a,b,c in zip(p,p[1:],p[2:]):
                if b in d|plain or rng.getrandbits(1):
                    f.update([ek(a,b),ek(b,c)])
                else:
                    plain.add(b)
            f.add(ek(*p[:2]))
            paths.append(p)
        if len(paths)==k:
            stats["feasible"]+=1
            verify(paths,f,d,t)
            if cancel(paths,f,d,t,stats):
                stats["cyclic"]+=1
    for field in ['deletions','joins','loops','endloops','dropped']:
        assert stats[field]>0
    print("Constructive circuit removal",dict(sorted(stats.items())))


if __name__=="__main__":
    assert __debug__
    min_test()
    cancellation_test()
