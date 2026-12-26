"""Independent finite audit for odd_chain.md.

No imports from the project. Unlabelled tree shapes through seven come
from leaf insertion. Longitudinal constraints are solved from actual paths
of an isolated open node, and transitions include explicit row exchange.
"""
from itertools import product
from collections import Counter, defaultdict

BAD = (2, 6, 14)


def words(n):
    return tuple("".join(w) for w in product("DW", repeat=n-1)
                 if "WW" not in "".join(w) and
                 all(w[i] != "D" or w[i+2] != "D" for i in range(n-3)))


W = {i: words(i) for i in range(1, 6)}
F = {0: (None,), **W}


def rooted_code(G, v, prev=-1):
    return "(" + "".join(sorted(rooted_code(G, u, v) for u in G[v] if u != prev)) + ")"


def shapes():
    current = [(2, ((0, 1),))]
    for n in range(2, 8):
        assert len(current) == (1, 1, 2, 3, 6, 11)[n-2]
        yield from current
        new = {}
        for _, edges in current:
            for v in range(n):
                H = edges + ((v, n),)
                G = [[] for _ in range(n+1)]
                for a, b in H:
                    G[a].append(b)
                    G[b].append(a)
                key = min(rooted_code(G, i) for i in range(n+1))
                new[key] = n+1, H
        current = list(new.values())


def extend(n, edges):
    """Expand literal ordinary edges only. No virtual edge is added."""
    G = [[] for _ in range(n)]
    mark = ["."]*n
    for a, b, word in edges:
        assert a != b
        p = a
        for tag in word:
            u = len(G)
            G.append([p])
            G[p].append(u)
            mark.append(tag)
            p = u
        if b in G[p]:
            return None, None
        G[p].append(b)
        G[b].append(p)
    return G, mark


def paths(G, a, b, exclude=-1):
    costs = set()
    def visit(v, seen, length):
        if v == b:
            costs.add(length)
            return
        for u in G[v]:
            if u != exclude and u not in seen:
                seen.add(u)
                visit(u, seen, length+1)
                seen.remove(u)
    visit(a, {a}, 0)
    return costs


def valid(n, edges):
    G, mark = extend(n, edges)
    if G is None:
        return False
    for x, row in enumerate(G):
        if sum(mark[v] == "D" for v in row) > 1:
            return False
        if sum(mark[v] == "W" for v in row) > 2:
            return False
        if mark[x] == "W" and any(mark[v] == "W" for v in row):
            return False
    # Cycles and D-to-D paths. Each cycle is inspected only from its
    # smallest numbered vertex, separately from the path tests.
    def dfs(v, mask, depth, start, cycle):
        for u in G[v]:
            if cycle and u == start and depth >= 3 and not ((depth+1) & depth):
                return False
            if (cycle and u <= start) or mask & (1 << u):
                continue
            if not cycle:
                if depth + 1 in BAD and mark[u] == "D":
                    return False
                if depth == 13:
                    continue
            if not dfs(u, mask | (1 << u), depth+1, start, cycle):
                return False
        return True
    for x, z in enumerate(mark):
        if z == "D" and not dfs(x, 1 << x, 0, x, False):
            return False
    for x in range(n):  # every cycle visits an original site
        if not dfs(x, 1 << x, 0, x, True):
            return False
    return True


def stationary(q, all_shapes):
    count = Counter()
    tree_orders = Counter()
    successes = Counter()
    for n, tree in all_shapes:
        dg = [sum(v in a for a in tree) for v in range(n)]
        tree_words = []
        for text in product(W[q], repeat=n-1):
            E = tuple((a,b,w) for (a,b),w in zip(tree,text))
            if valid(n,E):
                tree_words.append(E)
        if not tree_words:
            continue
        tree_orders[n] += 1
        x, y = n, n+1
        order = sorted(range(n), key=lambda v: dg[v])
        # Need only the degree test on the completed skeleton. The root
        # edge x,y and missing x,c are both absent from the route graph.
        for c in range(n):
            for residue in range(q):
                incoming = tuple(w for k in range(1,6) if k % q == residue for w in W[k])
                def rec(j, na, nb, edges):
                    if min(na,nb) + n-j < 2:
                        return
                    if j == n:
                        G,_ = extend(n+2, edges)
                        P = paths(G,c,y,exclude=x)
                        assert len({r % 4 for r in P}) > 1, (q,n,c,edges,P)
                        count[tuple(sorted(P))] += 1
                        successes[(n,tuple(sorted(dg)))] += 1
                        return
                    v = order[j]
                    for a in ((1,) if v==c else (0,1)):
                        for b in ((None,)+incoming):
                            if dg[v] + a + (b is not None) < 3:
                                continue
                            E = list(edges)
                            if a and v!=c:
                                E.append((x,v,""))
                            if b is not None:
                                E.append((y,v,b))
                            if len(E) == len(edges) or valid(n+2,E):
                                rec(j+1, na+a, nb+(b is not None), E)
                for E in tree_words:
                    rec(0,0,0,E)
    expected = {(1,4),(2,5),(2,8),(4,7)} if q==3 else {(2,7),(3,8),(4,9)}
    assert set(count)==expected
    print("stationary", q, "admissible tree shapes by order", sorted(tree_orders.items()))
    print("  frequency by price list", sorted(count.items()))
    print("  frequency by internal order and degrees", sorted(successes.items()))


