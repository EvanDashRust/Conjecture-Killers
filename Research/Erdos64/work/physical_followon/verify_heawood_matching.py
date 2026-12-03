"""Affine cycle-space replay and exact compatible matching sizes in two punctured Fano patches."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
import json

from verify_heawood_weights import fixed0, graph_data, permute


def make_patch(n, kernel, coloring, heavy):
    colors = [(coloring >> x) & 1 for x in range(n)]
    edges = []
    for i,(u,v) in enumerate(kernel):
        length = 2-(colors[u]^colors[v])+2*((heavy>>i)&1)
        for _ in range(length-1):
            z = len(colors)
            colors.append(1-colors[u])
            edges.append((u,z))
            u = z
        assert colors[v] != colors[u]
        edges.append((u,v))
    return colors,edges


def all_even(n,edges):
    """Tree displacement at each vertex and all elements of the ordinary cycle space."""
    root = {0:0}
    used = set()
    while len(root) < n:
        for i,(u,v) in enumerate(edges):
            if (u in root) == (v in root):
                continue
            if u not in root:
                u,v = v,u
            root[v] = root[u] ^ (1<<i)
            used.add(i)
    space = [0]
    for i,(u,v) in enumerate(edges):
        if i not in used:
            generator = root[u]^root[v]^(1<<i)
            space += [e^generator for e in space]
    return root,space


def conflict_graph(n,physical,edges):
    N,m = len(physical),len(edges)
    assert N < 64
    root,space = all_even(N,edges)
    neighbors = [set() for _ in range(N)]
    incidence = [0]*N
    for i,(a,b) in enumerate(edges):
        neighbors[a].add(b)
        neighbors[b].add(a)
        incidence[a] |= 1<<i
        incidence[b] |= 1<<i
    candidates = [(a,b) for a,b in combinations(range(n,N),2)
                  if physical[a] == physical[b] and not neighbors[a]&neighbors[b]]
    incident_mates = {v:0 for v in range(n,N)}
    for i,(a,b) in enumerate(candidates):
        incident_mates[a] |= 1<<i
        incident_mates[b] |= 1<<i
    forbidden = [incident_mates[a]|incident_mates[b] for a,b in candidates]
    # Each circuit using BOTH mates has ordinary-edge set in the affine coset
    # whose origin is the symmetric difference of their two tree routes.
    opposite = [a^b for a,b in edges]
    stops = {4,8,16,32}
    def has_witness(x, witness_space, adj, opposite_ends):
        for base in space:
            crossing = witness_space ^ base
            order = crossing.bit_count()+2
            if order not in stops:
                continue
            mask = crossing | (3<<m)
            # Walk the degree-two component of the first literal mate. Detached
            # cycles, or a separate component containing the other mate, fail.
            current = x
            incoming = 1<<m
            walked = 0
            while True:
                step = adj[current] & mask & ~incoming
                assert step.bit_count() == 1
                current ^= opposite_ends[step.bit_length()-1]
                incoming = step
                walked += 1
                if current == x:
                    break
            if walked == order:
                return True
        return False
    lengths = [root[a]^root[b] for a,b in candidates]
    for i, (a,b) in enumerate(candidates):
        incidence[a] |= 1<<m
        incidence[b] |= 1<<m
        for j in range(i):
            if forbidden[i]>>j & 1:
                continue
            c,d = candidates[j]
            incidence[c] |= 2<<m
            incidence[d] |= 2<<m
            if has_witness(a,lengths[i]^lengths[j],incidence,opposite+[a^b,c^d]):
                forbidden[i] |= 1<<j
                forbidden[j] |= 1<<i
            incidence[c] ^= 2<<m
            incidence[d] ^= 2<<m
        incidence[a] ^= 1<<m
        incidence[b] ^= 1<<m
    return candidates,forbidden,incident_mates


def maximum(candidates,forbidden,incident_mates):
    @cache
    def match(options):
        if options == 0:
            return 0
        # Select one site; either unmatched, or paired by one specific option.
        at = min((v & options for v in incident_mates.values() if v & options),key=int.bit_count)
        best = match(options & ~at)
        while at:
            bit = at & -at
            best = max(best,1+match(options & ~forbidden[bit.bit_length()-1]))
            at ^= bit
        return best
    return match((1<<len(candidates))-1)


def capacity(n, kernel, color, heavy):
    physical,edges = make_patch(n,kernel,color,heavy)
    candidates,forbidden,incident_mates = conflict_graph(n,physical,edges)
    q = maximum(candidates,forbidden,incident_mates)
    compatible = sum(len(candidates)-v.bit_count() for v in forbidden)//2
    return len(physical)-n,len(candidates),compatible,q


def check(name, removed, profiles):
    n = 14-len(removed)
    kernel,sym = graph_data(removed)
    boundary = 3*n-2*len(kernel)
    pool = set(map(tuple,profiles))
    counts = Counter()
    rows = []
    while pool:
        c,h = min(pool)
        orbit = {(fixed0(permute(c,q),(1<<n)-1),permute(h,p)) for q,p in sym}
        assert orbit <= pool
        pool.difference_update(orbit)
        marks,pairs,compat,maximum = capacity(n,kernel,c,h)
        need = (marks-boundary+1)//2
        assert maximum < need
        counts[need-maximum] += len(orbit)
        rows.append(dict(color=c,heavy=h,multiplicity=len(orbit),marks=marks,
                         admissible=pairs,compatible_pairs=compat,need=need,maximum=maximum))
    print(name,len(rows),"orbits,",len(profiles),"profiles, required-minus-maximum:",
          sorted(counts.items()),flush=True)
    return rows


if __name__ == "__main__":
    home = Path(__file__).resolve().parent
    source = json.loads((home/"verify_heawood_weights.json").read_text())
    results = {name:check(name,removed,source[name]["profiles"])
               for name,removed in [("delete_0",(0,)),("delete_0_7",(0,7))]}
    (home/"verify_heawood_matching.json").write_text(json.dumps(results,indent=1)+"\n")
    # An optional independent-output cross-check, after all exact maxima are computed.
    for name,stem in [("delete_0","0"),("delete_0_7","0_7")]:
        old = json.loads((home/f"heawood_mates_{stem}.json").read_text())
        def fingerprint(r):
            return tuple(r[k] for k in ("color","heavy","marks","admissible","compatible_pairs","need","multiplicity"))
        assert sorted(map(fingerprint,old)) == sorted(map(fingerprint,results[name]))
    print("Producer's individual compatibility pair counts also agree on every representative.")
