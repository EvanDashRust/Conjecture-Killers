"""Independent crossing-only enumeration for the Heawood graph and one deleted point.

Use point automorphisms of the Fano plane, the binary cycle space, and disjoint
packings of heavy components. No producer modules or numerical packages.
"""
from itertools import combinations, permutations
from pathlib import Path
import json


LINES = tuple(frozenset((s,(s+1)%7,(s+3)%7)) for s in range(7))


def graph_data(removed):
    labels = [v for v in range(14) if v not in removed]
    ix = {v:i for i,v in enumerate(labels)}
    edges = sorted((ix[x],ix[7+j]) for j,line in enumerate(LINES) if 7+j in ix
                   for x in line if x in ix)
    edge_index = {e:i for i,e in enumerate(edges)}
    sym = []
    for p in permutations(range(7)):
        lines = [frozenset(p[x] for x in line) for line in LINES]
        if set(lines) != set(LINES):
            continue
        mapping = list(p)+[7+LINES.index(line) for line in lines]
        if {mapping[v] for v in removed} != set(removed):
            continue
        q = tuple(ix[mapping[x]] for x in labels)
        ep = tuple(edge_index[q[a],q[b]] for a,b in edges)
        sym.append((q,ep))
    return edges,sym


def cycle_space(n,edges):
    routes = {0:0}
    tree_edges = set()
    while len(routes) < n:
        for i,(a,b) in enumerate(edges):
            if (a in routes) != (b in routes):
                if a not in routes:
                    a,b = b,a
                routes[b] = routes[a] ^ (1<<i)
                tree_edges.add(i)
    space = [0]
    for i,(a,b) in enumerate(edges):
        if i not in tree_edges:
            fundamental = routes[a] ^ routes[b] ^ (1<<i)
            space += [c^fundamental for c in space]
    simple = []
    for candidate in space[1:]:
        adj = {}
        for i,(a,b) in enumerate(edges):
            if candidate>>i & 1:
                adj.setdefault(a,[]).append(b)
                adj.setdefault(b,[]).append(a)
        assert all(len(ws)==2 for ws in adj.values())
        r = next(iter(adj))
        prev,cur = r,adj[r][0]
        size = 1
        while cur!=r:
            a,b = adj[cur]
            prev,cur = cur,b if a==prev else a
            size += 1
        if size == len(adj):
            simple.append(candidate)
    return sorted(simple,key=int.bit_count)


def fixed0(color, full):
    return color ^ full if color&1 else color


def permute(value,mapping):
    return sum(1<<w for v,w in enumerate(mapping) if value>>v & 1)


def pack(allowed,n,edges):
    # The admissible heavy subgraphs are disjoint unions of single edges
    # and two-edge paths. Generate each by inspecting its first free vertex.
    atoms = [(1 << i, (1 << v) | (1 << w)) for i,(v,w) in enumerate(edges) if allowed>>i & 1]
    options = list(atoms)
    for (e,a),(f,b) in combinations(atoms,2):
        if a&b:
            options.append((e|f,a|b))
    at = [[(e,vs) for e,vs in options if vs>>v&1] for v in range(n)]
    def visit(free, used):
        if not free:
            yield used
            return
        bit = free & -free
        yield from visit(free^bit,used)
        for e,vs in at[bit.bit_length()-1]:
            if vs&free == vs:
                yield from visit(free^vs,used|e)
    yield from visit((1<<n)-1,0)


def solve(removed, use_global=True):
    n = 14-len(removed)
    edges,sym = graph_data(removed)
    full = (1<<n)-1
    circuits = cycle_space(n,edges)
    stars = [sum(1<<i for i,e in enumerate(edges) if v in e) for v in range(n)]
    unseen = set(range(0,1<<n,2))
    profiles = set()
    prefix,structural,avoiding,orbits = 0,0,0,0
    while unseen:
        color = min(unseen)
        images = [(fixed0(permute(color,q),full),ep) for q,ep in sym]
        orbit = {k for k,p in images}
        assert orbit <= unseen
        unseen.difference_update(orbit)
        orbits += 1
        odd = sum(1<<i for i,(a,b) in enumerate(edges) if ((color>>a)^(color>>b))&1)
        allowed = odd
        for star in stars:
            if star.bit_count()==3 and (star&odd).bit_count()==1:
                allowed &= ~star
        prefix += len(orbit) << allowed.bit_count()
        # Precompute forbidden heavy-edge counts on each base circuit.
        tests = []
        for c in circuits:
            base = 2*c.bit_count()-(c&odd).bit_count()
            assert base%2 == 0
            increments = c&allowed
            counts = [(power-base)//2 for power in (4,8,16,32)
                      if base <= power <= base+2*increments.bit_count()]
            if counts:
                tests.append((increments,counts))
        for heavy in pack(allowed,n,edges):
            if not removed and use_global and 2*heavy.bit_count() >= odd.bit_count():
                continue
            structural += len(orbit)
            if any((heavy&mask).bit_count() in counts for mask,counts in tests):
                continue
            avoiding += len(orbit)
            profiles.update((c,permute(heavy,ep)) for c,ep in images)
    assert len(profiles) == avoiding
    print(f"n={n} group={len(sym)} color_orbits={orbits} circuits={len(circuits)} "
          f"after_322={prefix} after_structure={structural} crossing_free={avoiding}",flush=True)
    return {"cut_orbits":orbits,"counts":[prefix,structural,avoiding],"profiles":sorted(profiles)}


if __name__ == "__main__":
    cases = [("Heawood",()),("delete_0",(0,)),("delete_0_7",(0,7)),("delete_0_1",(0,1))]
    out = {name:solve(removed) for name,removed in cases}
    out["Heawood_without_global"] = solve((),use_global=False)
    target = Path(__file__).parent / "verify_heawood_weights.json"
    target.write_text(json.dumps(out,separators=(",",":"))+"\n")
    # The run above is independent. Compare outputs only after it completes.
    old = json.loads(target.with_name("heawood_patch.json").read_text())
    for key,name in [("[]","Heawood"),("[0]","delete_0"),("[0, 7]","delete_0_7"),("[0, 1]","delete_0_1")]:
        assert old[key]["counts"] == out[name]["counts"]
        assert set(map(tuple,old[key]["sample"])) == set(out[name]["profiles"])
    print("Original counts and every stored sample agree.")
