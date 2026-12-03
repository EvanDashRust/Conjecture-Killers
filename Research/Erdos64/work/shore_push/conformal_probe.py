"""Probe conformal two-mate cycles on six-port subdivisions of small cubic kernels."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'physical_dichotomy'))
from blocks import cut_table, cycles_paths, dyadic, graph6


def materialize(n, edges, lengths, coloring):
    physical = []
    colors = [(coloring >> i) & 1 for i in range(n)]
    ports = [[], []]
    for (u, v), length in zip(edges, lengths):
        for _ in range(1, length):
            w = len(colors)
            colors.append(1 - colors[u])
            ports[colors[w]].append(w)
            physical.append((u, w))
            u = w
        assert colors[u] != colors[v]
        physical.append((u, v))
    return physical, colors, ports


def matching_test(edges, colors):
    neighbors = [0] * len(colors)
    for i, j in edges:
        neighbors[i] |= 1 << j
        neighbors[j] |= 1 << i
    memo = {0: True}
    def match(mask):
        if mask not in memo:
            bit = mask & -mask
            options = neighbors[bit.bit_length()-1] & mask
            memo[mask] = False
            while options:
                partner = options & -options
                if match(mask ^ bit ^ partner):
                    memo[mask] = True
                    break
                options ^= partner
        return memo[mask]
    return match


def test_kernel(n, edges, distinct, stats, examples, calibration):
    cycles = list(cycles_paths(n, edges))
    for same, coloring in cut_table(n, edges):
        ones = same.bit_count()
        if ones > 6 or ones % 2:
            continue
        for triple in combinations((i for i in range(len(edges)) if not same >> i & 1), (6-ones)//2):
            threes = sum(1 << i for i in triple)
            lengths = [1 + ((same >> i) & 1) + 2*((threes >> i) & 1) for i in range(len(edges))]
            hard = all(not dyadic(c.bit_count()+(c & same).bit_count()+2*(c & threes).bit_count()) for c in cycles)
            if not hard and not calibration:
                continue
            crossing, colors, ports = materialize(n, edges, lengths, coloring)
            if list(map(len, ports)) != [3, 3]:
                continue
            branch = 'hard' if hard else 'calibration'
            stats[branch + '_subdivisions'] += 1
            full = (1 << len(colors))-1
            match = matching_test(crossing, colors)
            for x in ports[0]:
                for y in ports[1]:
                    mates = [tuple(v for v in part if v != exposed) for part, exposed in zip(ports,(x,y))]
                    phys = crossing + mates
                    # At least two defects for this coloring, and at least four
                    # if the two exposed terminals change their relative color.
                    # A tied cut separating them is excluded even for penalty one.
                    internal = [3, 5]
                    for defect, cut in cut_table(len(colors), phys):
                        equal = ((cut >> x) ^ (cut >> y)) & 1 == 0
                        internal[equal] = min(internal[equal], defect.bit_count())
                    if internal[0] != 2 or internal[1] < 4:
                        continue
                    stats[branch + '_cost_2_4_choices'] += 1
                    if not match(full) or not match(full ^ sum(1 << v for edge in mates for v in edge)):
                        stats[branch+'_missing_matching'] += 1
                        continue
                    all_lengths, conformal = set(), set()
                    for mask in cycles_paths(len(colors), phys):
                        if mask >> len(crossing) != 3:
                            continue
                        length = mask.bit_count()
                        all_lengths.add(length)
                        used = 0
                        for i, (a, b) in enumerate(phys):
                            if mask >> i & 1:
                                used |= (1 << a) | (1 << b)
                        if match(full ^ used):
                            conformal.add(length)
                    result = (branch, any(map(dyadic, all_lengths)), any(map(dyadic, conformal)))
                    stats[str(result)] += 1
                    if result not in distinct:
                        distinct.add(result)
                        examples.append(dict(result=result, n=len(colors), crossing=crossing,
                                             colors=colors, mates=mates, exposed=[x,y], parity_cost=internal,
                                             possible=sorted(all_lengths), conformal=sorted(conformal)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--calibration', action='store_true')
    args = parser.parse_args()
    stats, examples, distinct = Counter(), [], set()
    for n in args.orders:
        for line in (HERE.parent / 'reviewer' / f'cub{n:02}.g6').read_text().splitlines():
            _, edges = graph6(line)
            test_kernel(n, edges, distinct, stats, examples, args.calibration)
        print(n, dict(stats), flush=True)
    out = HERE / ('conformal_calibration.json' if args.calibration else 'conformal_hard.json')
    out.write_text(json.dumps(dict(orders=args.orders, counts=stats, witnesses=examples), indent=1)+'\n')


if __name__ == '__main__':
    main()
