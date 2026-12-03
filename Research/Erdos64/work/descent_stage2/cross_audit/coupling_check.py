"""Direct finite replay of the random flip on one supplied maximum cut."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path


def subsets(values):
    return (s for k in range(len(values)+1) for s in combinations(values,k))


def main():
    data = json.loads((Path(__file__).resolve().parents[1]/'crossing_kernel.json').read_text())
    edges = list(map(tuple,data['edges']))
    colors = data['color']
    vertices = range(len(colors))
    pairs = [e for e in edges if colors[e[0]] == colors[e[1]]]
    marked = {v:i for i,p in enumerate(pairs) for v in p}
    crossing = [e for e in edges if e not in pairs]
    N = [(x,y) for x,y in crossing if x in marked and y in marked]
    U = [v for v in vertices if v not in marked]
    neighbors = {u:[y if u == x else x for x,y in edges if u in (x,y)] for u in U}
    assert len(marked) == 2*len(pairs) and len(pairs) == 8
    assert all(len(neighbors[u]) == 3 for u in U)
    assert len({v for e in N for v in e}) == 2*len(N)
    histogram = Counter()
    min_slack = None
    scenarios = 0
    bits_tests = 0
    for aset in subsets(list(range(len(pairs)))):
        A = set(aset)
        internal = [(x,y) for x,y in N if {marked[x],marked[y]} <= A]
        b = sum((marked[x] in A) != (marked[y] in A) for x,y in N)
        r = {u:sum(marked.get(v) in A for v in neighbors[u]) for u in U}
        for choice in subsets(internal):
            J = tuple(choice)
            used = {marked[v] for e in J for v in e}
            if len(used) != 2*len(J):
                continue
            # A block is a list of (physical pair, reference endpoint).
            blocks = [[(marked[x],x),(marked[y],y)] for x,y in J]
            blocks += [[(i,pairs[i][0])] for i in A-used]
            trials = 1 << len(blocks)
            sum_loss = sum_suggestions = sum_n_losses = 0
            for coins in product((0,1),repeat=len(blocks)):
                flip = set()
                for coin, block in zip(coins,blocks):
                    for i,first in block:
                        second, = set(pairs[i]) - {first}
                        flip.add(first if coin else second)
                assert len(flip) == len(A)
                uflags = {u:sum(v in flip for v in neighbors[u]) >= 2 for u in U}
                sum_suggestions += sum((v in flip) != uflags[u] for u in U for v in neighbors[u])
                flip.update(u for u in U if uflags[u])
                nloss = sum((x in flip) != (y in flip) for x,y in N)
                sum_n_losses += nloss
                lost = sum((x in flip) != (y in flip) for x,y in crossing)
                gained = sum((x in flip) != (y in flip) for x,y in pairs)
                assert gained == len(A) and gained <= lost
                sum_loss += lost
            assert 2*sum_n_losses == trials*(len(internal)+b-len(J))
            assert 8*sum_suggestions == trials*sum(z*(5-z) for z in r.values())
            assert len(A)*trials <= sum_loss <= sum_n_losses+sum_suggestions
            assert 4*len(A) == 2*len(internal)+b+sum(r.values())
            slack = b+sum(z in (1,2) for z in r.values())-2*len(J)
            assert slack >= 0
            if len(J):
                min_slack = slack if min_slack is None else min(min_slack,slack)
            histogram[len(J)] += 1
            scenarios += 1
            bits_tests += trials
    return (f'{len(colors)} vertices, {len(pairs)} marked pairs, {len(N)} marked crossing links; '
            f'{scenarios} choices of (A,J), {bits_tests} actual flips.\n'
            f'All exact suggestion and N-edge expectations, port identities, and inequalities passed. '
            f'Matching-size histogram {dict(sorted(histogram.items()))}; minimum slack for nonempty J {min_slack}.')


if __name__ == '__main__':
    assert __debug__
    log = main()
    print(log)
    Path(__file__).with_suffix('.log').write_text(log+'\n',encoding='utf-8')
