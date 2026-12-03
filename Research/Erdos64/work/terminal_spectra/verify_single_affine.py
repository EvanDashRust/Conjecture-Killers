"""Replay single_paths.json by the two-odd-vertex cosets of the binary cycle space."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


def main():
    d = json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    es = sorted(tuple(sorted(e)) for e in d['T'])
    adj = [[] for _ in d['color']]
    sums = []
    incident = [0]*len(adj)
    for i,(a,b) in enumerate(es):
        assert d['color'][a] != d['color'][b]
        sums.append(a+b)
        for u,v in ((a,b),(b,a)):
            adj[u].append((v,1<<i))
            incident[u] |= 1<<i
    ports = [v for v,row in enumerate(adj) if len(row)==2]
    assert len(ports)==20 and min(map(len,adj))==2 and max(map(len,adj))==3
    tree = set()
    routes = {0:0}
    queue = [0]
    for v in queue:
        for u,bit in adj[v]:
            if u not in routes:
                tree.add(bit)
                routes[u] = routes[v]^bit
                queue.append(u)
    assert len(routes)==40
    space=[0]
    for i,(a,b) in enumerate(es):
        if 1<<i not in tree:
            basis = routes[a]^routes[b]^(1<<i)
            space += [item^basis for item in space]
    assert len(set(space))==len(space)==2048
    paths = {}
    for a,b in combinations(ports,2):
        origin = routes[a]^routes[b]
        menu = set()
        for cycle in space:
            subset = left = origin^cycle
            current = a
            while current != b:
                incident_now = incident[current]&left
                assert incident_now and not incident_now&(incident_now-1)
                left ^= incident_now
                current = sums[incident_now.bit_length()-1]-current
            if not left:
                menu.add(subset.bit_count())
        assert all((e%2)==(d['color'][a]^d['color'][b]) for e in menu)
        paths[a,b] = tuple(sorted(menu))
    producer=json.loads((HERE/'single_paths.json').read_text())
    assert paths=={tuple(r['ports']):tuple(r['lengths']) for r in producer['spectra']}
    distinct = sorted(set(paths.values()))
    gap = max(v-u for m in distinct for u,v in zip(m,m[1:]))
    margin = min(m[-1]-2*m[0] for m in distinct)
    # Keep only maximal runs of the appropriate parity. Every nonmaximal
    # subinterval has a margin at most that of its containing maximal run.
    seeds = Counter()
    for m1,m2 in combinations_with_replacement(distinct,2):
        vals = sorted({x+y for x in m1 for y in m2})
        runs = []
        for v in vals:
            if not runs or v != runs[-1][-1]+2:
                runs.append([])
            runs[-1].append(v)
        seeds[max(run[-1]-2*run[0] for run in runs if run[-1]-run[0]>=gap-2)] += 1
    assert margin==13 and gap==4 and min(seeds)==26
    chords = Counter()
    for (a,b),m in paths.items():
        if d['color'][a]!=d['color'][b] and (a,b) not in es:
            chords[tuple(q for q in (4,8,16,32) if q-1 in m)] += 1
    assert all(32 in lengths for lengths in chords) and sum(chords.values())==94
    result=dict(terminal_pairs=len(paths),distinct_menus=len(distinct),max_gap=gap,
                minimum_single_margin=margin,minimum_pair_seed_margin=min(seeds),
                seed_cases=sum(seeds.values()), seed_histogram=dict(sorted(seeds.items())),
                new_chords={str(k):v for k,v in sorted(chords.items())})
    print(json.dumps(result,indent=1))
    (HERE/'verify_single_affine.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__=='__main__':
    main()
