"""Run python -B shared_clock_service_check.py. Uses only the standard library."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from random import Random

rng = Random(7355403)


def margins():
    # Powers in L after division by the original linkage order M.
    p = Q(1, 400)
    labels = Q(-1, 10)
    pieces = Q(-1, 4)
    union = Q(1, 10)
    margins = {
        "giant one-rail components": union - 1,
        "cross-owner order trim": union - Q(1, 5),
        "ordinary endpoint neighborhoods": pieces + p,
        "individual failure multiplicity": labels + 10 * p,
        "pooled small displacements": -9 * p,
        "removed high owners": -p,
        "common offset cost": pieces + 5 * p,
        "combined opening projection": labels + 5 * p,
        "bare prefix over cutoff": 2 * p - 3 * p,
    }
    assert max(margins.values()) < 0
    assert 26 * Q(1, 1000) < Q(98, 100) * Q(1, 20)
    assert Q(1, 400000) == Q(1, 1000) * p
    for name, value in margins.items():
        print(name, value)


def balances():
    # Normalized exact margins in the two placements.
    assert Q("0.02") * 2 < Q("0.06")
    assert Q("1") - Q("0.06") > Q("0.7")
    assert Q("1e-9") / Q("1e-4") < Q("1e-3")
    assert Q("1.0004") - 2 * Q("1e-5") > Q("1.0002")
    g = 10**20
    new_length = g * Q("1e-11") / 50
    assert Q(".98") * new_length > Q(".95") * (new_length + 1)
    assert Q("1.25") > Q("1.001")
    print("Interior insertion length factor at g=10^20", new_length)


def spatial():
    # Openings are represented by rail intervals, plus two off-rail
    # gate sites that can lie anywhere on a different rail.
    tries = edges = 0
    for _ in range(25):
        rails = 8
        order = 60
        U = 16
        origins = []
        gates = []
        used = Counter()
        for j in range(rails):
            for i in range(order - U):
                origins.append((j, i, i + rng.randrange(1, U + 1)))
                sites = []
                for _ in range(2):
                    k = (j + rng.randrange(1, rails)) % rails
                    s = (k, rng.randrange(order))
                    used[s] += 1
                    sites.append(s)
                gates.append(sites)
        opening = []
        at_site = defaultdict(set)
        starts = Counter()
        for w, (j, i, k) in enumerate(origins):
            starts[j, i] += 1
            starts[j, k] += 1
            support = {(j, a) for a in range(i, k + 1)} | set(gates[w])
            opening.append(support)
            for s in support:
                at_site[s].add(w)
        reps = max(starts.values())
        received = max(used.values())
        for support in opening:
            conflicts = set().union(*(at_site[s] for s in support))
            # At most 3U+1 possible endpoints near its rail interval,
            # plus U+1 possible off-path landings there. Each other gate
            # hits a bounded number of interval endpoints and landings.
            bound = (3 * U + 1) * reps + (U+1) * received
            bound += 2 * ((2 * U + 1) * reps + received)
            assert len(conflicts) <= bound
            tries += 1
            edges += len(conflicts) - 1
    print("Interval-and-gate supports and ordered conflicts", tries, edges)


if __name__ == "__main__":
    margins()
    balances()
    spatial()
