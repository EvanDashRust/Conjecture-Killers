"""Check the cap menu table via complete physical cycles in the restored base."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'/'review'))
from verify_completion import cycles, optimal_colorings, read_graph


def main():
    edges, adj, first = read_graph()
    rows = json.loads((HERE/'hard_cap_menus.json').read_text())
    certified_cost, _, opts = optimal_colorings(len(adj),edges)
    assert certified_cost == 10
    defects = {c:sum(1 << i for i,(v,w) in enumerate(edges) if (c >> v ^ c >> w) & 1 == 0)
               for c in opts}
    assert len(defects) == 1121
    all_deleted = ((1 << len(edges)) - 1) ^ ((1 << first) - 1)
    menus = {(r['deleted'],r['color']): [set(),set(),set()] for r in rows}
    by_deleted = defaultdict(list)
    for (i,color), cells in menus.items():
        deleted = 1 << (first+i)
        by_deleted[deleted].append((defects[color] ^ (defects[color] & deleted), cells))
    powers = defaultdict(list)
    for cycle in cycles(adj):
        length = cycle.bit_count()
        if length in (4,8,16,32):
            powers[length].append(cycle)
        remaining = cycle & all_deleted
        while remaining:
            deleted = remaining & -remaining
            remaining ^= deleted
            for mask,cells in by_deleted[deleted]:
                k = (cycle & mask).bit_count()
                if k <= 2:
                    cells[k].add(length-1)
    # A crossing dyadic in the restored graph disappears exactly for the
    # choices deleting one of its own edges. Intersect all such constraints.
    found = set()
    for color,mask in defects.items():
        can_delete = all_deleted
        for length in sorted(powers):
            for cycle in powers[length]:
                if not cycle & mask:
                    can_delete &= cycle
                    if not can_delete:
                        break
            if not can_delete:
                break
        for i in range(10):
            if can_delete >> (first+i) & 1:
                found.add((i,color))
    assert len(rows) == len(menus) and set(menus) == found
    for r in rows:
        i,c = r['deleted'],r['color']
        assert tuple(r['edge']) == edges[first+i]
        assert r['opposite'] == int(not (defects[c] >> (first+i) & 1))
        assert [sorted(s) for s in menus[i,c]] == r['lengths']
    print('Normalized base optima',len(defects),'; restored graph minimum defects',certified_cost)
    print('Dyadic cycles in restored graph', {k:len(v) for k,v in sorted(powers.items())})
    print('Exact hard cap counts by terminal parity',dict(Counter(r['opposite'] for r in rows)))
    for opp in (0,1):
        for k in (0,1,2):
            common = set.intersection(*(set(r['lengths'][k]) for r in rows if r['opposite']==opp))
            print('terminal parity',opp,'internal mates',k,'common lengths',sorted(common))


if __name__ == '__main__':
    main()
