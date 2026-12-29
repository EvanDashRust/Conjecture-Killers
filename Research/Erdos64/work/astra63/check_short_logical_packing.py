"""Finite small checks for short_logical_packing.md. Standard library only."""
from itertools import combinations, product
from fractions import Fraction
from random import Random


def has_power(lo, hi):
    return 1 << (max(2, lo)-1).bit_length() <= hi


def compatible(a, b):
    return not has_power(a[0] + b[0], a[1] + b[1])


def check_parallel():
    total = [0]*4
    witness = ((8, 12), (10, 16), (25, 46))
    assert all(has_power(*w) and 2*w[0]-w[1] == 4 for w in witness)
    assert all(compatible(x, y) for x, y in combinations(witness, 2))
    for s in range(1, 11):
        # For a fixed lower and designated power d, the shortest allowed
        # interval is worst for the test. Keeping only the first power
        # permits further shrinking and can only help avoid pair collisions.
        records = []
        for l in range(2*s, 1025):
            d = 1 << (l-1).bit_length()
            records.append((l, max(2*l-s, d)))
        total[0] += len(records)
        later = [set() for x in records]
        for i, a in enumerate(records):
            for j in range(i+1, len(records)):
                if compatible(a, records[j]):
                    later[i].add(j)
        for i, row in enumerate(later):
            total[1] += len(row)
            for j in row:
                for k in row & later[j]:
                    total[2] += 1
                    total[3] += len(row & later[j] & later[k])
    assert total[3] == 0 and total[2] > 0
    print("compatible subbanks, sizes 1-4", total)


def check_spokes():
    tested = legal = 0
    for t in (14, 24, 31, 44):
        for a in range(1, t):
            for i, j, k in combinations(range(1, t+1), 3):
                if i > a or k-j > a or j-i <= 2*a:
                    continue
                # Exact constraints on the four pair sums, with arbitrary
                # lower prices >16t. Only residues modulo 256 need testing
                # when t<=44. Cancellation determines the last residue.
                def possible(d):
                    return {(-r) % 256 for r in range(d)
                            if 2*r > d+2}
                fields = tuple(map(possible, (i, k-j, j, k-i)))
                tested += 1
                short = {(x+y) % 256 for x, y in product(*fields[:2])}
                long = {(x+y) % 256 for x, y in product(*fields[2:])}
                legal += len(short & long)
    assert tested > 0 and not legal
    print("two separated pairs on a bare path", tested, legal)

def check_walk():
    # An abstract tree with binary or unary branching on tested levels.
    # Recursion gives the EXACT maximum successful measure under uniqueness
    # at required depths and no two unary levels two apart on a path.
    from functools import lru_cache
    cases = 0
    for c in range(1, 33):
        for J in range(1, 6):
            D = 1 << (4*(c+3)-1).bit_length()
            required = {((D << i)//2)-c-u for i in range(J) for u in (0, 2)}
            assert len(required) == 2*J
            assert all(any(2*r+2*x == D << i for i in range(J)
                           for x in range(c, 2*c+2)) for r in required)
            # For any successful root-to-leaf path, every required depth
            # has just one surviving child. Contract the other levels.
            @lru_cache(None)
            def best(depths, last):
                if not depths:
                    return Fraction(1)
                r = depths[0]
                tail = depths[1:]
                ans = best(tail, last)/2
                if last-r != 2:
                    ans = max(ans, best(tail, r))
                return ans
            assert best(tuple(sorted(required, reverse=True)), max(required)+9) <= Fraction(1, 2**J)
            cases += 1
    print("access cutoffs and paired branching bounds", cases)


def check_matching():
    # Random bounded trees with auxiliary marks forced at degree two.
    # After deletion of induced matching edges, every part with no bad site
    # must pay at least three external matching incidences.
    rng = Random(6411)
    eligible = 0
    for _ in range(5000):
        # Plant realizable isolated parts among the random background.
        plant = rng.randrange(4) == 0
        branches = rng.randrange(3, 9)
        n = 1+5*branches if plant else rng.randrange(1, 100)
        adj = [set() for v in range(n)]
        designated = set()
        if plant:
            tree = []
            for i in range(1, n, 5):
                tree.extend([(0,i), (i,i+1), (i+1,i+2), (i,i+3), (i+2,i+4)])
                designated |= {(i,i+3), (i+2,i+4)}
        else:
            tree = [(i,rng.randrange(i)) for i in range(1,n)]
        for i, j in tree:
            adj[i].add(j)
            adj[j].add(i)
        avail = set(range(n))
        matching = set()
        edges = [(i, j) for i in range(n) for j in adj[i] if i < j]
        rng.shuffle(edges)
        edges.sort(key=lambda e: e not in designated)
        for i, j in edges:
            if i in avail and j in avail:
                matching.add((i, j))
                avail -= adj[i] | adj[j] | {i, j}
        marked = {i for i in range(n) if len(adj[i]) == 2}
        bad = {i for i in range(n) if len(adj[i]) < 2}
        for i in range(n):
            if len(adj[i] & marked) >= 2:
                bad.add(i)
        for u, v in matching:
            adj[u].remove(v)
            adj[v].remove(u)
        unused = set(range(n))
        while unused:
            comp = {unused.pop()}
            stack = list(comp)
            while stack:
                nxt = adj[stack.pop()] & unused
                stack.extend(nxt)
                unused -= nxt
                comp |= nxt
            if comp.isdisjoint(bad):
                assert sum((u in comp)+(v in comp) for u, v in matching) >= 3
                eligible += 1
    assert eligible
    print("tree parts missing exceptions", eligible)

def check_cost():
    count = 0
    for C in (1, 2, 31, 65536, 2**4096):
        P, a = 64*C, 64*64*C
        t = a*a
        L = 16*t
        J = (16*L*P-1).bit_length()
        T = 1 << ((4*(L+3)-1).bit_length()+J-1)
        beta = Fraction(1, 1000*P*(T+3))
        assert Fraction(L, 1 << J) <= Fraction(1, 16*P)
        assert Fraction(5*a+2+t//a, t+1) <= Fraction(7, a)
        assert 6*(Fraction(7, a)+Fraction(1, 16*P)) + 2*(3*T+1)*beta < Fraction(2, P)
        assert C*(4*beta+Fraction(1, P)) < Fraction(1, 2)
        count += 1
    print("smaller exact constant ledgers", count)


if __name__ == "__main__":
    check_parallel()
    check_spokes()
    check_walk()
    check_matching()
    check_cost()
