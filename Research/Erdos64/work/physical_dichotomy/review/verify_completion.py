"""Exact physical check of the last completed cut, using the standard library."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_graph():
    record = json.loads((HERE.parent/'completion_results.json').read_text())[-1]
    d = record['result']
    n = d['n']
    assert n == 40 and record['index'] == 1
    T, M = [list(tuple(sorted(e)) for e in d[key]) for key in ('T','M')]
    E = T + M
    assert set(range(n)) == {v for e in E for v in e}
    assert len(set(E)) == len(E) and all(a != b for a,b in E)
    adj = [[] for _ in range(n)]
    for i,(v,w) in enumerate(E):
        adj[v].append((w,1<<i))
        adj[w].append((v,1<<i))
    assert all(len(row) == 3 for row in adj)
    seen = {0}
    todo = [0]
    while todo:
        v = todo.pop()
        for w,_ in adj[v]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    assert len(seen) == n
    color = d['color']
    assert len(color) == n and set(color) == {0,1}
    assert all(color[v] != color[w] for v,w in T) and all(color[v] == color[w] for v,w in M)
    assert len({v for e in M for v in e}) == 2*len(M)
    return E, adj, len(T)


def optimal_colorings(n, E):
    """Eliminate the first unfixed vertex of smallest current neighborhood.

    Table values are minimum defect counts. On reversal each retained choice
    is taken exactly once. Vertex zero is fixed to eliminate color reversal.
    """
    factors = [((u,v),[1,0,0,1]) for u,v in E]
    # Force vertex zero to have color zero, with penalty above the edge count.
    factors.append(((0,),[0,len(E)+1]))
    alive = set(range(n))
    decisions = []
    width = 0
    while alive:
        hood = {v:set() for v in alive}
        for scope,_ in factors:
            for v in scope:
                hood[v].update(scope)
                hood[v].discard(v)
        v = min(alive,key=lambda u:(len(hood[u]),u))
        boundary = tuple(sorted(hood[v]))
        width = max(width,len(boundary))
        bag = (v,*boundary)
        touched = [(s,t) for s,t in factors if v in s]
        kept = [(s,t) for s,t in factors if v not in s]
        table = [0] * (1<<len(bag))
        for scope, cost in touched:
            locations = [bag.index(x) for x in scope]
            for m in range(len(table)):
                key = sum((m>>j&1)<<i for i,j in enumerate(locations))
                table[m] += cost[key]
        small, options = [], []
        for left,right in zip(table[::2],table[1::2]):
            best = min(left,right)
            small.append(best)
            options.append(int(left==best) + 2*int(right==best))
        kept.append((boundary,small))
        decisions.append((v,boundary,options))
        factors = kept
        alive.remove(v)
    optimum = sum(table[0] for _,table in factors)

    def recover(j,bits):
        if j < 0:
            yield bits
            return
        v,boundary,options = decisions[j]
        m = sum(((bits>>x)&1)<<i for i,x in enumerate(boundary))
        choice = options[m]
        if choice&1:
            yield from recover(j-1,bits)
        if choice&2:
            yield from recover(j-1,bits|(1<<v))
    return optimum,width,recover(len(decisions)-1,0)


def cycles(adj):
    """Unique minimum labeled start and one of the two traversal directions."""
    for start in range(len(adj)):
        for next_vertex,e in adj[start]:
            if next_vertex <= start:
                continue
            stack = [(next_vertex,1<<start|1<<next_vertex,e)]
            while stack:
                a,used,edges = stack.pop()
                for v, edge in adj[a]:
                    if v == start:
                        if a > next_vertex:
                            yield edges|edge
                    elif v > start and not (used>>v)&1:
                        stack.append((v,used|(1<<v),edges|edge))


def ordered_witness(cycle,E):
    adj = {}
    for j,(a,b) in enumerate(E):
        if cycle>>j&1:
            adj.setdefault(a,[]).append(b)
            adj.setdefault(b,[]).append(a)
    assert all(len(ns)==2 for ns in adj.values())
    p = [min(adj)]
    prev = None
    while True:
        w = next(v for v in adj[p[-1]] if v != prev)
        if w == p[0]:
            break
        prev = p[-1]
        p.append(w)
    assert len(p)==len(set(p))==len(adj)
    return p


def main():
    E,adj,t = read_graph()
    n = len(adj)
    M = (1<<len(E))-(1<<t)
    optimum,width,good = optimal_colorings(n,E)
    assert optimum == len(E)-t
    cuts = []
    for z in good:
        assert not z&1
        mono = sum(1<<i for i,(a,b) in enumerate(E) if (z>>a ^ z>>b)&1 == 0)
        assert mono.bit_count()==optimum
        cuts.append(mono)
    assert M in cuts and len(cuts)==len(set(cuts))
    print('optimum',len(E)-optimum,'width',width,'cuts modulo complement',len(cuts),flush=True)
    spectra, cross, dyadics, hits = Counter(),Counter(),{},Counter()
    witness = None
    for cyc in cycles(adj):
        length = cyc.bit_count()
        spectra[length] += 1
        used = (cyc&M).bit_count()
        if used == 0:
            cross[length] += 1
        if length >= 4 and length&(length-1) == 0:
            hits[length,used] += 1
            dyadics.setdefault(length,[]).append(cyc)
            if used==2 and (witness is None or length<witness.bit_count()):
                witness=cyc
    assert set(spectra).isdisjoint((3,4)) and witness is not None
    assert not any(length >= 4 and length&(length-1) == 0 for length in cross)
    print('simple cycles',sum(spectra.values()),'girth',min(spectra),'dyadic counts',
          {k:len(v) for k,v in dyadics.items()},flush=True)
    all_dyadic = [x for length in sorted(dyadics) for x in dyadics[length]]
    hist = Counter()
    for mono in cuts:
        best = min((mono&cyc).bit_count() for cyc in all_dyadic)
        hist[best] += 1
    out = dict(vertices=n, edges=len(E), maximum_crossing_edges=t, minimum_monochromatic=optimum,
               elimination_width=width, maximum_cuts_mod_complement=len(cuts), girth=min(spectra),
               all_simple_cycle_counts=dict(sorted(spectra.items())), crossing_cycle_counts=dict(sorted(cross.items())),
               specified_dyadics_by_matching_hits={str(k):{z:count for (l,z),count in sorted(hits.items()) if l==k}
                                                    for k in sorted(dyadics)},
               minimum_hits_per_maximum_cut_mod_complement=dict(sorted(hist.items())),
               two_hit_physical_cycle=ordered_witness(witness,E),
               two_hit_matching_edges=[e for j,e in enumerate(E) if witness&M&(1<<j)])
    (HERE/'completion_verification.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('minimum-hit histogram',dict(hist),'specified result',out['two_hit_physical_cycle'],
          out['two_hit_matching_edges'],flush=True)


if __name__ == '__main__':
    assert __debug__
    main()
