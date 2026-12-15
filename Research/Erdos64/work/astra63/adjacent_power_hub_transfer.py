"""Adjacent-power hub transfer and a physical two-leaf negative control.

The proof in adjacent_power_hub_transfer.md explains the columns, interval
tests and layer rotation. Requires only Python's standard library.
"""

from collections import Counter
from itertools import combinations, product
from math import gcd


def columns():
    result = []
    classes = list(combinations(range(4), 2))
    for even, odd in product(classes, repeat=2):
        plus = frozenset([2 * k for k in even] + [2 * k + 1 for k in odd])
        served = {}
        for left in sorted(set(range(8)) - plus):
            price = 1 if (left + 2) % 8 in plus and (left + 4) % 8 not in plus else 2
            tip = (left + price) % 8
            assert (left + 2 * price) % 8 in plus
            if tip in served:
                break
            served[tip] = price
        else:
            result.append((plus, served))
    return result


def layer_ok(layer, sign, left, right):
    plus, minus = (right, left) if sign > 0 else (left, right)
    for power in (1, 2, 4, 8):
        # A nonbaseline price below p was already excluded in the proof.
        if power == 1 and sign < 0:
            continue
        if (layer + power) % 8 not in plus[0] or (layer - power) % 8 in minus[0]:
            continue
        bad = False
        for target, base in product((2, 4), (1, 2)):
            gap = target - power - base
            # The physical gap equals gap*p-shift with shift of the stated sign.
            if gap < 0 or (gap == 0 and sign > 0):
                continue
            if (minus[1].get((layer + gap) % 8) == base
                    or plus[1].get((layer - gap) % 8) == base):
                bad = True
        if not bad:
            return True
    return False


def transfer(cols):
    size = len(cols)
    layers = [sum(1 << k for k in sites) for _, sites in cols]
    allow = {
        (i, j, s): sum(1 << k for k in range(8) if layer_ok(k, s, left, right))
        for i, left in enumerate(cols) for j, right in enumerate(cols) for s in (-1, 1)
    }
    # Store only vertices incident to edges. Encoding abcd as a base-size integer
    # is independent of the mathematical orientation of the underlying layers.
    forward, backward = {}, {}
    for a, b, c, d in product(range(size), repeat=4):
        m1, p1 = allow[b, d, -1], allow[b, d, 1]
        candidates = [
            e for e in range(size)
            if ((m1 & allow[a, e, -1]) | (m1 & p1)) & layers[c] == layers[c]
        ]
        if not candidates:
            continue
        source = ((a * size + b) * size + c) * size + d
        for e in candidates:
            target = (source % size**3) * size + e
            forward.setdefault(source, []).append(target)
            backward.setdefault(target, []).append(source)

    # Kosaraju's algorithm, with explicit finish events in the first DFS.
    vertices = set(forward) | set(backward)
    seen, order = set(), []
    for start in vertices:
        if start in seen:
            continue
        stack = [(start, False)]
        while stack:
            v, done = stack.pop()
            if done:
                order.append(v)
            elif v not in seen:
                seen.add(v)
                stack.append((v, True))
                stack.extend((w, False) for w in forward.get(v, ()) if w not in seen)
    component = {}
    for start in reversed(order):
        if start in component:
            continue
        stack = [start]
        while stack:
            v = stack.pop()
            if v not in component:
                component[v] = start
                stack.extend(w for w in backward.get(v, ()) if w not in component)

    lookup = {plus: i for i, (plus, _) in enumerate(cols)}
    rotate = [lookup[frozenset((k-1) % 8 for k in plus)] for plus, _ in cols]

    def rotated(v):
        return sum(rotate[(v // size**j) % size] * size**j for j in range(4))

    invariant = Counter(component[v] for v in vertices if component[v] == component[rotated(v)])
    signatures = []
    for label, count in invariant.items():
        inside = {v for v in vertices if component[v] == label}
        assert len(inside) == count
        root = min(inside)
        stack, depth = [root], {root: 0}
        while stack:
            v = stack.pop()
            for w in forward.get(v, ()):
                if w in inside and w not in depth:
                    depth[w] = depth[v] + 1
                    stack.append(w)
        period = 0
        for v in inside:
            for w in forward.get(v, ()):
                if w in inside:
                    period = gcd(period, depth[v] + 1 - depth[w])
        assert period > 0
        offsets = {(depth[rotated(v)] - depth[v]) % period for v in inside}
        assert len(offsets) == 1
        signatures.append((count, period, offsets.pop()))
    edges = sum(map(len, forward.values()))
    print("columns, formal states, allowed edges:", size, size**4, edges)
    print("rotation-invariant components (size, period, twist):", sorted(signatures))
    assert edges == 249600 and sorted(signatures) == [(4, 4, 1), (4, 4, 3)]


def is_dyadic(value):
    return value >= 4 and (value & (value - 1)) == 0


def negative_control(p, cols):
    period = 8 * p
    seq = [16, 15, 14] + [2] * (p - 3)
    right = {x + k*p for x, c in enumerate(seq) for k in cols[c][0]}
    served = {x + k*p: b*p for x, c in enumerate(seq) for k, b in cols[c][1].items()}

    def orient(i, a):
        return (i + a) % period in right and (i - a) % period not in right

    def hit_baseline(i, a):
        for d, b in product((2*p, 4*p), (p, 2*p)):
            gap = d - a - b
            if gap > 0 and any(served.get((i + sign*gap) % period) == b for sign in (-1, 1)):
                return True
        return False

    menus = {}
    for i, base in sorted(served.items()):
        menu = [base]
        for s in (1, 2):
            menu.append(next(q*p+s for q in (16, 4, 2)
                             if orient(i, q*p+s) and not hit_baseline(i, q*p+s)))
        # Small residual shifts give a radius-two check for pumping the columns.
        c = next(192*p + (j*p + v) % period for j in range(8) for v in (-1, 0, 1)
                 if orient(i, j*p+v) and orient(i, j*p+v+1))
        menu.extend((c, c+1))
        assert len(set(menu)) == len(menu) and all(orient(i, a) for a in menu)
        assert all(not is_dyadic(a+b-4) for a, b in combinations(menu, 2))
        for j, k in combinations(range(len(menu)), 2):
            depth = min(j, 3)
            assert not is_dyadic(menu[j]+menu[k]-4-4*depth)
        menus[i] = menu

    # Every smaller crossing dyadic would be realized in one of these two
    # neighboring periods. This check does not use the transfer algorithm.
    for i, first in menus.items():
        for j, second in menus.items():
            gap = (j-i) % period or period
            assert not any(is_dyadic(gap+a+b) for a, b in product(first, second))
    assert len(menus) == 4*p and set(served.values()) == {p, 2*p}
    print("two-leaf control: base", p, "period", period, "served", len(menus),
          "max physical price", max(max(v) for v in menus.values()))


if __name__ == "__main__":
    alphabet = columns()
    transfer(alphabet)
    for p in (8, 16, 32):
        negative_control(p, alphabet)

