"""Verify the listed 4-fold turn models solely by enumerating true paths.
No external solver or library required. Run with assertions enabled.
"""
from itertools import combinations, permutations, product
from collections import Counter
import hashlib
from pathlib import Path
import json
import check_uniform_obstruction as old

assert __debug__


def graph6(g):
    n = len(g)
    bits = [int(j in g[i]) for i in range(n) for j in range(i)]
    bits += [0]*((-len(bits))%6)
    return bytes([63+n]+[63+sum(32*b >> j for j,b in enumerate(bits[i:i+6]))
                         for i in range(0,len(bits),6)])+b'\n'


def make_graph(n, edges):
    g = [set() for _ in range(n)]
    for i,j in edges:
        assert 0 <= i < n and 0 <= j < n and i != j
        assert j not in g[i]
        g[i].add(j)
        g[j].add(i)
    return g


def paths(g, S, a, b):
    todo = [[a]]
    while todo:
        w = todo.pop()
        if w[-1] == b:
            yield w
            continue
        for y in (g[w[-1]] & S) - set(w):
            todo.append(w+[y])


def verify(rec):
    g = make_graph(rec['order'], rec['edges'])
    D = [set(u) for u in rec['cells']]
    assert len(D) == 4
    owner = {x:i for i,u in enumerate(D) for x in u}
    assert len(owner)==sum(map(len,D))
    toll = [{int(k):v for k,v in row.items()} for row in rec['tolls']]
    assert all(set(row)<=u for row,u in zip(toll,D))
    used = set(owner)
    seams = {}
    for p in rec['seams']:
        assert len(p)>=2 and len(p)==len(set(p))
        assert all(a in g[b] for a,b in zip(p,p[1:]))
        assert used.isdisjoint(p[1:-1])
        used.update(p[1:-1])
        i,j = owner[p[0]],owner[p[-1]]
        assert i != j and (i,j) not in seams
        seams[i,j] = p
        seams[j,i] = p[::-1]
        assert len(p)-1+toll[i][p[0]]+toll[j][p[-1]] == 4
    assert len(seams)==12
    turns = {}
    for i in range(4):
        for j,k in permutations(set(range(4))-{i},2):
            a,b = seams[i,j][0],seams[i,k][0]
            targets = [p for p in paths(g,D[i],a,b)
                       if len(p)-1 == toll[i][a]+toll[i][b]]
            assert targets
            turns[j,i,k] = targets[0]
    counts = Counter()
    for r in [3,4]:
        for C in permutations(range(4),r):
            if C[0] != min(C) or C[1]>C[-1]:
                continue
            walk = []
            for p,i in enumerate(C):
                j,k = C[p-1],C[(p+1)%r]
                walk += turns[j,i,k][:-1]
                walk += seams[i,k][:-1]
            assert len(walk) == len(set(walk)) == 4*r
            assert all(walk[i-1] in g[x] for i,x in enumerate(walk))
            counts[len(walk)] += 1
    assert counts == {12:4,16:3}
    return g,counts


def main():
    cases = json.loads(Path(__file__).with_name('turn_models.json').read_text())
    checksums = {24:"595432990810aba675f52554d9757ee75696be4718f547e7d9cfb33855136866",
                 26:"fe396d5daa5a092e3932c7ebe7bae3bf4c1e31d8580ed5283b0c94ed30516807"}
    tally = Counter()
    sizes = Counter()
    graphs = {}
    for nm,rec in cases.items():
        g,c=verify(rec)
        graphs[nm]=g
        tally.update(c)
        sizes.update(len(t) for t in rec['cells'])
    for n,count in [(24,4),(26,23)]:
        data = b''.join(graph6(graphs[f'M{n}_{i}']) for i in range(count))
        sig = hashlib.sha256(data).hexdigest()
        assert sig == checksums[n], (n,sig)
        print('order',n,'rows',count,'sha256',sig)
    assert graphs['F']==old.graph(21,old.edges(old.F),old.F_PORTS)
    assert graphs['H']==old.graph(27,old.edges(old.H),old.H_PORTS)
    assert graphs['double']==old.double(21,old.edges(old.F),old.F_PORTS)
    print("verified turn models",len(cases),"region sizes",sorted(sizes.items()))
    print("edge-by-edge simple cycle lifts",sorted(tally.items()))
    tests = 0
    for w in range(1,101):
        for b in range(w+1):
            for length in [4*(w+b), 4*(w+b)-3*b]:
                assert 3*w <= length-(w+b) <= 6*w
                tests += 1
    print("diameter-three endpoints",tests)


if __name__ == "__main__":
    main()
