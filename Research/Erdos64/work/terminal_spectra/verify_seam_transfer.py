"""Affine cycle-space replay for one-mate paths in the tracker and direct checks of cap repairs."""

from collections import Counter, defaultdict
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
tracker = json.loads((HERE / "six_port_barrier.json").read_text())
claims = json.loads((HERE / "seam_transfer.json").read_text())
caps = json.loads((HERE / "hard_cap_menus.json").read_text())
base = json.loads((HERE.parent / "physical_dichotomy" / "completion_results.json").read_text())[-1]["result"]
adj = defaultdict(list)
endpoints = []
star = defaultdict(int)
piece = {}
lengths = []
mates = {}
for i, e in enumerate(tracker["edges"]):
    u, v = e["ends"]
    endpoints.append((u, v))
    adj[u].append((v, i))
    adj[v].append((u, i))
    star[u] |= 1 << i
    star[v] |= 1 << i
    piece[frozenset((u, v))] = i
    lengths.append(e["length"])
    if e["mate"]:
        mates["1" if u[0] == "X" else "2"] = 1 << i
assert len(adj["X0"]) == len(adj["Y0"]) == 2 and max(map(len, adj.values())) == 3
for key, (target, route) in claims["repairs_with_14"].items():
    assert len(set(route)) == len(route) and (route[0], route[-1]) == ("X0", "Y0")
    edges = [piece[frozenset((u, v))] for u, v in zip(route, route[1:])]
    assert sum(lengths[i] for i in edges) == 240 and target == 240+14+2 == 256
    assert sum(1 << i for i in edges) & (mates["1"] | mates["2"]) == mates[key]

queue = ["X0"]
traces = {"X0": 0}
tree = set()
for u in queue:
    for v, i in adj[u]:
        if v not in traces:
            traces[v] = traces[u] ^ (1 << i)
            tree.add(i)
            queue.append(v)
basis = [traces[u] ^ traces[v] ^ (1 << i) for i, (u, v) in enumerate(endpoints) if i not in tree]
assert len(basis) == 17
mask = traces["Y0"]
counts = Counter()
spectra = defaultdict(set)
by_mask = {m: k for k, m in mates.items()}
for j in range(1 << len(basis)):
    if j:
        mask ^= basis[(j & -j).bit_length()-1]
    key = by_mask.get(mask & (mates["1"] | mates["2"]))
    if key is None:
        continue
    u, used, total = "X0", 0, 0
    while u != "Y0":
        nxt = star[u] & mask & ~used
        assert nxt and (nxt & (nxt-1)) == 0
        i = nxt.bit_length()-1
        used |= nxt
        total += lengths[i]
        a, b = endpoints[i]
        u = a if u == b else b
    if used == mask:
        counts[key] += 1
        spectra[key].add(total)
assert dict(counts) == claims["paths"]
assert {k: sorted(v) for k, v in spectra.items()} == claims["lengths"]

states = [c for c in caps if c["opposite"] == 0]
assert len(states) == 10
for state in states:
    a, b = state["edge"]
    color = state["color"]
    assert (color >> a ^ color >> b) & 1 == 0
    crossing = defaultdict(set)
    for u, v in base["T"] + base["M"]:
        if (color >> u ^ color >> v) & 1:
            crossing[u].add(v)
            crossing[v].add(u)
    def find(u, used):
        if u == b:
            return len(used) == 15
        if len(used) >= 15:
            return False
        return any(find(v, used | {v}) for v in crossing[u] - used)
    assert find(a, {a})

S = {4, 6, 10, 14, 16, 18, 20, 22, 24, 26, 28, 30, 34, 38}
assert all(S <= set(st["lengths"][0]) for st in states)
assert {u+v for u in S for v in S} == set(range(8, 77, 2)) - {70, 74}
assert {192, 240} <= spectra["1"] & spectra["2"]
for L, parts in [(240, [14]), (240, [4]*3), (192, [30,16,4,4,4])]:
    assert set(parts) <= S and L+len(parts)+1+sum(parts) == 256
assert 29*7 >= 192+5
print("full affine supports", 1 << len(basis), "one-mate paths X,Y", counts["1"], counts["2"])
print("distinct physical lengths X,Y", len(spectra["1"]), len(spectra["2"]))
print("two distinct literal 240-edge shore paths verified; crossing 14 confirmed in all", len(states), "cap states")
print("twofold common menu contains every even length 8..68")
print("all odd chain lengths repair both roots: C256 for 1,3,5 caps, interval with L=192 for m>=7")
