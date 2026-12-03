"""Test a same-scale two-mate repair on the modular two-link obstruction."""
from itertools import combinations


def rectangle(modulus, slope, z, dx, dy):
    # Labels 1,...,M-1; zero is bypassed by each physical mate.
    inverse = pow(slope, -1, modulus)
    w = (z + inverse * dy) % modulus
    xstarts = [z, w]
    ystarts = [(slope * z) % modulus, (slope * (z+dx)) % modulus]
    if any(i == 0 or i + d >= modulus
           for starts, d in ((xstarts, dx), (ystarts, dy)) for i in starts):
        return None
    xgaps = [(i, i+dx) for i in xstarts]
    ygaps = [(i, i+dy) for i in ystarts]
    if any(a <= d and c <= b for (a,b),(c,d) in
           (tuple(xgaps),tuple(ygaps))):
        return None
    return (xgaps, ygaps)


def reduced_components(modulus, slope, rectangles):
    # At each rail delete the interiors of its gaps. Consecutive gaps
    # are joined by the retained arc, wrapping through the actual mate.
    adj = {}
    def edge(a,b):
        adj.setdefault(a,[]).append(b)
        adj.setdefault(b,[]).append(a)
    for rail in (0,1):
        gaps = sorted(g for r in rectangles for g in r[rail])
        if any(g[1]>=h[0] for g,h in zip(gaps,gaps[1:])):
            return None
        for j,(_,u) in enumerate(gaps):
            edge((rail,u),(rail,gaps[(j+1)%len(gaps)][0]))
    for r in rectangles:
        for g in r[0]:
            for x in g:
                edge((0,x),(1,slope*x % modulus))
    assert all(len(ns)==2 for ns in adj.values())
    unseen=set(adj)
    count=0
    while unseen:
        count+=1
        stack=[unseen.pop()]
        while stack:
            for w in adj[stack.pop()]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
    return count


def physical_cycle(modulus, slope, rectangles):
    n=modulus-1
    adj=[set() for _ in range(2*n)]
    def edge(a,b):
        adj[a].add(b)
        adj[b].add(a)
    for side in (0,n):
        for j in range(n):
            edge(side+j,side+(j+1)%n)
    for r in rectangles:
        for rail in (0,1):
            for a,b in r[rail]:
                for j in range(a-1,b-1):
                    u,v=rail*n+j,rail*n+j+1
                    adj[u].remove(v)
                    adj[v].remove(u)
        for a,b in r[0]:
            for x in (a,b):
                edge(x-1,n+(slope*x%modulus)-1)
    used=[i for i,ns in enumerate(adj) if ns]
    assert all(len(adj[i])==2 for i in used)
    start=used[0]
    path=[start]
    prev,cur=-1,start
    while True:
        nxt=min(adj[cur]-{prev})
        if nxt==start:
            break
        path.append(nxt)
        prev,cur=cur,nxt
    assert len(set(path))==len(path)==len(used)
    for u,v in ((0,n-1),(n,2*n-1)):
        assert v in adj[u]  # both distinguished physical mates
    return path


def search(modulus,slope):
    for shape in ((1,2),(2,1)):
        first=rectangle(modulus,slope,1,*shape)
        if first is None:
            continue
        zero=[r for z in range(1,modulus)
              if (r:=rectangle(modulus,slope,z,1,1)) is not None]
        for k in (1,2):
            for more in combinations(zero,k):
                batch=[first,*more]
                if reduced_components(modulus,slope,batch)==1:
                    path=physical_cycle(modulus,slope,batch)
                    assert len(path)==2*modulus-4
                    return batch,path
    return None


if __name__=='__main__':
    import json
    from pathlib import Path
    result=search(1026,379)
    if result:
        batch,path=result
        dest=Path(__file__).with_name('matched_rectangle_exchange.json')
        dest.write_text(json.dumps(dict(modulus=1026,slope=379,rectangles=batch,
                                        cycle=path),separators=(',',':'))+'\n')
        print('rectangles',batch,'cycle length',len(path))
    else:
        print('No certificate in the specified rectangle choices.')
