"""Check each physical socket slide in a failed length-two gate comparison."""
from itertools import permutations
from pathlib import Path
import json
from tracker_completion_geometry import repaired_edges


def graph(ys, long):
    def rename(v):
        for i in range(3):
            if i != long and v in (f'X{i}', 'Y'+str(ys[i])):
                return 'H'+str(i)
        return v
    edges = [(rename(a),rename(b),e['length']) for e in repaired_edges()
             if not e['mate'] for a,b in [e['ends']]]
    return edges + [('W',f'X{long}',1), ('W','Y'+str(ys[long]),1)]


def slide_witness(edges, donor, index):
    a,b,length = edges[index]
    end = a if b == donor else b
    assert a == donor or b == donor
    names = sorted({v for a,b,w in edges for v in (a,b)})
    number = {v:i for i,v in enumerate(names)}
    adj = [[] for v in names]
    for j,(a,b,d) in enumerate(edges):
        if j != index:
            a,b = number[a],number[b]
            adj[a].append((b,d,j))
            adj[b].append((a,d,j))
    source, target = number['W'],number[end]
    best = sum(d for a,b,d in edges) + 1
    physical = None
    path = []
    def search(v,visited,total):
        nonlocal best,physical
        if v == target:
            if total >= 4 and total & (total-1) == 0:
                best,physical = total, [index]+path.copy()
            return
        for u,d,j in adj[v]:
            if not visited & (1 << u) and total+d < best:
                path.append(j)
                search(u,visited | (1 << u),total+d)
                path.pop()
    search(source,1 << source,length)
    return None if physical is None else dict(power=best,cycle=physical)


if __name__ == '__main__':
    records = []
    for ys in permutations(range(3)):
        long = 1
        edges = graph(ys,long)
        for donor in ('H0','H2'):
            options = [i for i,(a,b,d) in enumerate(edges) if donor in (a,b)]
            assert len(options) == 4
            for i in options:
                witness = slide_witness(edges,donor,i)
                records.append(dict(y_permutation=ys, long=long, donor=donor,
                                    edge=i, witness=witness))
            print(ys,donor,[r['witness']['power'] if r['witness'] else None
                            for r in records[-4:]],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(records,indent=1))
