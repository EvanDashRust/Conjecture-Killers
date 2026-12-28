"""Finite controls for the ear count, not a simulation of the limiting law."""
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import combinations, product, permutations
from random import Random

rng = Random(164925)


def corridor(active, cost):
    # Bins are separate lines with all contacts in a private total order.
    adj = [defaultdict(list) for _ in range(2*active)]
    size = {}
    for i in range(active):
        for j in range(active, 2*active):
            size[i, j] = size[j, i] = rng.randrange(cost, 2*cost)
    for i in range(2*active):
        data = [j for j in range(2*active) for _ in range(size.get((i, j), 0))]
        rng.shuffle(data)
        for k, j in enumerate(data):
            adj[i][j].append(k)
    mate = {}
    for (i, j) in size:
        for a, b in zip(adj[i][j], reversed(adj[j][i])):
            mate[i, a] = (j, b)
    used = set()
    wave = set()
    current = (0, -1)
    hops = 0

    def cross(tip):
        nonlocal hops, current
        i, a = current
        if a == -1:
            wave.add((i, tip))
        else:
            sign = 1 if tip > a else -1
            assert a != tip
            for j in range(a+sign, tip+sign, sign):
                assert (i, j) not in wave
                wave.add((i, j))
        current = mate[i, tip]
        assert current not in wave
        wave.add(current)
        assert mate[current] == (i, tip)
        hops += 1

    for _ in range(active//4):
        i, a = current
        assert i not in used
        used.add(i)
        fresh = [j for j in adj[i] if j not in used]
        assert len(fresh) >= 4
        rng.shuffle(fresh)
        if cost < 8:
            cross(adj[i][fresh[0]][0])
            continue
        choice = defaultdict(list)
        for j in fresh[:4]:
            slots = sorted(rng.sample(adj[i][j], cost))
            cut = bisect_right(slots, a)
            if 2*cut >= cost:
                choice[-1].append((j, slots[:cut][::-1][:(cost+1)//2]))
            else:
                choice[1].append((j, slots[cut:][:(cost+1)//2]))
        sign = max(choice, key=lambda s: len(choice[s]))
        mid = ((cost+1)//2 - 1)//2
        (left, first), (right, second) = sorted(
            choice[sign][:2], key=lambda q: sign*q[1][mid])
        used.add(left)
        count = (mid+1)//2*2
        assert count*8 >= cost and count % 2 == 0
        for z, x in enumerate(first[:count]):
            cross(x if z % 2 == 0 else mate[i, x][1])
        assert current[0] == i and sign*(second[mid]-current[1]) > 0
        cross(second[mid])
        assert current[0] == right
    assert 8*hops >= (active//4)*cost
    return hops


def reverse_order():
    # Every head-on pair of contacts would save the middle segment.
    for permutation in permutations(range(7)):
        if all(permutation[x] > permutation[y] for x, y in combinations(range(7), 2)):
            assert permutation == tuple(range(6, -1, -1))
            continue
        x, y = next((i, j) for i, j in combinations(range(7), 2)
                    if permutation[i] < permutation[j])
        a, b, c, d = x, y, 9+permutation[x], 9+permutation[y]
        route = list(range(a+1)) + list(range(c, b-1, -1)) + list(range(d, 16))
        assert len(set(route)) == len(route)
        assert sorted(v for v in route if b <= v <= c) == list(range(b, c+1))


def prices(D, L, h, fee):
    # Each complete crossing offers floor(L/(5h)) increments of h.
    # All connectors are multiples of h and all crossing offsets are fixed
    # modulo h. Endpoint fees vary by powers preserving their h-residue.
    residue = rng.randrange(h)
    loc = rng.randrange(h)
    x = 0
    first = None
    w = L//(5*h)
    assert w >= 1
    choices = [2**k for k in range(24)
               if 2**k <= 4*D*L and (2**k-fee) % h == 0]
    assert choices
    # Repeat 16h varied crossings, changing the cost at the second
    # endpoint as the anchor advances. Work with the actual progression
    # rather than a fixed cap on the number of occurrences.
    block = []
    for _ in range(8):
        for i in range(2*h):
            n = rng.randrange(D*L, 2*D*L-h)
            n += (residue-n) % h
            if i == 0:
                u = rng.randrange(n-h)
                u += (loc-u) % h
                assert 0 <= u <= n
                block.append((x+u, rng.choice(choices)))
            x += n + h*rng.randrange(1, D*L//h+1)
    assert x % h == 0
    first = block[0][0]
    for j in range(2, 80):
        target = 2**j
        if (target-2*fee) % h:
            continue
        for b, (y, f) in enumerate(block):
            base = y - first + fee + f
            repeat = (target-base)//x
            if repeat < 0:
                continue
            i = 1 + (8*repeat+b)*2*h
            if i <= 2:
                continue
            cost = base + x*repeat
            assert cost >= (i-2)*D*L and (target-cost) % h == 0
            bill = (target-cost)//h
            if not (0 <= bill <= (i-2)*w):
                continue
            full, rest = divmod(bill, w)
            assert full + int(rest > 0) <= i-2
            assert cost + h*(w*full+rest) == target
            return i, j
    raise AssertionError((D,L,h,fee))


if __name__ == '__main__':
    assert __debug__
    reverse_order()
    print("Seven-ear order tests", 5040)
    runs = [corridor(n, b) for n,b in product((12,17,25,32), (1,2,4,8,16,32,64))
            for _ in range(9)]
    print("Corridors",len(runs),"simple crossings",sum(runs))
    trial = [prices(D, 420, h, fee)
             for D,h,fee in product((1,2,4,8), range(1,14), (1,2,4,16,128))
             if (2*fee) % (h & -h) == 0]
    print("Price tests",len(trial),"largest witness index",max(i for i,j in trial))
    print("Realized powers by exponent",sorted(Counter(j for i,j in trial).items()))
