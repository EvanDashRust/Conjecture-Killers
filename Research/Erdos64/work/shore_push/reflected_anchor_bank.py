"""Exact small-order reflection check and a physical cycle after swapping rails."""
from itertools import combinations

ALPHA = 192


def reflect(i, digits):
    result = 0
    for j in range(digits):
        value = (i // 16**j) % 16
        result += (value ^ 3) * 16**j
    return result


def scan(digits):
    n = 16**digits
    pi = [reflect(i, digits) for i in range(n)]
    assert sorted(pi) == list(range(n))
    count = 0
    for i, j in combinations(range(n), 2):
        base = 2 + ALPHA * (j-i + abs(pi[j]-pi[i]))
        upper = base + 2*(j-i)
        assert 1 << ((base-1).bit_length()) > upper
        count += 1
    return count


def explicit_cycle():
    # Use a full one-digit realization and check a witness on its actual edges.
    # Store each actual rail vertex as (rail, integer coordinate).
    groups = 16
    edges = set()
    def join(x, y):
        edges.add(frozenset((x, y)))
    for rail, end in [('C',190*(groups-1)+19),('S',190*(groups-1)+18),
                      ('R',192*(groups-1)+6)]:
        for x in range(end):
            join((rail, x), (rail, x+1))
    for i in range(groups):
        for j in range(7):
            join(('C',190*i+3*j), ('S',190*i+3*j))
            join(('C',190*i+3*j+1), ('R',192*reflect(i,1)+j))
    # Reverse bank: two adjacent group anchors and literal rail intervals.
    # Also allow individual within-group closing columns, independent of grouping.
    for m in range(groups):
        for first, last in combinations(range(7), 2):
            lo, hi = 190*m+3*first, 190*m+3*last
            for a, b in combinations(range(first, last), 2):
                start, end = 190*m+3*a+1, 190*m+3*b+1
                ret = 192*reflect(m, 1)
                walk = ([('C',u) for u in range(lo,start+1)]
                        + [('R',ret+u) for u in range(a,b+1)]
                        + [('C',u) for u in range(end,hi+1)]
                        + [('S',u) for u in range(hi,lo-1,-1)])
                length = len(walk)
                if length >= 4 and length & (length-1) == 0:
                    assert len(set(walk)) == length
                    assert all(frozenset((v,walk[(i+1)%length])) in edges
                               for i,v in enumerate(walk))
                    return m, first, last, a, b, length
    raise AssertionError('No physical cycle found')


if __name__ == '__main__':
    print('endpoint pairs', [scan(k) for k in (1,2)])
    print('physical cycle (group, closing columns, excursion columns, length)',
          explicit_cycle())

