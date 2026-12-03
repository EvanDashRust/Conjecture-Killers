"""Exact marked-cycle spectra for a genuine five-hexagon shore, using literal vertex paths."""
from collections import Counter
from pathlib import Path
import json


def hex_shore(cells):
    sides = [[6*i+2*j for j in range(3)] for i in range(cells)]
    exits = [[u+1 for u in group] for group in sides]
    crossing = {(6*i+j,6*i+(j+1)%6) for i in range(cells) for j in range(6)}
    for i in range(cells-1):
        crossing.update(zip(exits[i],sides[i+1]))
    return {tuple(sorted(e)) for e in crossing}, [tuple(sides[0][:2]),tuple(exits[-1][:2])], [sides[0][2],exits[-1][2]]


def all_cycles(n, edges):
    adj=[[] for _ in range(n)]
    for x,y in edges:
        adj[x].append(y)
        adj[y].append(x)
    for start in range(n):
        path=[start]
        def dfs(v,seen):
            for w in adj[v]:
                if w==start:
                    if len(path)>=3 and path[1]<v:
                        yield tuple(path)
                elif w>start and not (seen>>w)&1:
                    path.append(w)
                    yield from dfs(w,seen|(1<<w))
                    path.pop()
        yield from dfs(start,1<<start)


def check(cells):
    crossings,marks,exposed=hex_shore(cells)
    n=6*cells
    all_edges=crossings|set(marks)
    assert len(all_edges)==3*cells*3-1
    counts=[Counter() for _ in range(3)]
    samples={}
    for cycle in all_cycles(n,all_edges):
        es={tuple(sorted(e)) for e in zip(cycle,cycle[1:]+cycle[:1])}
        k=sum(e in es for e in marks)
        counts[k][len(cycle)]+=1
        if k==2 or (len(cycle)&(len(cycle)-1))==0:
            samples.setdefault((k,len(cycle)),cycle)
    assert all(4*cells<=v<=6*cells for v in counts[2])
    return dict(vertices=n,crossing=sorted(crossings),mates=marks,exposed=exposed,
                cycle_counts=counts,examples={str(key):value for key,value in sorted(samples.items())})


if __name__=='__main__':
    out=check(5)
    assert sorted(out['cycle_counts'][2])==list(range(20,31,2))
    Path(__file__).with_name('hex_seam_30.json').write_text(json.dumps(out,indent=1)+'\n')
    print('two-mate cycles',dict(sorted(out['cycle_counts'][2].items())))
    print('crossing dyadic lengths',sorted(k for k in out['cycle_counts'][0] if k&(k-1)==0))
