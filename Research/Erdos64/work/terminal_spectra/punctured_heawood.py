"""Small exact obstruction certificates on the 21 physical edges of the Heawood base."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def base_cycles():
    edges = [(p, 7+n) for p in range(1,8) for n in range(1,8) if (p & n).bit_count()%2 == 0]
    # A quadrangle of lines has three-wise distinct pair intersections. Its
    # three cyclic orderings yield exactly the three incidence eight-cycles.
    cycles = {}
    for a,b,c,d in combinations(range(8,15),4):
        for lines in ((a,b,c,d),(a,b,d,c),(a,c,b,d)):
            ring = []
            for u,v in zip(lines,lines[1:]+lines[:1]):
                p, = [i for i in range(1,8) if (i,u) in edges and (i,v) in edges]
                ring.extend((u,p))
            if len(set(ring)) == 8:
                mask = sum(1 << edges.index(tuple(sorted((u,v))))
                           for u,v in zip(ring,ring[1:]+ring[:1]))
                cycles[mask] = ring
    assert len(cycles) == 21
    return edges, cycles


def find_proof(marks, cycles):
    sparse = []
    for key, ring in cycles.items():
        hits = sum(v in ring for v in marks)
        if not hits:
            return dict(method='avoiding', masks=[key])
        if hits == 1:
            sparse.append(key)
    # A contradictory binary sign system has an odd set of rows summing to zero.
    basis = {}
    for i, mask in enumerate(sparse):
        v, support = 2*mask+1, 1 << i
        while v>1 and v.bit_length() in basis:
            prev, used = basis[v.bit_length()]
            v ^= prev
            support ^= used
        if v == 1:
            return dict(method='odd dependence', masks=[m for j,m in enumerate(sparse) if support >> j & 1])
        if v:
            basis[v.bit_length()] = (v,support)
    return dict(method='undetermined', masks=[])


def main():
    edges, cycles = base_cycles()
    result = {}
    for k in (3,4):
        records = []
        for marks in combinations_with_replacement(range(1,15),k):
            proof = find_proof(marks,cycles)
            family = proof['masks']
            if proof['method'] == 'odd dependence':
                parity = 0
                for m in family:
                    parity ^= m
                    assert sum(v in cycles[m] for v in marks) == 1
                assert parity == 0 and len(family)%2
            records.append(dict(marks=marks, **proof))
        result[k] = dict(hist=dict(Counter(r['method'] for r in records)), records=records)
        print(k, result[k]['hist'])
    assert 'undetermined' not in result[3]['hist']
    witness = next(r for r in result[3]['records'] if r['marks'] == (1,2,4))
    print('independent points:', [cycles[m] for m in witness['masks']])
    (HERE/'punctured_heawood.json').write_text(json.dumps(dict(edges=edges,cycles=cycles,
        counts={k:r['hist'] for k,r in result.items()},three=result[3]['records'],
        undecided_four=[r['marks'] for r in result[4]['records'] if r['method']=='undetermined']),
        separators=(',',':'))+'\n')


if __name__ == '__main__':
    main()
