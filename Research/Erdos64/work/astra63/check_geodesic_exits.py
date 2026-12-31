"""Finite controls for Section 5. Weighted paths, no ambient graph assumptions."""
from random import Random


def weight(edge, a, b):
    return edge[tuple(sorted((a, b)))]


def price(edge, path):
    return sum(weight(edge, a, b) for a, b in zip(path, path[1:]))


def two_ends(seed):
    rng = Random(seed)
    tries = splices = overshoots = 0
    for rep in range(1200):
        n = rng.randrange(60, 148)
        # A ladder with both terminals on its left. Every simple through
        # path goes along both rails with a single rung, by the cuts of two.
        # A path to a deep exit can use every rung.
        edge = {}
        rail = [[2*i+s for i in range(n+1)] for s in range(2)]
        for row in rail:
            for a, b in zip(row, row[1:]):
                edge[a, b] = rng.randrange(1, 4)
        walk = []
        for h in range(1, n+1):
            edge[2*h, 2*h+1] = rng.randrange(n, 3*n)
        through = [None] + [rail[0][:h+1] + rail[1][h::-1] for h in range(1, n+1)]
        bill = max(price(edge, p) for p in through[1:])
        for side in range(2):
            walk = [side]
            for h in range(1, n+1):
                a, b = 2*h, 2*h+1
                walk.extend((a, b) if walk[-1] % 2 == 0 else (b, a))
            assert len(set(walk)) == len(walk)
            cost = [0]
            for a, b in zip(walk, walk[1:]):
                cost.append(cost[-1]+weight(edge, a, b))
            pos = {u: j for j, u in enumerate(walk)}
            for j in rng.sample(range(1, len(walk)), 8):
                if cost[j] <= 8*bill:
                    continue
                tries += 1
                i = next(t for t, p in enumerate(cost) if p >= cost[j]-4*bill)
                choices = [walk[i]//2, rng.randint(walk[i]//2, n), n]
                for h in choices:
                    for path in [through[h], through[h][::-1]]:
                        approach = path[:path.index(walk[i])+1]
                        contacts = [pos[v] for v in approach if v in pos]
                        assert cost[contacts[0]] <= bill
                        assert all(abs(cost[b]-cost[a]) <= 2*bill
                                   for a, b in zip(contacts, contacts[1:]))
                        end = next(v for v in approach if pos.get(v, -1) >= i)
                        u = pos[end]
                        assert i <= u < j
                        splice = approach[:approach.index(end)]+walk[u:j+1]
                        assert len(set(splice)) == len(splice)
                        assert splice[0] == path[0] and path[-1] not in splice
                        assert set(splice).intersection(walk[j:]) == {walk[j]}
                        assert price(edge, splice) <= 5*bill
                        # Both exits (distinct extra sites) are available from
                        # positions at or beyond the start of the retained tile.
                        picks = [rng.randint(j, len(walk)-1) for _ in range(2)]
                        t = picks[path[0]]
                        total = splice+walk[j+1:t+1]+[-1-path[0]]
                        assert len(set(total)) == len(total)
                        assert price(edge, total[:-1]) == price(edge, splice)+cost[t]-cost[j]
                        overshoots += u > i
                        splices += 1
    assert tries > 10000 and overshoots > 1000
    print("suffix positions", tries)
    print("weighted prefix and exit checks", splices)
    print("first eligible hit strictly beyond threshold vertex", overshoots)


if __name__ == "__main__":
    two_ends(31812)
