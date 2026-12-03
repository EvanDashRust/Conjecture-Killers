"""Test the four-port kernel of a primitive cubic cap with disjoint parent sets.

From the project root run python work/shore_push/narrow_four_ports.py.
All connected cubic-interior four-poles are generated, with no minimum port
spacing. The shared C enumerator prunes C4,C8,C16 at edge insertion.
"""
import ctypes as ct
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REVIEWER = HERE.parent / "reviewer"
sys.path.insert(0, str(REVIEWER))
from balanced40 import pack, spectrum
from spaced_three_poles import State


def feasible(short, long):
    # Normalize the two differences of shortest stem lengths. Holding the
    # other endpoint fixed bounds each difference in both directions.
    bound = max(short) + 1
    for left in range(-bound, bound + 1):
        for right in range(-bound, bound + 1):
            shift = (0, right, left, left + right)
            upper = max(length + 2 * w - 2 for length, w in zip(long, shift))
            lower = min(length + w for length, w in zip(short, shift))
            if upper <= 2 * lower:
                return [left, right]
    return None


def run(orders):
    engine = ct.CDLL(str(REVIEWER / "spaced_multi_poles.dll"))
    callback = ct.CFUNCTYPE(None, ct.c_int, ct.POINTER(ct.c_ulonglong))
    engine.set_emit.argtypes = [callback]
    engine.census.argtypes = [ct.POINTER(State)]
    for n in orders:
        counts = Counter()
        survivors = {}
        failure = []

        @callback
        def record(order, masks):
            try:
                graph = tuple(masks[:order])
                ports = [i for i, a in enumerate(graph) if a.bit_count() == 2]
                assert sorted(a.bit_count() for a in graph) == [2]*4 + [3]*(n-4)
                pairs = {frozenset((u,v)): spectrum(graph,u,v)
                         for u,v in combinations(ports,2)}
                counts["emitted"] += 1
                for partner in ports[1:]:
                    left = (ports[0], partner)
                    right = [v for v in ports if v not in left]
                    cells = [pairs[frozenset((u,v))] for u in left for v in right]
                    distances = tuple(min(menu) for menu in cells)
                    maxima = tuple(max(menu) for menu in cells)
                    match_d = (distances[0]+distances[3], distances[1]+distances[2])
                    match_b = (maxima[0]+maxima[3], maxima[1]+maxima[2])
                    if max(match_d) <= 4 and max(match_b) <= 2*min(match_d)+4:
                        counts["serial_matching_bounds"] += 1
                        surviving = ("serial",pack(graph),tuple(left))
                        survivors.setdefault(surviving, dict(serial=True,graph6=pack(graph),
                                             left=left,right=right,distances=distances,maxima=maxima))
                    if max(distances) > 5:
                        continue
                    if any(b > 2*d + 2 for b,d in zip(maxima,distances)):
                        continue
                    counts["cell_bounds"] += 1
                    weights = feasible(distances, maxima)
                    if weights is None:
                        continue
                    counts["weighted_bounds"] += 1
                    key = tuple(sorted((min(menu), max(menu)) for menu in cells))
                    survivors.setdefault(key, dict(graph6=pack(graph), left=left,
                                         right=right, distances=distances, maxima=maxima,
                                         stem_differences=weights, menus=cells))
            except Exception as exc:
                failure.append(repr(exc))

        engine.set_emit(record)
        state = State(n=n, seed=1, budget=10**10, lengths=sum(1<<x for x in (4,8,16)),
                      minDistance=0, ports=4)
        engine.census(ct.byref(state))
        assert not state.stopped and not failure, failure
        assert counts["emitted"] == state.complete
        print(json.dumps(dict(n=n, visits=state.visits, counts=dict(counts),
                              representatives=list(survivors.values()))), flush=True)


if __name__ == "__main__":
    run(map(int, sys.argv[1:]) if len(sys.argv)>1 else range(4,23,2))
