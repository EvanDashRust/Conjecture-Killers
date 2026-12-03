"""Realize the seven-label codimension-three obstruction on an exact (3,3) incidence graph."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
import random

HERE = Path(__file__).resolve().parent
LINES = sorted({tuple(sorted((a, b, a ^ b))) for a, b in combinations(range(1, 8), 2)})


def pivots(columns):
    basis = {}
    chosen = []
    for index, col in enumerate(columns):
        value = sum(1 << u for u in col)
        while value:
            j = value.bit_length() - 1
            if j not in basis:
                basis[j] = value
                chosen.append(index)
                break
            value ^= basis[j]
    return chosen


def main():
    sheets = 9
    for seed in range(100):
        rng = random.Random(seed)
        columns = []
        for line in LINES:
            perm = [rng.sample(range(sheets), sheets) for _ in line]
            columns.extend([[(a-1)*sheets + p[i] for a, p in zip(line, perm)]
                            for i in range(sheets)])
        chosen = pivots(columns)
        if len(chosen) == len(columns)-3:
            break
    else:
        raise AssertionError('No full-rank example in specified range')
    omitted = sorted(set(range(len(columns))) - set(chosen))
    cuts = next(v for v in product(*(columns[c] for c in omitted)) if len(set(v)) == 3)
    full = [list(col) for col in columns]
    for j, v in zip(omitted, cuts):
        full[j].remove(v)
    counts = Counter(tuple(sorted(1+v//sheets for v in columns[i])) for i in chosen)
    assert set(counts) == set(LINES)
    assert all(sum(1 for col in full if v in col) == 3-int(v in cuts)
               for v in range(7*sheets))
    assert all(len(set(x)&set(y)) <= 1 for x, y in combinations(full, 2))
    # At each column a routed bipartite edge consumes one site of each sign.
    # Extra incidences must be discarded even with full routing freedom inside each line type.
    histogram = Counter()
    for word in product((-1, 0, 1), repeat=7):
        if any(word):
            loss = sum(n*abs(sum(word[v-1] for v in L)) for L,n in counts.items())
            histogram[loss] += 1
    assert min(histogram) >= min(counts.values()) >= 6
    result = dict(sheets=sheets, seed=seed, rank=len(chosen), regular_columns=chosen,
        missing_columns=omitted, omitted_rows=cuts, actual_column_neighbors=full,
        labels=[1+v//sheets for v in range(7*sheets)], line_types=LINES,
        regular_multiplicities=[counts[L] for L in LINES], minimum_unrouted=min(histogram),
        minimizers=histogram[min(histogram)], total_nonzero_palettes=sum(histogram.values()))
    (HERE/'fano_palette_barrier.json').write_text(json.dumps(result, indent=1)+'\n')
    print({k:result[k] for k in ('seed','rank','regular_multiplicities','minimum_unrouted','minimizers')})


if __name__ == '__main__':
    main()
