"""Local checks for terminal strips; not proof of any asymptotic statement."""

from random import Random
from bisect import bisect_right

rng = Random(639434)


def rank_test():
    # Unit-spaced rails. Each matching step differs in location by no
    # more than q; the retained extra rungs have all inversion inequalities.
    n = rng.randint(5, 50)
    m = n * 2
    x = sorted(rng.sample(range(m), n))
    y = rng.sample(range(m), n)
    q = max(1, max(abs(a-b) for a, b in zip(x, y)))
    yy = sorted(y)
    tests = 0
    for _ in range(30):
        a = rng.randrange(m)
        b = rng.randrange(m)
        r = max([1] + [abs(c-a)+abs(d-b)-q for c, d in zip(x, y)
                       if (a-c)*(b-d) < 0])
        assert abs(bisect_right(x,a) - bisect_right(yy,b)) <= r+q+2
        tests += 1
    return tests


def greedy_table():
    # Each triple gives a list of three aggregate changes, one of
    # which is used in each alternative. Test the 2p switch exactly.
    p = rng.randint(1, 9)
    gains = []
    for _ in range(rng.randint(70, 250)):
        a, b, c, d = (rng.randint(1, 7) for _ in range(4))
        row = (2*p+a-b, 2*p+c-d, 2*p+a+c-b-d)
        gains.append(row)
    total = len(gains)
    used = 0
    while gains:
        one, two = {}, {}
        for i, (a,b,c) in enumerate(gains):
            one.setdefault(a, []).append(i)
            two.setdefault(b, []).append(i)
        pivot = next((i for i, (a,b,c) in enumerate(gains)
                      if len(one[a]) >= 3 and len(two[b]) >= 3), None)
        if pivot is None:
            break
        a, b, c = gains[pivot]
        j = next(j for j in one[a] if j != pivot)
        k = next(k for k in two[b] if k != pivot and k != j)
        assert gains[j][0] + gains[k][1] - gains[pivot][2] == 2*p
        for j in sorted((pivot,j,k), reverse=True):
            del gains[j]
        used += 1
    assert total - 3*used <= 4*13
    return used


def connectors():
    # Fresh intervals in longitudinal order. A reserve may be a
    # crossing through either orientation or may stay on either axis.
    n = 20
    count = 0
    for start in range(2):
        for finish in range(2):
            for left in (1,2,3):
                for right in (16,17,18):
                    walk = [(0, i) for i in range(left+1)]
                    if start:
                        walk.append((1,left))
                    walk += [(start,j) for j in range(left+1,8)]
                    walk.append(("reserved", 0))
                    walk += [(finish,j) for j in range(12,right+1)]
                    if finish:
                        walk.append((0,right))
                    walk += [(0,j) for j in range(right+1,n)]
                    assert len(walk) == len(set(walk))
                    assert walk[0] == (0,0) and walk[-1] == (0,n-1)
                    count += 1
    return count


if __name__ == "__main__":
    print("Inverted-rank estimates", sum(rank_test() for _ in range(2000)))
    print("Independent 2p packets", sum(greedy_table() for _ in range(300)))
    print("Free-rail reserve layouts", connectors())
