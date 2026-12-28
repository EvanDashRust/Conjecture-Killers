"""Finite algebra checks for central_exit_gap.md. Standard library only."""
from collections import Counter
from itertools import combinations
from math import gcd


def trees(stop):
    def key(adj):
        def enc(i, p):
            return '('+''.join(sorted(enc(j,i) for j in adj[i] if j != p))+')'
        return min(enc(r,-1) for r in range(len(adj)))
    trees_now = [[[1], [0]]]
    for n in range(2,stop+1):
        yield from trees_now
        fresh = {}
        for adj in trees_now:
            for i in range(n):
                a = [v[:] for v in adj] + [[i]]
                a[i].append(n)
                fresh[key(a)] = a
        trees_now = list(fresh.values())


def paths(adj):
    # Distinct edge indexed by its child in a rooted tree.
    bits = [0]*len(adj)
    def dfs(i,p):
        for j in adj[i]:
            if p != j:
                bits[j] = bits[i] ^ (1 << (j-1))
                dfs(j,i)
    dfs(0,-1)
    return [[b ^ c for c in bits] for b in bits]


def rank(mat):
    piv = {}
    for row in mat:
        r = list(row)
        while True:
            i = next((j for j,x in enumerate(r) if x), None)
            if i is None:
                break
            v = piv.get(i)
            if v is None:
                piv[i] = r
                break
            g = gcd(r[i],v[i])
            a,b = v[i]//g, r[i]//g
            r = [a*x - b*y for x,y in zip(r,v)]
    return len(piv)


def signs(mask, n):
    return [(mask >> i)&1 for i in range(n)]


def check(stop=8):
    counts = Counter()
    for adj in trees(stop):
        n = len(adj)
        counts['tree shapes'] += 1
        path = paths(adj)
        leaf = {i for i in range(n) if len(adj[i]) == 1}
        internal = sorted(set(range(n)) - leaf)
        for extra in range(1 << len(internal)):
            contacts = sorted(leaf | {j for i,j in enumerate(internal) if extra >> i & 1})
            terminal_pairs = list(combinations(contacts,2))
            # A pair is proper in the temporary tree iff there is no internal
            # marked vertex. Compatible means the two pairs share an edge or
            # meet at an unmarked vertex, i.e. belong to one split part.
            valid = [(i,j) for i,j in terminal_pairs if all(
                path[i][k] & path[j][k] for k in contacts if k not in (i,j))]
            groups = {}
            for i,j in valid:
                # All terminals whose paths can lie in the same part.
                part = tuple(k for k in contacts
                             if k in (i,j) or (tuple(sorted((i,k))) in valid
                                           and tuple(sorted((j,k))) in valid))
                groups.setdefault(part, []).append((i,j))
            for mask in range(1, 1 << (n-1)):
                if not all(path[i][j] & mask for i,j in terminal_pairs):
                    continue
                counts['separated masks'] += 1
                counts['with interior contacts'] += bool(extra)
                rows = [signs(path[i][j] & mask,n-1) for i,j in valid]
                constraints = []
                # The contact-to-contact rows with no intermediate contact
                # component are precisely the simple quotient circuits.
                simple = []
                for pair, row in zip(valid,rows):
                    i,j = pair
                    if all(path[i][k] & path[j][k] & mask for k in contacts
                           if k not in (i,j)):
                        simple.append(row)
                for part, pairs in groups.items():
                    ids = [valid.index(pair) for pair in pairs]
                    # Equal sums of path rows (one or two terms on each side)
                    # include every required 3- and 4-point constraint.
                    eqs = {}
                    by_id = [(a,) for a in ids] + list(combinations(ids, 2))
                    for ix in by_id:
                        key = tuple(sum(rows[a][j] for a in ix) for j in range(n-1))
                        prev = eqs.get(key)
                        if prev is None:
                            eqs[key] = ix
                            continue
                        eq = [0]*len(rows)
                        for j in ix:
                            eq[j] += 1
                        for j in prev:
                            eq[j] -= 1
                        constraints.append(eq)
                        counts['3 point'] += (len(prev)+len(ix) == 3)
                        counts['4 point'] += (len(prev)+len(ix) == 4)
                r = rank(rows)
                assert r+rank(constraints) == len(rows)
                assert r == rank(simple)
                counts['row tests'] += len(rows)
                counts['repeated projection'] += (len(rows)-len(simple))
    print(dict(counts))


def threshold_control():
    # Logical tree with four terminal arms, each containing one weak edge,
    # six unit edges and no branching. The only cycles use one pair and S.
    for j in range(5, 23):
        L = 1 << j
        G = 2*L
        S = [0,1,L-1,L]
        lengths = [L-4, L-4, 2*L-4, 2*L-4]
        powers = {}
        for i,k in combinations(range(4),2):
            d = S[k]-S[i]
            a = lengths[i] + lengths[k]
            low,high = a+12,2*a+2+12
            D = 1 << ((low+d).bit_length()-1)
            assert D < low+d <= high+d < 2*D
            assert low >= G
            assert L-d+low >= L+G
            powers[i,k] = D
        assert powers[0,1]+powers[2,3] == 6*L
        assert powers[0,2]+powers[1,3] == 8*L
    print('boundary stars passing every interval cycle, failing additivity:', 18)


if __name__ == '__main__':
    assert __debug__
    check()
    threshold_control()
