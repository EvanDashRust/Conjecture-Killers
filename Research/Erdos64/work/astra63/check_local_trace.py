"""Small independent finite checks for support_trace_product and local_trace_barrier."""
from itertools import combinations
from collections import Counter


def bits(mask):
    while mask:
        yield (mask & -mask).bit_length() - 1
        mask &= mask - 1


def subspaces(m):
    # Generate all subspaces by adding a vector outside the current space.
    seen = {frozenset([0])}
    todo = list(seen)
    while todo:
        C = todo.pop()
        yield C
        for x in range(1, 1 << m):
            if x in C:
                continue
            bigger = C | {y ^ x for y in C}
            if bigger not in seen:
                seen.add(bigger)
                todo.append(bigger)


def gf_table(q):
    poly = {16: 0b10011, 32: 0b100101}[q]

    def times(a, b):
        v = 0
        while b:
            if b & 1:
                v ^= a
            b >>= 1
            a <<= 1
            if a & q:
                a ^= poly
        return v

    table = [[times(a, b) for b in range(q)] for a in range(q)]
    powers = [[1] for _ in range(q)]
    for a in range(q):
        for i in range(1, q):
            powers[a].append(table[powers[a][-1]][a])
        assert powers[a][-1] == int(a != 0)
    trace = []
    for a in range(q):
        v = 0
        for j in range(q.bit_length()-1):
            v ^= powers[a][1 << j]
        assert v in [0,1]
        trace.append(v)
    return table, powers, trace


fields = {q: gf_table(q) for q in (16,32)}


def product(A,B,table):
    out = {}
    for s,a in A.items():
        for t,b in B.items():
            if not s & t:
                out[s | t] = out.get(s | t,0) ^ table[a][b]
    return {s:a for s,a in out.items() if a}


def power(x):
    return x > 0 and not x & (x-1)


def valuation(C):
    # Expand the ordinary weight enumerator at 1 by binary binomials.
    f = 0
    for x in C:
        n = x.bit_count()
        k = n
        while True:
            f ^= 1 << k
            if not k:
                break
            k = (k-1) & n
    return min(bits(f))


def verify(C, weights, q, check_rank=True):
    table, powers, trace = fields[q]
    assert sum(weights) < q-1
    circuits = [s for s in C if s and not any(t and t != s and t & s == t for t in C)]
    costs = {s:sum(weights[i] for i in bits(s)) for s in C}
    allprod = {0:1}
    wanted = {0:1}
    for s in circuits:
        allprod = product(allprod,{0:1,s:1},table)
        if power(costs[s]):
            wanted = product(wanted,{0:1,s:1},table)
    assert allprod == {s:1 for s in C}
    for b in [0,1]:
        norm = {0:1}
        for x in range(1,q):
            if trace[x] == b:
                norm = product(norm,{s:powers[x][q-1-d] for s,d in costs.items()},table)
        assert norm == wanted
    if check_rank:
        for s in C:
            sub = [t for t in C if t & s == t]
            k = len(sub).bit_length()-1
            assert valuation(sub) >= k
            signatures = {tuple((v >> i) & 1 for v in sub) for i in bits(s)}
            # Using all rows of the code instead of a basis leaves equality
            # of columns unchanged.
            if len(signatures) == k:
                D = [t for t in circuits if t & s == t]
                sizes = [t.bit_count() for t in D]
                v = valuation(sub)
                assert sum(d & -d for d in sizes) == v
                assert 2*sum(d for d in sizes if power(d)) >= 3*v-s.bit_count()
    return wanted


def theta(lengths):
    block = []
    edges = 0
    for n in lengths:
        block.append(((1 << n) - 1) << edges)
        edges += n
    return {sum(part) for k in range(0,len(lengths)+1,2) for part in combinations(block,k)}


