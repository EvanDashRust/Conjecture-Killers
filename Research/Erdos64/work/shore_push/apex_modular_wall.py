"""Search periodic arm lengths in a uniformly subdivided wall with one common apex.

The maximal-clique search is exact for the single sumset criterion at each modulus.
Stop after the first witness or after exhausting all maximal cliques.
"""

import json
import sys
from itertools import combinations


def maximal_cliques(neighbors, chosen, possible, excluded):
    if not possible and not excluded:
        yield chosen
        return
    pivot = max(possible | excluded, key=lambda v: len(possible & neighbors[v]))
    for vertex in sorted(possible - neighbors[pivot]):
        yield from maximal_cliques(neighbors, chosen + [vertex],
                                   possible & neighbors[vertex], excluded & neighbors[vertex])
        possible.remove(vertex)
        excluded.add(vertex)


def solve(q):
    if q < 3 or q % 2 == 0:
        raise ValueError('modulus must be odd and at least three')
    powers = {pow(2, k, q) for k in range(q)}
    allowed = {v for v in range(q) if 2*v % q not in powers}
    neighbors = {v: set() for v in allowed}
    for a, b in combinations(allowed, 2):
        if (a+b) % q not in powers:
            neighbors[a].add(b)
            neighbors[b].add(a)
    tested = 0
    best = 0
    for clique in maximal_cliques(neighbors, [], set(allowed), set()):
        tested += 1
        differences = {(a-b) % q for a in clique for b in clique}
        best = max(best, len(differences))
        if len(differences) != q:
            continue
        residues = set(clique)
        arms = [next(l for l in range(1, q+1) if {(l+i) % q, (l-i) % q} <= residues)
                for i in range(1, q)]
        for i, l in enumerate(arms, 1):
            for j, m in enumerate(arms, 1):
                for a in (i, -i):
                    for b in (j, -j):
                        assert (l+m+a+b) % q not in powers
        return dict(q=q, powers=sorted(powers), tested=tested, residues=sorted(residues), arms=arms)
    return dict(q=q, powers=sorted(powers), tested=tested, largest_difference_cover=best)


if __name__ == '__main__':
    for modulus in map(int, sys.argv[1:]):
        print(json.dumps(solve(modulus)), flush=True)
