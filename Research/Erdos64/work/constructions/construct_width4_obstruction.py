"""Check the cubic width-four sharpness graph by adding its missing port edge."""
from collections import deque
from itertools import combinations
from pathlib import Path
import json
from fold import find_cycles

HERE=Path(__file__).parent
g=[set(row) for row in json.loads((HERE/'two_port_tw3_no16_cubic.json').read_text())]
order=json.loads((HERE/'two_port_tw3_no16_cubic_order.json').read_text())
p,q=[v for v,row in enumerate(g)if len(row)==2]
assert all(len(row)in (2,3)for row in g)
def treewidth_bound(graph,order):
    assert sorted(order)==list(range(len(graph)))
    adj=[set(row) for row in graph]
    live=set(order);maximum=0
    for v in order:
        live.remove(v);neighbors=live&adj[v]
        maximum=max(maximum,len(neighbors))
        for a,b in combinations(neighbors,2):
            adj[a].add(b);adj[b].add(a)
    return maximum
assert treewidth_bound(g,order)==3
dist={p:0};bfs=deque([p])
while bfs:
    v=bfs.popleft()
    for w in g[v]:
        if w not in dist:dist[w]=dist[v]+1;bfs.append(w)
assert dist[q]==16
g[p].add(q);g[q].add(p)
order=[v for v in order if v!=p]+[p]
assert treewidth_bound(g,order)==4
assert all(len(row)==3 and v not in row and all(v in g[w]for w in row) for v,row in enumerate(g))
for length in (4,8,16):
    assert next(find_cycles(g,length,1),None) is None
cycle=next(find_cycles(g,32,1))
print('cubic order',len(g),'ports',p,q,'old distance',dist[q],'width bound 4; C32',cycle)
(HERE/'tw4_avoid16.json').write_text(json.dumps([sorted(row)for row in g]))
(HERE/'tw4_avoid16_order.json').write_text(json.dumps(order))
