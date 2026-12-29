"""Controls for TwoThinPairs.md. Run Python with assertions enabled."""
from collections import defaultdict
from itertools import combinations, product
from random import Random


def test_peeling(rng):
    budgets = probes = 0
    for _ in range(1400):
        K = rng.randint(1, 5)
        d = 10*K
        live = {}
        for x in range(rng.randint(1, 2*d)):
            live[x] = {(x,j) for j in range(rng.randint(1, 2*d))}
        charged = 0
        for _ in range(30):
            if len(live) <= d:
                for x in [x for x in live if len(live[x]) <= d]:
                    charged += len(live.pop(x))
            if not live:
                break
            # The K' name of the arrival is fresh. Other previously used
            # records may have touched this J via their unused third arm.
            start = rng.choice(list(live))
            arrivals = list(live[start])
            bad_names = [x for x in live if x != start]
            bad = set(rng.sample(bad_names, min(len(bad_names), 3*K)))
            all_rows = [row for rows in live.values() for row in rows]
            used = set(rng.sample(all_rows, min(len(all_rows), 3*K-1)))
            used.add(rng.choice(arrivals))
            assert any(x not in bad and live[x]-used for x in live)
            probes += 1
            for x in list(live):
                if rng.randrange(3) == 0:
                    for row in rng.sample(sorted(live[x]), rng.randint(1, len(live[x]))):
                        live[x].remove(row)
                if not live[x]:
                    del live[x]
        assert charged <= d*d
        budgets += 1
    return budgets, probes


def test_projection(rng):
    trials = 0
    for _ in range(1200):
        n = rng.randrange(4, 20)
        B = rng.randrange(4, 100)
        h = rng.randint(1, B)
        rows = []
        degree = [0]*n
        num = defaultdict(int)
        for _ in range(n*B//3):
            a, b, c = rng.sample(range(n), 3)
            if any(degree[i] == B for i in (a,b,c)):
                continue
            key = tuple(sorted((a,b,c)))
            rows.append(key)
            for i in key:
                degree[i] += 1
            for e in combinations(key, 2):
                num[e] += 1
        rich = {e for e in num if num[e] > h}
        triples = {row for row in rows if sum(e in rich for e in combinations(row,2)) >= 2}
        deg = [sum(i in e for e in rich) for i in range(n)]
        assert max(deg) <= 2*B//h
        assert len(triples) <= sum(d*(d-1)//2 for d in deg)
        trials += 1
    return trials


if __name__ == "__main__":
    assert __debug__
    rng = Random(20000418)
    print("monotone class budgets and legal advances", test_peeling(rng))
    print("heavy-pair triple counts", test_projection(rng))
