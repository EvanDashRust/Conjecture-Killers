"""Find and verify a width-three elimination order for the sharpness graph."""
from pathlib import Path
from functools import cache
from itertools import combinations
from fold import find_cycles
import json

HERE=Path(__file__).parent
def solve(g):
    adj=[set(row)for row in g]; live=set(range(len(g)));order=[]
    def search():
        if not live:return True
        choices=[]
        for v in live:
            nbr=adj[v]&live
            if len(nbr)<=3:
                fill=tuple((a,b) for a,b in combinations(nbr,2)if b not in adj[a])
                choices.append((len(fill),len(nbr),v,fill))
        for _,_,v,fill in sorted(choices):
            live.remove(v);order.append(v)
            for a,b in fill:adj[a].add(b);adj[b].add(a)
            if search():return True
            for a,b in fill:adj[a].remove(b);adj[b].remove(a)
            order.pop();live.add(v)
        return False
    assert search()
    return order

if __name__=='__main__':
    adj=[set(row) for row in json.loads((HERE/'tw3_avoid8.json').read_text())]
    assert all(len(row)==3 and v not in row and all(v in adj[w] for w in row)for v,row in enumerate(adj))
    assert all(next(find_cycles(adj,n,1),None) is None for n in (4,8))
    order=solve(adj);assert sorted(order)==list(range(len(adj)))
    live=set(order);g=[set(row)for row in adj]
    for v in order:
        live.remove(v)
        nbr=live&g[v];assert len(nbr)<=3
        for a,b in combinations(nbr,2):g[a].add(b);g[b].add(a)
    print('verified cubic, no C4 or C8, explicit width-three elimination',order)
    (HERE/'tw3_avoid8_order.json').write_text(json.dumps(order))
