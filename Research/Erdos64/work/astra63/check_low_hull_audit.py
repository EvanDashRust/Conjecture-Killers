"""Independent finite controls for the rooted low hull and formal tree cuts."""
from collections import Counter
from itertools import combinations
from random import Random


def pairs(it):
    return combinations(sorted(it), 2)


def low_hull_counts():
    totals = Counter()
    for n in range(2,6):
        V = list(range(n))
        edges = list(pairs(V))
        for graph in range(1 << len(edges)):
            adj = [set() for _ in V]
            for j,(u,v) in enumerate(edges):
                if graph >> j & 1:
                    adj[u].add(v)
                    adj[v].add(u)
            paths = {}
            for u in V:
                stack = [(u, (u,),1 << u)]
                while stack:
                    i,vs,mask = stack.pop()
                    if u <= i:
                        used = tuple((a,b) if a<b else (b,a) for a,b in zip(vs,vs[1:]))
                        paths.setdefault((u,i), []).append((len(vs)-1,mask,used))
                    for j in adj[i]:
                        if not mask >> j & 1:
                            stack.append((j,vs+(j,),mask | (1<<j)))
            if len(paths) < n*(n+1)//2:
                continue
            totals['graphs'] += 1
            for H in range(1,n):
                menus = {p: [(d,m,e) for d,m,e in pp if d <= H] for p,pp in paths.items()}
                for mask in range(1,1<<n):
                    Z = [x for x in V if mask >> x & 1]
                    if len(Z)<2:
                        continue
                    for anchor in [None]+Z:
                        tested = [p for p in pairs(Z) if anchor is None or anchor in p]
                        if not all(menus[p] for p in tested):
                            continue
                        totals['hulls'] += 1
                        E = set()
                        hull = 0
                        for p in tested:
                            for d,m,e in menus[p]:
                                E.update(e)
                                hull |= m
                        vertices = [x for x in V if hull >> x & 1]
                        flanks = {(x,y):[(d,m) for d,m,e in menus[tuple(sorted((x,y)))]
                                          if E.issuperset(e)] for x in vertices for y in Z}
                        for u,v in pairs(vertices):
                            ok = any(d+f <= H and not m & r for p in tested
                                     for a,b in (p, p[::-1])
                                     for d,m in flanks[u,a] for f,r in flanks[v,b])
                            assert ok
                            totals['flanks'] += 1
                            if anchor in (u,v):
                                totals['anchor source'] += 1
                            if not any(m >> u & m >> v & 1 for p in tested for d,m,e in menus[p]):
                                totals['no common witness'] += 1
                        if not any(d == H+1 for p in tested for d,m,e in paths[p]):
                            assert E == {(x,y) for x,y in pairs(vertices) if x in adj[y]}
                            totals['induced'] += 1
    print(dict(totals))


def forest_components(adj,nodes):
    todo = set(nodes)
    result = []
    while todo:
        new = {todo.pop()}
        cc = set()
        while new:
            i = new.pop()
            cc.add(i)
            extra = adj[i] & todo
            new.update(extra)
            todo -= extra
        result.append(cc)
    return result


def add_edge(adj,x,y):
    adj.setdefault(x,set()).add(y)
    adj.setdefault(y,set()).add(x)


def tree(rng):
    # Real bipartite site/block tree. A formal attachment at a new interior
    # site may increase a degree-two block to a formal central block.
    T = {}
    add_edge(T,0,-1)
    add_edge(T,1,-1)
    leaves = {0,1}
    v,b = 1,-1
    for _ in range(rng.randint(1,35)):
        root = rng.choice(sorted(leaves))
        leaves.remove(root)
        central = rng.choice((True,False))
        if central:
            b -= 1
            add_edge(T,root,b)
        for _ in range(rng.randint(2,4)):
            if not central:
                b -= 1
                add_edge(T,root,b)
            v += 1
            leaves.add(v)
            add_edge(T,b,v)
    realdegree = {u:len(adj) for u,adj in T.items() if u<0}
    formal = {u for u in T if u>=0 and u not in leaves and rng.randrange(7)==0}
    for c in realdegree:
        if rng.randrange(8)==0:
            for _ in range(rng.randint(1,4)):
                v += 1
                formal.add(v)
                add_edge(T,c,v)
    return T,leaves,realdegree,formal


def trim(T,cc,real):
    part = set(cc)
    if len(part & real) < 2:
        return set()
    active = {v:len(part & T[v]) for v in cc}
    queue = {v for v in cc-real if active[v]<2}
    while queue:
        i = queue.pop()
        part.remove(i)
        for j in T[i] & part:
            active[j] -= 1
            if active[j] < 2 and j not in real:
                queue.add(j)
    return part

def trees_counts():
    rng = Random(1638664195)
    totals = Counter()
    for _ in range(4000):
        T,leaves,rdeg,formal = tree(rng)
        p = len(formal)
        n = len(leaves)
        offset = {0:0}
        stack = [0]
        while stack:
            i = stack.pop()
            for v in T[i]:
                if v not in offset:
                    offset[v] = offset[i]+int(v<0)
                    stack.append(v)
        assert sum(len(T[b]) for b in rdeg) <= 20*(n+p)
        R = rng.randint(2,9)
        to_cut = min(({b for b in rdeg if offset[b] % R==j} for j in range(R)),
                     key=lambda bs:sum(len(T[b]) for b in bs))
        forced = {b for b in rdeg if rdeg[b]==2 and len(T[b])>=3}
        assert sum(len(T[b]) for b in forced) <= 3*p
        deleted = to_cut | forced
        e = sum(len(T[b]) for b in deleted)
        assert e*R <= 20*(n+p)+3*p*R
        adjacent = set().union(*(T[b] for b in deleted))
        pieces = forest_components(T,set(T)-deleted)
        retained = set()
        witnesses = set()
        marks = set()
        kept_contacts = set()
        for part in pieces:
            keep = trim(T,part,leaves)
            retained |= keep
            if not keep:
                if part & leaves:
                    marks |= part & leaves
                    assert part & (formal | adjacent)
                continue
            assert keep & leaves == part & leaves
            kept_contacts |= keep & leaves
            marks |= (formal|adjacent) & keep
            for branch in forest_components(T,part-keep):
                meet = [(i,j) for i in keep for j in T[i] & branch]
                assert len(meet)==1
                i,j = meet[0]
                v = i if i>=0 else j
                marks.add(v)
                assert not branch & leaves
                choices = branch & (formal | adjacent)
                assert choices and not choices & witnesses
                witnesses |= choices
                totals['trimmed branches'] += 1
        assert len(pieces)<=1+e
        assert len(marks)<=5*(p+e)
        off = Counter()
        for b in retained & set(rdeg):
            if len(T[b])<3:
                continue
            assert rdeg[b] >= 3
            assert len(T[b] & retained) >= 2
            for v in T[b]-retained:
                assert v in marks
                off[v]+=1
            totals['accessible centers'] += 1
        assert all(nmarks==1 for nmarks in off.values())
        assert n <= len(kept_contacts) + 1 + e
        totals['trees'] += 1
        totals['real leaves'] += n
        totals['formal leaves'] += p
        totals['forced node deletions'] += len(forced)
        totals['off subtree marks'] += len(off)
    print(dict(totals))


if __name__ == '__main__':
    assert __debug__
    trees_counts()
    low_hull_counts()
