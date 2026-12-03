"""Test the cap hub of a cyclic physical three-cut against every rooted chart."""
import argparse
from collections import Counter
import json
from mutual_mate_charts import BASE, covered, signatures, sites, unpack
from second_mate_color import circuit


def cap_colorings(g, edges, root, hub):
    """Remove the hub; delete the mate and subdivide one marker physically."""
    rim = set(sites(g[hub]))
    if rim.intersection(root):
        return
    included = set(range(len(g))) - {hub}
    for marker in edges:
        if hub in marker or marker == root:
            continue
        color = {root[0]: 0}
        pending = [root[0]]
        while pending:
            u = pending.pop()
            for v in sites(g[u] & ~(1 << hub)):
                expected = color[u] ^ (tuple(sorted((u, v))) not in (root, marker))
                if v in color:
                    if color[v] != expected:
                        break
                else:
                    color[v] = expected
                    pending.append(v)
            else:
                continue
            break
        else:
            assert color.keys() == included
            exposed = 1 - color[marker[0]]
            # Physical crossing shore has three degree-two sites in either class.
            if 2 + (exposed == 0) + sum(color[u] == 0 for u in rim) != 3:
                continue
            graph = [set(sites(row)) - {hub} for row in g]
            graph[hub] = set(marker)  # reuse removed vertex for the exposed site
            for u, v in (root, marker):
                graph[u].remove(v)
                graph[v].remove(u)
            for u in marker:
                graph[u].add(hub)
            yield marker, exposed, graph


def scan(n):
    counts = Counter()
    examples = {}
    for token in (BASE / f"cub{n:02}.g6").read_bytes().splitlines():
        g = unpack(token)
        data = signatures(g)
        if data is None:
            continue
        edges, _, _, roots = data
        for r in roots:
            root = edges[r]
            acc = covered(g, edges, root)
            if acc is None:
                continue
            counts["roots"] += 1
            mask = acc[0] | acc[1] | acc[2] | acc[3]
            visited = set(root)
            for j in sites(mask):
                visited.update(edges[j])
            for z in set(range(n)) - visited:
                counts["unreachable_hubs"] += 1
                for marker, exposed, graph in cap_colorings(g, edges, root, z):
                    key = "pure" if exposed == 0 else "mixed"
                    counts[key] += 1
                    ex = dict(g6=token.decode(), root=root, hub=z, marker=marker)
                    examples.setdefault(key, ex)
                    if all(circuit(graph, 1 << k) is None for k in range(2, n.bit_length())):
                        counts["clean_" + key] += 1
                        examples.setdefault("clean_" + key, ex)
    print(json.dumps(dict(n=n, counts=dict(counts), examples=examples)), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("orders", nargs="+", type=int)
    for n in p.parse_args().orders:
        scan(n)
