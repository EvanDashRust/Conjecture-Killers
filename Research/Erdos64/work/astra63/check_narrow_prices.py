"""Local and net charges in narrow_prices.md. These are arithmetic controls."""
from itertools import product, combinations
from random import Random


def pairs():
    # Keep both orders of the tracks, and include shared-anchor openings.
    rows = 0
    for n in (3, 4, 5):
        for e, g in combinations(combinations(range(n), 2), 2):
            for edges in product((0, 1), repeat=n):
                routes = []

                def walk(path, seen):
                    if path[-1] == e[1]:
                        seq = {tuple(sorted((i, j))) for i, j in zip(path, path[1:])}
                        if g not in seq:
                            return
                        cells = seq - {g}
                        # Small menu per nonbare slot with one-unit and
                        # three-unit possibilities. The price is independent.
                        p = sum(3 if edges[i] else 1 for i, j in cells)
                        routes.append((cells, len(cells), p))
                        return
                    for y in range(n):
                        if y not in seen and tuple(sorted((path[-1], y))) != e:
                            walk(path + [y], seen | {y})
                walk([e[0]], {e[0]})
                t = max(p for _, _, p in routes)
                w = t-min(d for _, d, _ in routes)
                assert t <= n+4*w
                for cells, _, _ in routes:
                    for i, j in cells:
                        assert (3 if edges[i] else 1) <= 1+4*w
                for k in range(8):
                    for u in range(k+3):
                        # k additional bodies on the continuing flanks.
                        delta, width = t+3*k+u, w+2*k
                        if not width:
                            continue
                        assert delta*(1+w) <= 6*max(t, 2*(1+w))*width
                        rows += 1
    return rows


def frontiers():
    rng = Random(57813)
    count = 0
    for _ in range(30000):
        B = rng.randint(3, 1000)
        R = U = f = A = net = 0
        for _ in range(rng.randint(1, 25)):
            k = rng.randint(0, 20)
            a = k*rng.randint(1, 70)
            h = rng.randrange(5)
            units = rng.randint(0, B+k+h)
            assert units-k <= B+h
            if h == 1 and units+a > 8*B:
                assert 4*a >= units+a
            f += k
            U += units
            A += a
            R += units+a
            net += units-k
            count += 1
        assert U-f == net and R <= net+2*A
        # A lower bound net >= gamma*A - err implies the following.
        err = R//100
        for invgamma in (1, 4, 12):
            if invgamma*(net+err) >= A:
                assert (1+2*invgamma)*net >= R-2*invgamma*err
    return count


if __name__ == "__main__":
    print("track, slot, and flank charges", pairs())
    print("node accounting checks", frontiers())
