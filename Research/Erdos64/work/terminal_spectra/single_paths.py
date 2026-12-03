"""All simple one-path menus between the degree-two sites of the named substrate."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def main():
    base = json.loads((HERE.parent / 'physical_dichotomy' /
                       'completion_results.json').read_text())[-1]['result']
    colors = base['color']
    adj = [[] for _ in colors]
    for u, v in base['T']:
        adj[u].append(v)
        adj[v].append(u)
    ports = [i for i, n in enumerate(adj) if len(n) == 2]
    paths = defaultdict(set)
    for a in ports:
        def extend(v, used):
            if v > a and v in ports:
                paths[a, v].add(used.bit_count() - 1)
            for w in adj[v]:
                if not used >> w & 1:
                    extend(w, used | (1 << w))
        extend(a, 1 << a)
    rows = []
    for p in (0, 1):
        group = [lengths for (u, v), lengths in paths.items() if colors[u] ^ colors[v] == p]
        common = sorted(set.intersection(*group))
        rows.append(dict(parity=p, cases=len(group), common=common,
                         distances=dict(sorted(Counter(min(s) for s in group).items()))))
    print(rows)
    assert len(paths) == len(list(combinations(ports, 2)))
    (HERE / 'single_paths.json').write_text(json.dumps(dict(groups=rows,
        spectra=[dict(ports=k, lengths=sorted(s)) for k, s in sorted(paths.items())]),
        separators=(',', ':')) + '\n')


if __name__ == '__main__':
    main()
