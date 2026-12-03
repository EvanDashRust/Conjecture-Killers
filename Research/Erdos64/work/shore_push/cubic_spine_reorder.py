"""Physical chord-pairing tests on a cubic two-shore graph. No external packages."""

import argparse
from collections import Counter
import json
from pathlib import Path


def edge(g, a, b):
    assert a != b and b not in g[a] and a not in g[b]
    g[a].add(b)
    g[b].add(a)


def chain(g, a, b, n):
    for _ in range(n):
        s = len(g)
        g.extend(set() for _ in range(4))
        for u, v in [(a,s), (s,s+1), (s,s+2), (s+1,s+2), (s+1,s+3), (s+2,s+3)]:
            edge(g,u,v)
        a = s+3
    edge(g,a,b)


def paths(g, a, b):
    def walk(p, seen):
        if p[-1] == b:
            yield tuple(p)
            return
        for v in sorted(g[p[-1]] - seen):
            yield from walk(p+[v], seen|{v})
    yield from walk([a],{a})


def components(g):
    left = set(range(len(g)))
    answer = []
    while left:
        remaining = [left.pop()]
        c = set(remaining)
        while remaining:
            v = remaining.pop()
            new = left.intersection(g[v])
            c.update(new)
            left.difference_update(new)
            remaining.extend(new)
        answer.append(c)
    return answer


def chord_spectrum(g, spine):
    idx = {v:i for i,v in enumerate(spine)}
    chords = [(idx[u],idx[v]) for u, row in enumerate(g) for v in row
              if idx[u]+1 < idx[v]]
    assert len(chords)*2 == len(spine)
    assert len(set(i for c in chords for i in c)) == len(spine)
    accepted = Counter()
    for mask in range(1<<len(chords)):
        use = [c for i,c in enumerate(chords) if mask & (1<<i)]
        if not use:
            accepted[len(spine)-1] += 1
            continue
        z = sorted(v for c in use for v in c)
        # Complementary pairing after closing the surviving end segments.
        comp = {z[i]: z[(i+1)%len(z)] for i in range(1,len(z),2)}
        comp.update({v:k for k,v in comp.items()})
        mates = dict(use)
        mates.update({v:k for k,v in use})
        seen = set()
        v = z[0]
        while v not in seen:
            seen.update((v,mates[v]))
            v = comp[mates[v]]
        if len(seen) == len(z):
            loss = sum(b-a for a,b in zip(z[::2],z[1::2])) - len(use)
            accepted[len(spine)-1-loss] += 1
    return accepted


def build():
    g = [set() for _ in range(4)]
    s,t,x,y = range(4)
    chain(g,s,x,1)
    edge(g,s,y)
    edge(g,x,t)
    chain(g,y,t,1)
    chain(g,x,y,3)
    paths_st = list(paths(g,s,t))
    b = max(map(len,paths_st))-1
    longest = [p for p in paths_st if len(p)==b+1]
    all_lengths = Counter(len(p)-1 for p in paths_st)
    assert b+1 == len(g) == 24
    monotone = set()
    for spine in longest:
        assert spine.index(x) < spine.index(y)
        index = {v:i for i,v in enumerate(spine)}
        for p in paths_st:
            seq = [index[v] for v in p]
            if seq == sorted(seq):
                monotone.add(len(p)-1)
        assert chord_spectrum(g,spine) == all_lengths
    # Join two disjoint copies to form the full graph.
    n=len(g)
    host = [set(vs) for vs in g] + [{v+n for v in vs} for vs in g]
    edge(host,s,s+n)
    edge(host,t,t+n)
    assert all(len(vs)==3 for vs in host) and len(components(host))==1
    for u in range(len(host)):
        vs = set(range(len(host)))-{u}
        start = min(vs)
        stack = [start]
        vs.remove(start)
        while stack:
            new = vs & host[stack.pop()]
            vs -= new
            stack.extend(new)
        assert not vs
    dyadic = {4,8,16,32}
    assert not dyadic & {a+b+2 for a in monotone for b in monotone}
    crosses = {a+b+2 for a in all_lengths for b in all_lengths} & dyadic
    assert crosses == {32}
    p,q = next((p,q) for p in paths_st for q in paths_st if len(p)+len(q)==32)
    cycle = list(p)+[v+n for v in reversed(q)]
    assert len(cycle)==len(set(cycle))==32
    assert all(v in host[u] for u,v in zip(cycle,cycle[1:]+cycle[:1]))
    return dict(edges=[[v,w] for v,row in enumerate(host) for w in sorted(row) if v<w],
                shore_order=n, seam=[[s,s+n],[t,t+n]], max_terminal_length=b,
                longest_spines=len(longest), spectrum_counts=dict(sorted(all_lengths.items())),
                monotone_lengths=sorted(monotone), crossing_dyadics=sorted(crosses),
                physical_cycle=cycle)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',type=Path)
    args=p.parse_args()
    data=build()
    if args.check:
        assert json.loads(args.check.read_text())==json.loads(json.dumps(data))
        print(f"48 cubic vertices; checked all {data['longest_spines']} Hamilton spines, "
              f"{sum(data['spectrum_counts'].values())} terminal paths per shore; "
              f"monotone lengths {data['monotone_lengths']}; crossing dyadics [32].")
    else:
        print(json.dumps(data,indent=2))