# Nodes are represented by through cost, continuing cost, endpoint pairs,
# weighted ordinary links and the two independent longitudinal potentials.
def longitudinal(n, edges, target, d):
    G,_ = extend(n, edges)
    table = [[{v % d for v in paths(G,i,j)} for j in target] for i in (0,1)]
    sols = [(a,b,c) for a,b,c in product(range(d),repeat=3)
            if all(table[i][j] == {((b,c)[j]-(0,a)[i]) % d}
                   for i,j in product(range(2),repeat=2))]
    assert len(sols)<=1
    if sols:
        a,b,c=sols[0]
        return (0,a),(b,c)


def nodes(d):
    for w in sum((W[n] for n in W), ()):
        E = ((0,1,w),)
        z = longitudinal(2,E,(0,1),d)
        if z:
            yield len(w)+1, len(w)+1, (0,1), E, *z
    if d==4:
        for a,b in ((2,4),(4,2)):
            for u,v,s,t in product(W[a],W[a],W[b],W[b]):
                E = ((0,2,u),(0,3,v),(1,2,s),(1,3,t))
                if not valid(4,E):
                    continue
                z = longitudinal(4,E,(2,3),d)
                assert z is not None
                yield 6, 0, (2,3), E, *z


def strip(items, moves):
    size=2
    pair=(0,1)
    E=[]
    for j,node in enumerate(items):
        sites=pair
        if node[2]==(2,3):
            sites += (size,size+1)
            size += 2
        for a,b,w in node[3]:
            E.append((sites[a],sites[b],w))
        pair=tuple(sites[p] for p in node[2])
        if j<len(moves):
            a,b,rev=moves[j]
            updated=list(pair)
            for t,w in enumerate((a,b)):
                if w is not None:
                    E.append((pair[t],size,w))
                    updated[t] = size
                    size += 1
            pair=tuple(updated[::-1] if rev else updated)
    return size,E


def moving(q,d,entries):
    out=defaultdict(list)
    pairs=triples=0
    for u,v in product(entries,repeat=2):
        for l,r in product(range(6),repeat=2):
            if not l+r and u[2]==v[2]==(0,1):
                continue
            if (v[0]+l+r-u[1])%q:
                continue
            for rev in (False,True):
                # Both interface positions must change by one and the
                # same normalization constant on the next entry.
                delta={(u[5][i]+(l,r)[i]-v[4][i ^ rev]) % d for i in (0,1)}
                if len(delta)>1:
                    continue
                for a,b in product(F[l],F[r]):
                    step=a,b,rev
                    if valid(*strip((u,v),(step,))):
                        out[u].append((v,step))
                        pairs += 1
    for u in list(out):
        for v,p in out[u]:
            for w,s in out.get(v,()):
                triples += 1
                h=strip((u,v,w),(p,s))
                assert not valid(*h), (q,d,h)
    expected={(5,3):(14,76),(7,3):(10,36),(3,4):(42,378)}
    n,t=expected.get((q,d),(0,0))
    # There are two arbitrary orientations per junction in this checker.
    assert (pairs,triples)==(2*n,4*t),(q,d,pairs,triples)
    if pairs:
        print("motion with row exchange",q,d,len(entries),pairs,triples)
    return pairs,triples


def free_of_direct(q):
    # After activation, any D-free ordinary link or flank is unit or
    # has one W in its open interior. The only rigid shape left for odd
    # q has its hole inside the sole band and four terminal arms.
    candidates = [(p,p,(0,1),((0,1,"W"*(p-1)),)) for p in (1,2)]
    for a,b in (("W",""), ("","W")):
        candidates.append((3,0,(2,3),((0,2,a),(0,3,a),(1,2,b),(1,3,b))))

    def forbidden(n,E):
        # Two stretches at one site and a third at a unit neighbor are
        # impossible in a common successful fold (direct_unary.md).
        incidence=[set() for i in range(n)]
        for i,(u,v,w) in enumerate(E):
            if w:
                incidence[u].add(i)
                incidence[v].add(i)
        return any(not s and max(len(incidence[a]),len(incidence[b])) >= 2
                   and len(incidence[a] | incidence[b]) >= 3 for a,b,s in E)

    states=[([s],[]) for s in candidates]
    sizes=[len(states)]
    for _ in range(3):
        updated=[]
        for items,moves in states:
            old=items[-1]
            for v,a,b,rev in product(candidates,(None,"","W"),(None,"","W"),(False,True)):
                if a is b is None and v[2]==old[2]==(0,1):
                    continue
                cost=sum(0 if w is None else 1+len(w) for w in (a,b))
                if (v[0]+cost-old[1])%q:
                    continue
                shape=items+[v],moves+[(a,b,rev)]
                n,E=strip(*shape)
                if not forbidden(n,E) and valid(n,E):
                    updated.append(shape)
        states=updated
        sizes.append(len(states))
    assert not states
    print("post-fold D-free words at q",q,sizes)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    trees=list(shapes())
    print("all unlabelled tree shapes of orders 2 to 7",len(trees))
    for p in (3,5):
        stationary(p,trees)
    result=[]
    for d in (3,4,5):
        entries=tuple(nodes(d))
        for p in (3,5,7,11,13,17):
            result.append(moving(p,d,entries))
    print("moving classes, pairs, triples, survivors",len(result),
          sum(n for n,_ in result),sum(n for _,n in result),0)
    for q in (3,5,7,11): # any larger q gives the same congruence tests as 11
        free_of_direct(q)
    print("PASS. Independent finite templates only.")
