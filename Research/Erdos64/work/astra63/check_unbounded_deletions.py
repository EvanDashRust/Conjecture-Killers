from itertools import combinations

def base(r):
    assert r >= 4 and r % 4 == 0
    q = [1, 2, 3, 0]
    for n in range(4, r, 4):
        q = q[:-1]+[n+1, q[-1], n+2, n+3, n]
    return q


def systems(q):
    p = sorted(q)
    assert len(p) == len(set(q)) and len(q) % 2 == 0
    group = {x: x for x in q}
    def root(x):
        while group[x] != x:
            group[x] = group[group[x]]
            x = group[x]
        return x
    for a, b in list(zip(q[::2], q[1::2]))+list(zip(p[1::2], p[2::2]+[p[0]])):
        group[root(a)] = root(b)
    return len({root(x) for x in q})


def grow(q, lengths):
    r = len(q)
    return [(x, d) for j, x in enumerate(q)
            for d in (range(lengths[x]) if j%2 == x%2
                      else reversed(range(lengths[x])))]


def main():
    for r in range(4, 101, 4):
        q = base(r)
        edges = [(x, y) for i, x in enumerate(q) for y in q[:i] if x < y]
        assert len(edges) == r-1
        s = {0}
        for _ in range(r):
            for x, y in edges:
                if x in s or y in s:
                    s.update([x, y])
        assert len(s) == r
        assert systems(q) == 2
        assert systems(grow(q, [r+1]*r)) == 2
        assert systems(grow(q, [r]*r)) == 1
    print("base, full and shortened checks", 25, "orders through 10100")
    for r in range(4, 17, 4):
        q = base(r)
        count = 0
        for mask in range(1, (1 << r)-1):
            if mask.bit_count() % 2:
                continue
            lengths = [r+1-((mask >> i)&1) for i in range(r)]
            assert systems(grow(q, lengths)) >= 2
            count += 1
        print("r", r, "nonconstant even parity patterns", count)
    for r in (4, 8):
        q = base(r)
        for k in range(0, 5, 2):
            if k >= r:
                continue
            row = grow(q, [r+1]*r)
            # Enumerate the counts deleted in each block, with multiplicities.
            from math import comb
            def rec(prefix, rest, weight):
                if len(prefix) == r:
                    if rest:
                        return 0
                    assert systems(grow(q, prefix)) >= 2
                    return weight
                return sum(rec(prefix+[r+1-d], rest-d, weight*comb(r+1, d))
                           for d in range(rest+1))
            num = rec([], k, 1)
            assert num == comb(len(row), k)
            print("names", len(row), "omissions", k, "tested", num)


if __name__ == "__main__":
    main()
