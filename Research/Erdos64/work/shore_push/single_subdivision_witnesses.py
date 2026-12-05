"""Test all one-edge subdivisions of the two archived finite-prefix graphs.

For 370 vertices, seek a 64-cycle disjoint from the stored one using only base
rings of unused modules. Final assertions test physical edges directly.
"""
import gzip
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
WORK = HERE.parent


def edge_set(path):
    assert len(path) >= 4 and len(path) & (len(path)-1) == 0
    assert len(path) == len(set(path))
    return {tuple(sorted((u,v))) for u,v in zip(path,path[1:]+path[:1])}


def disjoint_small():
    data = json.loads((WORK/'parity/f5_tc_20.json').read_text())
    original = json.loads((WORK/'parity/f5_tc_20_long.json').read_text())['64']
    adj, base = data['adj'], data['quotient']
    block = [i for i,t in enumerate(data['types']) for _ in range(15 if t else 7)]
    used_blocks = {block[v] for v in original}
    ports = {(block[u],block[v]):u for u,row in enumerate(adj)
             for v in row if block[u] != block[v]}
    def rings(path):
        if len(path) >= 3 and path[0] in base[path[-1]] and path[1] < path[-1]:
            yield path
        for w in base[path[-1]]:
            if w not in used_blocks and w > path[0] and w not in path:
                yield from rings(path+[w])
    def in_module(path, end):
        if path[-1] == end:
            yield path
            return
        for w in adj[path[-1]]:
            if block[w] == block[end] and w not in path:
                yield from in_module(path+[w],end)
    for root in sorted(set(range(len(base))) - used_blocks):
        for ring in rings([root]):
            choices = {0: []}
            for i,x in enumerate(ring):
                start, end = ports[x,ring[i-1]],ports[x,ring[(i+1) % len(ring)]]
                options = {len(p):p for p in in_module([start],end)}
                choices = {k+l:left+right for k,left in choices.items()
                           for l,right in options.items() if k+l <= 64}
            if 64 in choices:
                second = choices[64]
                assert not set(original) & set(second)
                actual = {tuple(sorted((u,v))) for u,row in enumerate(adj) for v in row}
                assert edge_set(original) <= actual and edge_set(second) <= actual
                return second
    raise ValueError("No second witness on the tested base rings")


if __name__ == "__main__":
    second = disjoint_small()
    witness_file = HERE/'single_subdivision_370_cycle.json'
    if witness_file.exists():
        assert second == json.loads(witness_file.read_text())
    else:
        witness_file.write_text(json.dumps(second))
    print('370: two verified vertex-disjoint 64-cycles')
    large = WORK/'reviewer'
    cycles = json.loads((large/'f6_8892_higher_cycles.json').read_text())
    edges = {tuple(sorted(map(int,line.split())))
             for line in gzip.decompress((large/'f6_8892.edges.gz').read_bytes()).splitlines()}
    supports = [edge_set(p) for p in cycles.values()]
    assert all(e <= edges for e in supports)
    assert not set.intersection(*supports)
    print('8892: seven verified dyadic cycles, empty edge intersection')
