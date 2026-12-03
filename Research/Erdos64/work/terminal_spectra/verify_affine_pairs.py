"""Independently classify all four-terminal crossing linkages by binary cycle space."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import ctypes as ct
import json
import os
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
U64 = ct.c_uint64


def values(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def classify(library):
    base = json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    edges = sorted(tuple(sorted(e)) for e in base['T'])
    colors = base['color']
    assert len(colors) == 40 and len(edges) == len(set(edges)) == 50
    adj = [set() for _ in colors]
    incident = [0 for _ in colors]
    for i,(u,v) in enumerate(edges):
        assert u < v and colors[u] != colors[v]
        adj[u].add(v)
        adj[v].add(u)
        incident[u] |= 1 << i
        incident[v] |= 1 << i
    marks = [i for i,s in enumerate(adj) if len(s) == 2]
    assert len(marks) == 20 and all(len(adj[i]) in (2,3) for i in range(40))
    candidates = {(u,v) for u,v in combinations(marks,2)
                  if colors[u] == colors[v] and adj[u].isdisjoint(adj[v])}

    # Each tree path has odd boundary at the root and its endpoint.
    routes = {0:0}
    tree = set()
    while len(routes) != len(colors):
        reach = len(routes)
        for i,(u,v) in enumerate(edges):
            if (u in routes) != (v in routes):
                if v in routes:
                    u,v = v,u
                routes[v] = routes[u] ^ (1 << i)
                tree.add(i)
        assert len(routes) > reach
    space = [0]
    for i,(u,v) in enumerate(edges):
        if i not in tree:
            cycle = routes[u] ^ routes[v] ^ (1 << i)
            space += [s ^ cycle for s in space]
    assert len(set(space)) == len(space) == 2048
    cspace = (U64*len(space))(*space)
    cincident = (U64*40)(*incident)
    cends = (ct.c_int*50)(*(a+b for a,b in edges))
    solver = library.classify
    solver.argtypes = [ct.c_int]*4 + [U64,ct.POINTER(U64),ct.c_int,ct.POINTER(U64),
                                      ct.POINTER(ct.c_int),ct.POINTER(U64)]
    solver.restype = ct.c_int
    dyadic_spectra, counts = Counter(), Counter()
    intersections = {}
    def update(key, lengths):
        counts[key] += 1
        intersections[key] = intersections.get(key,lengths) & lengths

    for a,b,c,d in combinations(marks,4):
        origin = routes[a] ^ routes[b] ^ routes[c] ^ routes[d]
        by_actual_pairing = (U64*3)()
        assert solver(a,b,c,d,origin,cspace,len(space),cincident,cends,by_actual_pairing) == 0
        for k,ears in enumerate([((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]):
            # A single cycle traversing both exterior ears must use one
            # of the *other* two matchings to connect them across this patch.
            internal = by_actual_pairing[(k+1)%3] | by_actual_pairing[(k+2)%3]
            assert internal
            four_colors = sum(colors[u] for u in (a,b,c,d))
            assert all(v%2 == four_colors%2 for v in values(internal))
            ear_groups = sorted(''.join(map(str,sorted((colors[u],colors[v])))) for u,v in ears)
            key = '+'.join(ear_groups)
            update('internal parity '+str(four_colors%2),internal)
            update('ones '+str(four_colors),internal)
            update('ear colors '+key,internal)
            update('odd ears '+str(ear_groups.count('01')),internal)
            if all(e in candidates for e in ears):
                hits = tuple(q for q in (4,8,16,32) if internal >> (q-2) & 1)
                dyadic_spectra[hits] += 1
                update('candidate mate pairs',internal)

    assert sum(counts[k] for k in ('internal parity 0','internal parity 1')) == 14535
    output = dict(candidate_edges=len(candidates),candidate_pairs=sum(dyadic_spectra.values()),
                  candidate_dyadic_spectra={str(k):v for k,v in sorted(dyadic_spectra.items())},
                  intersection_of_internal_lengths={k:dict(cases=counts[k],lengths=values(m))
                      for k,m in sorted(intersections.items())})
    print(json.dumps(output,indent=1),flush=True)
    (HERE/'verify_affine_pairs.json').write_text(json.dumps(output,indent=1)+'\n')
    producer = json.loads((HERE/'universal_pairs.json').read_text())
    assert output['candidate_edges'] == producer['candidate_count']
    assert output['candidate_pairs'] == producer['disjoint']
    assert output['candidate_dyadic_spectra'] == producer['dyadic_spectra']


def main():
    with tempfile.TemporaryDirectory() as temp:
        target = Path(temp)/('check.dll' if os.name == 'nt' else 'check.so')
        if os.name == 'nt':
            root = Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
            cmd = [str(root/'bin/clang.exe'), '-shared', '-fuse-ld=lld', '-B'+str(root/'lib'), '-L'+str(root/'lib')]
        else:
            cmd = [os.environ.get('CC','cc'), '-shared', '-fPIC']
        subprocess.run([*cmd,'-O2',str(HERE/'verify_affine_pairs.c'),'-o',str(target)],check=True)
        lib = ct.CDLL(str(target))
        classify(lib)
        if os.name == 'nt':
            import _ctypes
            _ctypes.FreeLibrary(lib._handle)


if __name__ == '__main__':
    main()
