"""Compare an unchanged exterior route in all 24 completions against the entire local physical patch."""
from collections import deque
from pathlib import Path
import json
import sys

from reciprocal_smooth import physical_edge_set, smoothing_records


def neighbors(edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return adj


def paths(adj, a, b, lengths=None):
    dist = {b: 0}
    queue = deque([b])
    while queue:
        u = queue.popleft()
        for v in adj.get(u, ()):
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    seen = {a}
    route = [a]

    def walk(u):
        k = len(route) - 1
        if u == b:
            if lengths is None or k in lengths:
                yield tuple(route)
            return
        if u not in dist or lengths is not None and k + dist[u] > max(lengths):
            return
        for v in sorted(adj.get(u, ())):
            if v in seen:
                continue
            route.append(v)
            seen.add(v)
            yield from walk(v)
            route.pop()
            seen.remove(v)
    yield from walk(a)


def study(d):
    physical = physical_edge_set(d)
    records = list(smoothing_records(d))
    seals = set.intersection(*(set(r['added_edges']) for r in records))
    patch = set.union(*(set(r['changed_sites']) for r in records))
    common = set.intersection(physical, *(set(r['smoothed_edges']) for r in records))
    assert len(records) == 24
    answer = []
    for a, b in sorted(seals):
        local = neighbors(e for e in physical if set(e) <= patch)
        patch_paths = sorted({len(p)-1 for p in paths(local, a, b)})
        exterior = neighbors(e for e in common if not set(e) & (patch - {a,b}))
        for length in [3,7,15,31]:
            route = next(paths(exterior, a, b, {length}), None)
            if route:
                totals = [length+v for v in patch_paths]
                dyadics = [v for v in totals if v >= 4 and (v & (v-1)) == 0]
                answer.append(dict(edge=[a,b],route=route,exterior_length=length,
                                   physical_patch_path_lengths=patch_paths,physical_dyadics=dyadics))
                if not dyadics:
                    break
    return dict(patch=sorted(patch), common_new_edges=sorted(seals), cases=answer)


if __name__ == '__main__':
    for name in sys.argv[1:]:
        source = Path(name)
        result = study(json.loads(source.read_text()))
        source.with_name(source.stem+'_smoothing_transfer.json').write_text(json.dumps(result,indent=1)+'\n')
        print(source.name,len(result['patch']),[(x['edge'],x['exterior_length'],x['physical_patch_path_lengths'],
              x['physical_dyadics']) for x in result['cases']])
