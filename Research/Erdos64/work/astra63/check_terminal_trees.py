"""Deterministic finite controls for terminal_trees.md, standard Python only."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

rng = Random(640319)
tot = Counter()


def serial_nodes(tree, arms, specs, physical=False):
    # Attribute one list per original edge, with (number of poles, total joins).
    # The serial mock pole is K4 - e, with degree-two terminals, prices {2,3}.
    nodes = {(side, i) for side in (0,1) for e in tree for i in e}
    nodes.update((side, i) for side in (0,1) for i in arms)
    ident = {v:v for v in nodes}
    edges = []
    def join_node(x):
        ident[x] = x
        return x
    def rep(v):
        while v != ident[v]:
            v = ident[v]
        return v
    def join(a,b,d):
        if not d:
            assert rep(a) != rep(b)
            ident[rep(a)] = rep(b)
        elif d == 1:
            edges.append((a,b,None))
        else:
            assert d == 2
            c = join_node(('x',len(ident)))
            edges.extend([(a,c,None),(c,b,None)])
    def insert(a,b,charges,id,start):
        p = a
        for k,g in enumerate(charges[:-1], start):
            tag = ('p',id,k)
            q = join_node(tag+('a',))
            t = join_node(tag+('b',))
            join(p,q,g)
            if physical:
                x = join_node(tag+('x',))
                y = join_node(tag+('y',))
                for u,v in ((q,x),(q,y),(x,t),(y,t),(x,y)):
                    edges.append((u,v,tag))
            else:
                edges.append((q,t,tag))
            p = t
        join(p,b,charges[-1])
    for i,(k,d) in enumerate(specs):
        if i < len(tree):
            a,b = tree[i]
            n = rng.randint(0,k)
            costs = [1]*min(d,k+2)+[0]*max(0,k+2-d)
            if d > k+2:
                costs[0] += 1
            rng.shuffle(costs)
            insert((0,a),(0,b),costs[:n+1],i,0)
            insert((1,a),(1,b),costs[n+1:],i,n)
        else:
            a = arms[i-len(tree)]
            costs = [1]*min(d,k+1)+[0]*max(0,k+1-d)
            if d > k+1:
                costs[0] += 1
            rng.shuffle(costs)
            insert((0,a),(1,a),costs,i,0)
    names = {rep(v) for v in ident}
    names = {v:i for i,v in enumerate(sorted(names,key=str))}
    return [(names[rep(u)],names[rep(v)],t) for u,v,t in edges]


def circuits(edges):
    g = defaultdict(list)
    for i,(u,v,t) in enumerate(edges):
        assert u!=v
        g[u].append((v,i))
        g[v].append((u,i))
    def go(u):
        for v,i in g[u]:
            if i in path or v<s:
                continue
            if v==s:
                if i>path[0]:
                    yield [edges[p] for p in path+[i]]
            elif v not in seen:
                path.append(i)
                seen.add(v)
                yield from go(v)
                seen.remove(v)
                path.pop()
    for s in g:
        path = []
        seen = {s}
        yield from go(s)


def route(tree,u,v,back=None):
    if u==v:
        return []
    for i,(a,b) in enumerate(tree):
        if u in (a,b) and i!=back:
            rest = route(tree,a+b-u,v,i)
            if rest is not None:
                return [i]+rest


def test(tree,arms,specs,physical=False):
    edges = serial_nodes(tree,arms,specs,physical)
    if physical:
        assert len({tuple(sorted((u,v))) for u,v,t in edges}) == len(edges)
        deg = Counter(x for u,v,t in edges for x in (u,v))
        assert min(deg.values())>=2
        assert len(deg)==sum(3*n+t for n,t in specs)+2-len(arms)
        tot['tree_order_checks']+=1
        assert sum(d==2 for d in deg.values())<=1
    exp = Counter()
    for i,j in combinations(range(len(arms)),2):
        items = [i+len(tree),j+len(tree)]+route(tree,arms[i],arms[j])
        ids = frozenset(('p',i,k) for i in items for k in range(specs[i][0]))
        assert ids
        exp[ids,sum(specs[i][1] for i in items)]+=1
    got = Counter()
    for C in circuits(edges):
        names = Counter(t for u,v,t in C if t is not None)
        if physical and len(names)==1 and sum(names.values())==len(C):
            tot['internal_cycles']+=1
            continue
        if physical:
            assert all(n in (2,3) for n in names.values())
        else:
            assert all(n==1 for n in names.values())
        got[frozenset(names),len(C)-sum(names.values())]+=1
        tot['physical_crossings' if physical else 'formal_crossings']+=1
    if physical:
        exp = Counter({k:n*4**len(k[0]) for k,n in exp.items()})
    assert exp == got,(tree,arms,specs,exp,got)
    tot['physical_trials' if physical else 'formal_trials']+=1


for n in range(1,6):
    for repno in range(60):
        tree = [(rng.randrange(i),i) for i in range(1,n)]
        deg = Counter(y for e in tree for y in e)
        arms = [i for i in range(n) for j in range(max(0,3-deg[i]))]
        arms.extend(rng.randrange(n) for j in range(rng.randrange(2)))
        specs = []
        for i in range(len(tree)+len(arms)):
            isarm = i>=len(tree)
            k = rng.randrange(1 if isarm else 0,4)
            cap = k+1+(not isarm)
            specs.append((k,rng.randint(0,cap)))
        if repno%2==0:
            j = rng.randrange(len(specs))
            k = specs[j][0]
            specs[j] = (k,k+2+(j<len(tree)))
        test(tree,arms,specs)

# Full enumeration of one-spare, zero-spare and contracted junctions in
# a pair of trivalent centers. Every arm gets one genuine K4 - e pole.
for ds in product(range(4),repeat=5):
    if sum(d>2 for d in ds)>1:
        continue
    test([(0,1)],[0,0,1,1],[(0,ds[0])]+[(1,d) for d in ds[1:]],True)

# A separate ring has k available joins, as opposed to k+1 on a path.
# Use the same physical mock poles, splitting their middle edge to
# reserve one real bivalent when s=1. Count vertices and degrees directly.
def ring(k,t,s):
    slots=[min(1,max(0,t-i)) for i in range(k)]
    for i in range(max(0,t-k)):
        slots[i]+=1
    assert sum(slots)==t
    nodes=list(range(4*k))
    edges=[]
    for i in range(k):
        a,b,c,d=range(4*i,4*i+4)
        edges.extend(((a,c),(a,d),(b,c),(b,d)))
        if i==0 and s:
            x=len(nodes)
            nodes.append(x)
            edges.extend(((c,x),(x,d)))
        else:
            edges.append((c,d))
        r=4*((i+1)%k)
        if slots[i]==0:
            nodes[b]=r
        elif slots[i]==1:
            edges.append((b,r))
        else:
            x=len(nodes)
            nodes.append(x)
            edges.extend(((b,x),(x,r)))
    pairs=[tuple(sorted((nodes[a],nodes[b]))) for a,b in edges]
    assert len(set(pairs))==len(pairs) and all(a!=b for a,b in pairs)
    deg=Counter(a for pair in pairs for a in pair)
    assert min(deg.values())>=2
    assert len(deg)==4*k+s-k+t
    result=sum(v==2 for v in deg.values())
    assert result==s+max(0,t-k)
    assert (result<=1)==(t<=k+1-s)
    tot['ring_placements']+=1
    if t==k+2-s:
        assert result==2
        tot['first_illegal_totals']+=1

for k in range(2,33):
    for s in (0,1):
        for t in range(k+3-s):
            ring(k,t,s)

for k,v in sorted(tot.items()):
    print(k,v)
