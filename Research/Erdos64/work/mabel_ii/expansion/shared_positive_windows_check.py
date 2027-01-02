"""Run python -B shared_positive_windows_check.py with NetworkX."""
from fractions import Fraction as Q
from itertools import pairwise
from random import Random

import networkx as nx

rng = Random(700191)


def edges(path):
    return {frozenset(x) for x in pairwise(path+path[:1])}


def transfer():
    assigned = changes = cycles = 0
    for _ in range(100):
        old = list(range(120))
        current = old[:]
        intervals = [old[i:i+4] for i in range(0, 120, 4)]
        seen, history = set(), []
        length = added = 0
        for stage in range(5):
            a, b = sorted(rng.sample(range(len(current)), 2))
            if b-a > len(current)//3 or a == b-1:
                continue
            new = current[:a] + [200+stage] + current[b:]
            if b+6 < len(current) and rng.random() < .7:
                new = new[:-4]+[400+stage]+new[-1:]
            change = edges(current) ^ edges(new)
            insert = edges(new) - edges(current)
            for e in insert:
                seen.update(e)
            added += len(insert)
            length += len(change)
            h = nx.Graph()
            h.add_edges_from(tuple(e) for e in change)
            parts = []
            while h.number_of_edges():
                cycle = nx.find_cycle(h)
                piece = {frozenset(e) for e in cycle}
                parts.append(piece)
                h.remove_edges_from(cycle)
            assert len(parts) <= 2*len(insert)
            history.append((edges(current)-edges(new), parts))
            cycles += len(parts)
            changes += 1
            current = new
        assert length == len(old)-len(current)+2*added
        for marked in intervals:
            if seen & set(marked):
                continue
            part = {frozenset(p) for p in pairwise(marked)}
            for dropped, pieces in history:
                if not dropped & part:
                    continue
                assert part <= dropped and any(part <= h for h in pieces)
                assigned += 1
                break
            else:
                assert part <= edges(current)
    return changes, cycles, assigned


def rates():
    for j in range(1, 100):
        chi = Q(1, 300*(j+1))
        assert (1-9*chi)**j > Q(1, 2)
        length = chi/10
        assert 7*chi+length < 1
        assert 1-chi/2-length > 1-2*chi
        assert 2*length + chi/2 < 1-2*chi
        assert 7*chi + 1-9*chi < 1
    return j


if __name__ == "__main__":
    print("Changes, constituent cycles, assigned whole intervals", transfer())
    print("Finite density iteration depths", rates())
