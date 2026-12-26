"""Independent finite controls for the exterior product claim of one_high.md.
Use Python 3.10 or later with assertions enabled. No third-party libraries.
"""
from collections import Counter
from itertools import combinations, product, permutations


def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x-1


def size(x):
    return x.bit_count() + (x.bit_count() % 2)


def rename(x, perm):
    extended = 2*x + (x.bit_count() % 2)
    return sum(1 << perm[i] for i in bits(extended)) >> 1


def span(values):
    S = {0}
    for v in values:
        S |= {v ^ w for w in S}
    return S


class Table:
    def __init__(self, u):
        self.u, self.d = u, u + 3
        self.D = D = 1 << self.d
        n = D << (2*u)
        self.edges = [x for x in range(D) if size(x) == 2]
        self.pairs = list(combinations([1 << i for i in range(self.d)], 2))
        self.ones = (1 << n) - 1
        self.X = X = [0]
        # Each linear form has one bit for each assignment (p,r).
        for w in range(1, n):
            if w & (w-1):
                X.append(X[w & -w] ^ X[w & (w-1)])
            else:
                X.append(sum(1 << i for i in range(n) if i & w))

        # The map taking second differences at zero is linear over F2.
        # Tabulate its action on successive eight-bit segments of the truth table.
        self.lookup = [[self.direct(v << (8*k)) for v in range(256)]
                       for k in range(self.D // 8)]

    def coefficient(self, values):
        for i in range(2*self.u):
            values ^= values >> (self.D << i)
        result = 0
        for table in self.lookup:
            result ^= table[values & 255]
            values >>= 8
        return result

    def direct(self, values):
        def bit(i):
            return values >> i & 1
        return sum((bit(0) ^ bit(i) ^ bit(j) ^ bit(i^j)) << k
                   for k,(i,j) in enumerate(self.pairs))

    def wedge(self, x, y):
        return sum((bool(x & i)*bool(y & j) ^ bool(x & j)*bool(y & i)) << k
                   for k,(i,j) in enumerate(self.pairs))

    def evaluate(self, alpha):
        rows = [()]
        for a in alpha:
            after = set()
            for r in rows:
                v = a % self.D
                for i in bits(a // self.D):
                    v ^= r[i]
                after.update(r + (x,y) for x,y in product((0,v), repeat=2))
            rows = sorted(after)
        return rows

    def run(self, alpha, stats):
        u, D, X = self.u, self.D, self.X
        if len(span([1,2] + [x % D for x in alpha])) < 1 << (u+1):
            return
        rows = self.evaluate(alpha)
        Y = [(0,) * len(rows)]
        for m in range(1, 1 << (2*u)):
            i = (m & -m).bit_length()-1
            Y.append(tuple(x ^ y[i] for x,y in zip(Y[m & (m-1)], rows)))

        valid = {t: {t+m*D: tuple(x ^ t for x in Z)
                     for m,Z in enumerate(Y) if all(size(x ^ t) == 2 for x in Z)}
                 for t in self.edges}
        factors = []
        for j,a in enumerate(alpha):
            masks = set()
            image = tuple((a % D) ^ v for v in Y[a//D])
            x, y = X[D << (2*j)], X[D << (2*j+1)]
            for V in valid.values():
                for b, vals in V.items():
                    if all(size(r ^ s) == 2 for r,s in zip(vals,image)):
                        t = X[b] ^ x ^ y
                        v = (t, t^x, t^y, t^x^y^X[a])
                        # Truth of weights 0, 3, 4 without using polynomial (4).
                        good = self.ones ^ (v[0] | v[1] | v[2] | v[3])
                        for k,l,m in combinations(range(4),3):
                            good |= v[k] & v[l] & v[m]
                        masks.add(good)
            if not masks:
                return
            factors.append(masks)
        allowed = set()
        for f in product(*factors):
            mask = self.ones
            for v in f:
                mask &= v
            allowed.add(mask)
        stats['networks'] += 1
        for a, aa in valid[1].items():
            for c, cc in valid[2].items():
                if any(size(x ^ y) != 2 for x,y in zip(aa,cc)):
                    continue
                goal = self.ones ^ (X[a] | X[c])
                W = span(set(self.wedge(x,y) for x,y in zip(aa,cc)))
                for mask in allowed:
                    q = self.coefficient(mask & goal)
                    assert q in W, (alpha,a,c,q,sorted(W))
                stats['tests'] += len(allowed)
                if len(span([a//D,c//D])) == 4:
                    stats['independent controls'] += len(allowed)


def networks(table):
    D = table.D
    if table.u == 1:
        yield from ([x] for x in range(D) if size(x) <= 4)
    elif table.u == 2:
        perms = [(0,1,2)+p for p in permutations(range(3,6))]
        for x,y in product(range(D),repeat=2):
            if max(size(x),size(y)) > 4:
                continue
            if any((rename(x,p),rename(y,p)) < (x,y) for p in perms):
                continue
            yield [x,y]
            yield [x,y | D]  # normalize a nonzero coefficient on the first pair


def later_coefficient_control():
    # D=5 and two controls. The first high pair uses a variable of the second.
    t = Table(2)
    r11, r12, r21, r22 = 32, 64, 128, 256
    alpha = (7, 1 ^ r12)
    a, c = 1 ^ r11, 2 ^ r21
    rows = t.evaluate(alpha)

    def evaluate(x, r):
        value = x % 32
        for i in bits(x // 32):
            value ^= r[i]
        return value

    values = []
    for later in (0, r22):
        b = (2 ^ later, 3)
        forms = (a, c, a ^ c, b[0], b[1], b[0] ^ alpha[0], b[1] ^ alpha[1])
        assert all(size(evaluate(x, r)) == 2 for x in forms for r in rows)
        result = t.ones ^ (t.X[a] | t.X[c])
        for j in range(2):
            x, y = t.X[32 << (2*j)], t.X[64 << (2*j)]
            z = t.X[b[j]] ^ x ^ y
            labels = (z, z ^ x, z ^ y, z ^ x ^ y ^ t.X[alpha[j]])
            active = t.ones ^ (labels[0] | labels[1] | labels[2] | labels[3])
            for i,k,l in combinations(range(4), 3):
                active |= labels[i] & labels[k] & labels[l]
            result &= active
        values.append(t.coefficient(result))
    assert values == [1,19]
    print('later coefficient control', values)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    for u in (1,2):
        tab = Table(u)
        stats = Counter()
        for a in networks(tab):
            tab.run(a, stats)
        print('blocks', u, dict(stats), flush=True)
    later_coefficient_control()
