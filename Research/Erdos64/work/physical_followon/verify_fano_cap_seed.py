"""All bipartite 1/2/3-weightings of the six simple single-patch closures.

Use binary cycle space for the physical cycles and bit-parallel truth tables
for all choices of which odd links are heavy. No heavy path is prohibited.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json

from verify_heawood_weights import graph_data, cycle_space


@lru_cache(maxsize=None)
def truth_tables(t):
    size = 1 << t
    all_choices = (1 << size) - 1
    high = []
    for j in range(t):
        half = 1 << j
        # The column repeats zero for half rows, then one for half rows.
        stripe = ((1 << half) - 1) << half
        high.append(stripe * (all_choices // ((1 << (2*half)) - 1)))
    return all_choices, high


def solve(edges):
    stars = [sum(1 << j for j, e in enumerate(edges) if v in e) for v in range(12)]
    circuits = cycle_space(12, edges)
    r = Counter()
    for col in range(0, 1 << 12, 2):
        oddbits = [1 << j for j,(v,w) in enumerate(edges) if ((col >> v) ^ (col >> w)) & 1]
        odd = sum(oddbits)
        t = len(oddbits)
        all_choices, high = truth_tables(t)
        columns = dict(zip(oddbits, high))
        dist = {0: (all_choices,)}

        def by_count(mask):
            if mask not in dist:
                first = mask & -mask
                lower = by_count(mask ^ first)
                column = columns[first]
                dist[mask] = tuple((a & ~column) | (b & column)
                                   for a,b in zip((*lower,0),(0,*lower)))
            return dist[mask]

        no322 = no333 = all_choices
        for star in stars:
            odd_star = star & odd
            if odd_star.bit_count() == 1:
                no322 &= ~columns[odd_star]
            if odd_star.bit_count() == 3:
                no333 &= ~by_count(odd_star)[3]
        strict = sum(by_count(odd)[:(t+1)//2])
        r['tested'] += all_choices.bit_count()
        r['after_322'] += no322.bit_count()
        r['after_322_333_strict'] += (no322 & no333 & strict).bit_count()
        live = all_choices
        for power in (4,8,16,32):
            for c in circuits:
                m = c & odd
                base = 2*c.bit_count() - m.bit_count()
                assert base % 2 == 0
                k = (power - base) // 2
                if 0 <= k <= m.bit_count():
                    live &= ~by_count(m)[k]
                    if not live:
                        break
            r[f'free_through_{power}'] += live.bit_count()
            if power == 16:
                r['free_through_16_no333'] += (live & no333).bit_count()
                r['free_through_16_strict'] += (live & strict).bit_count()
                r['free_through_16_no333_strict'] += (live & no333 & strict).bit_count()
        if live:
            for j, weight_class in enumerate(by_count(odd)):
                count = (live & weight_class).bit_count()
                if count:
                    r[f'free_heavy_minus_unit_{2*j-t}'] += count
        r['free_322'] += (live & no322).bit_count()
        r['free_333'] += (live & no333).bit_count()
        r['free_strict'] += (live & strict).bit_count()
        r['free_322_333'] += (live & no322 & no333).bit_count()
        r['free_322_strict'] += (live & no322 & strict).bit_count()
        r['free_333_strict'] += (live & no333 & strict).bit_count()
        r['free_322_333_strict'] += (live & no322 & no333 & strict).bit_count()
        del by_count
    return dict(r)


def main():
    d = Path(__file__).resolve().parent
    patch, _ = graph_data((0,1))
    degrees = [sum(v in e for e in patch) for v in range(12)]
    hub, = [i for i,v in enumerate(degrees) if v == 1]
    ports = [i for i,v in enumerate(degrees) if v == 2]
    assert sorted(degrees) == [1]+[2]*4+[3]*7
    all_counts = []
    total = Counter()
    for chosen in combinations(ports, 2):
        remaining = tuple(v for v in ports if v not in chosen)
        extra = tuple(sorted([*(tuple(sorted((hub,v))) for v in chosen), remaining]))
        es = patch + list(extra)
        assert len(set(es)) == len(es) == 18
        assert all(sum(v in e for e in es) == 3 for v in range(12))
        r = solve(es)
        total.update(r)
        all_counts.append(dict(extra=extra, counts=r))
        print(extra, r, flush=True)
    old = json.loads((d/'fano_cap_seed.json').read_text())
    for row, ref in zip(all_counts, old, strict=True):
        assert row['extra'] == tuple(map(tuple,ref['extra']))
        assert [row['counts'][k] for k in ('after_322','after_322_333_strict','free_322_333_strict')] == ref['counts']
    print('TOTAL', dict(total), flush=True)
    (d/'verify_fano_cap_seed.json').write_text(json.dumps(all_counts, indent=1)+'\n')


if __name__ == '__main__':
    main()