def independent(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return list(pivots.values())


def cofactor_test(C,m):
    # Independent evaluation of the diagonal cofactors at all binary t.
    basis = independent(C)
    r = len(basis)
    if r == 0:
        return 0
    columns = [sum(((v >> i) & 1) << j for j,v in enumerate(basis)) for i in range(m)]
    rows = {sum(1 << i for i,c in enumerate(columns) if (z & c).bit_count() % 2):z
            for z in range(1 << r)}
    assert set(rows) == C
    ctrls = [0] * m
    for t in range(1 << m):
        direct = 0
        for s,z in rows.items():
            if not power(s.bit_count()):
                continue
            M = [0]*r
            for i in bits(t & ~s):
                x = columns[i]
                for j in bits(x):
                    M[j] ^= x
            for j in range(r):
                minor = [v & ~(1 << j) for i,v in enumerate(M) if i != j]
                if len(independent(minor)) == r-1:
                    direct ^= 1 << j
        predicted = 0
        for I in combinations(bits(t),r-1):
            mask = sum(1 << i for i in I)
            comp = [s for s in C if s and not (s & mask)]
            if len(comp) == 1 and power(comp[0].bit_count()):
                predicted ^= rows[comp[0]]
        assert direct == predicted
        for i,c in enumerate(columns):
            ctrls[i] += (direct & c).bit_count() % 2
    for i in range(m):
        target = any(s & (1 << i) and power(s.bit_count())
                     and not any(v and v != s and v & s == v for v in C)
                     for s in C)
        assert ctrls[i] >= (1 << (m-r+1)) if target else not ctrls[i]
    return 1 << m


def code_checks():
    counts = []
    total = 0
    for m in range(1,6):
        count = 0
        for C in subspaces(m):
            verify(C,[1]*m,16)
            verify(C,list(range(1,m+1)),32,False)
            total += cofactor_test(C,m)
            count += 1
        counts.append(count)
    print('binary codes by length', counts, flush=True)
    print('cofactor binary evaluations',total,flush=True)
    for lengths in ((1,2,4),(1,2,4,5),(1,2,4,8),(1,3,4,5),(2,2,2,2)):
        C = theta(lengths)
        wanted = verify(C,[1]*sum(lengths),32)
        print('paths', lengths, 'valuation', valuation(C), 'norm terms by degree',
              dict(sorted(Counter(s.bit_count() for s in wanted).items())),flush=True)
    assert valuation(theta((1,2,4))) == 3
    assert valuation(theta((1,2,4,8))) == 7
    assert verify(theta((1,2,4,5)),[1]*12,16) == {0:1}


def cubic_control():
    # Use connected spanning unicycles directly, without the binary code.
    E = '01 04 07 12 16 25 28 34 36 37 49 58 59 69 78'.split()
    V = set('0123456789')
    full = Counter()
    layers = Counter()
    layer_words = {}
    ids = {}
    complete = {}
    found_cycles = set()
    total = 0
    perturbed = Counter()
    for links in combinations(E,len(V)):
        neigh = {i:set() for i in V}
        for a,b in links:
            neigh[a].add(b)
            neigh[b].add(a)
        reached = {'0'}
        for _ in range(len(V)):
            reached |= set().union(*(neigh[a] for a in reached))
        if reached != V:
            continue
        while True:
            leaf = next((x for x in V if len(neigh[x]) == 1),None)
            if leaf is None:
                break
            y = neigh[leaf].pop()
            neigh[y].remove(leaf)
        remaining = [e for e in links if e[1] in neigh[e[0]]]
        assert len(remaining) >= 3
        if power(len(remaining)):
            total += 1
            C = tuple(remaining)
            found_cycles.add(C)
            complete.setdefault(C,[]).append(tuple(e for e in E if e not in links))
            for I in combinations([e for e in E if e not in links],4):
                for marker in remaining:
                    layers[I, marker] += 1
                    i = ids.setdefault(C,len(ids))
                    layer_words[I,marker] = layer_words.get((I,marker),0) ^ (1 << i)
            for e in remaining:
                full[e,len(remaining)] += 1
                if '01' in links:
                    perturbed[e,len(remaining)] += 1
    def odd(data):
        return [e for e in E if (data[e,4]+data[e,8]) % 2]
    assert len(found_cycles) == 12
    nullities = Counter()
    for C, monos in complete.items():
        outside = sorted(V - set(''.join(C)))
        rows = [sum(1 << j for j, b in enumerate(outside)
                    if a == b or a+b in E or b+a in E)
                for a in outside]
        k = len(rows)-len(independent(rows))
        translated = Counter()
        for mono in monos:
            for j in range(len(mono)+1):
                translated.update(combinations(mono,j))
        assert min(len(s) for s,value in translated.items() if value%2) == k
        nullities[k] += 1
    print('cycle exterior nullities',dict(sorted(nullities.items())))
    nmarks = sum(x % 2 for x in layers.values())
    for C in found_cycles:
        assert any(x % 2 and marker in C and set(I).isdisjoint(C)
                   for (I,marker),x in layers.items())
    assert set(1 << i for i in range(len(ids))) <= set(layer_words.values())
    print('degree four, translated weight rank',len(independent(layer_words.values())),flush=True)
    print('degree four, marked nonzero coefficients', nmarks,
          'cycles supplied with an internal mark',len(found_cycles))
    assert total == 502
    assert odd(full) == []
    assert odd(perturbed) == ['04','07','34','37']
    assert (perturbed['04',4], perturbed['04',8]) == (104,19)
    print('ten vertices, eligible unicycles',total,'odd marks',odd(full),
          'after setting t_01=0',odd(perturbed))


def local_checks(q):
    # Enumerate every multiset of nonempty supports admitting no local
    # zero sum of three or more incident choices. A candidate support
    # may not meet any sum using at least two previous indices.
    counts = Counter()
    sharp = Counter()
    supports = [set(bits(2*m)) for m in range(1 << (q-1))]

    def visit(selected, singles, higher, minimum):
        k = len(selected)
        if k >= 3:
            W = sum(map(len,selected))
            assert 2*W <= 3*q
            assert W + max(map(len,selected)) <= 2*q
            counts[k] += 1
            if 2*W == 3*q:
                assert k == 3 and selected[0] == selected[1] == selected[2]
                H = set(range(q))-selected[0]
                assert len(H)*2 == q and all(x ^ y in H for x in H for y in H)
                sharp[k] += 1
        for i in range(minimum,len(supports)):
            S = supports[i]
            if not S.isdisjoint(higher):
                continue
            new = {x ^ y for x in S for y in singles | higher}
            visit(selected+[S], singles | S, higher | new, i)

    visit([],set(),set(),1)
    print('local q',q,'by active degree',dict(sorted(counts.items())),
          'sharp',dict(sharp),flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    code_checks()
    cubic_control()
    for q in [4,8]:
        local_checks(q)
