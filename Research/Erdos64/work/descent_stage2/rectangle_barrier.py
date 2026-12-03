"""Exact first two members of the marked-triangle maximum-cut obstruction.

Base K4 has a cyclic order 0,1,2,3. Match 0->2 and 1->3. Compare it with its
maximal elementary-2 homology cover, using the three nontree edges as voltages.
Only the tiny K4 expansion enumerates all cell subsets. Larger instances use
the projection-to-a-forest certificate. See PROOFS.md for the all-orders result.
"""
from collections import Counter, deque
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def base(level):
    arcs=[(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)]
    if level==0:return 4,arcs
    lifted=[]
    for i,(u,v) in enumerate(arcs):
        val=0 if i<3 else 1<<(i-3)
        lifted.extend((8*u+s,8*v+(s^val)) for s in range(8))
    return 32,lifted


def expansion(n, arcs):
    ports=[[] for _ in range(n)];color={};adj=[set() for _ in range(3*n)]
    index={}
    for k,(u,v) in enumerate(arcs):
        a,b=2*k,2*k+1
        ports[u].append(a);ports[v].append(b);color[a]=0;color[b]=1
        adj[a].add(b);adj[b].add(a);index[u,v]=a;index[v,u]=b
    cells=[];allowed=[]
    for ps in ports:
        groups=[[x for x in ps if color[x]==i] for i in (0,1)]
        assert sorted(map(len,groups))==[1,2]
        cells.extend(groups)
        for x in ps:adj[x].update(set(ps)-{x})
    for u,v in arcs:
        if all(sum(color[x]==color[index[a,b]] for x in ports[a])==2 for a,b in ((u,v),(v,u))):
            allowed.append((u,v))
    return adj,color,cells,ports,index,allowed


def forest(n,edges):
    graph=[set() for _ in range(n)]
    for a,b in edges:graph[a].add(b);graph[b].add(a)
    seen=set(); sizes=[]
    for start in range(n):
        if start in seen:continue
        reach={start};q=[start]
        while q:
            for w in graph[q.pop()]-reach:reach.add(w);q.append(w)
        assert sum(len(graph[v]) for v in reach)==2*(len(reach)-1)
        seen|=reach;sizes.append(len(reach))
    return sorted(sizes)


def trace_all(adj,color,cells):
    outcomes=Counter()
    for mask in range(1<<len(cells)):
        selected={v for i,c in enumerate(cells) if mask>>i&1 for v in c}
        sub={v:{w for w in adj[v]&selected if color[v]!=color[w]} for v in selected}
        for c in cells:
            if len(c)==2 and c[0] in sub:
                u,v=c
                if len(sub[u])%2 and len(sub[v])%2:sub[u].add(v);sub[v].add(u)
        if any(len(s)%2 for s in sub.values()):continue
        seen=set();lengths=[]
        for v,s in sub.items():
            if not s or v in seen:continue
            reach={v};todo=[v]
            while todo:
                for w in sub[todo.pop()]-reach:reach.add(w);todo.append(w)
            assert all(len(sub[w])==2 for w in reach)
            seen|=reach;lengths.append(len(reach))
        assert all(l==3 for l in lengths)
        outcomes[tuple(sorted(lengths))]+=1
    return outcomes


def shortest(graph):
    g=len(graph)+1
    for a,row in enumerate(graph):
        for b in row:
            if b<a:continue
            q=deque([a]);dist={a:0}
            while q:
                v=q.popleft()
                if v==b: g=min(g,dist[b]+1);break
                for u in graph[v]:
                    if (v==a and u==b) or u in dist:continue
                    dist[u]=dist[v]+1;q.append(u)
    return g


def demo(level):
    n,arcs=base(level);adj,c,cells,ports,index,allowed=expansion(n,arcs)
    base_adj=[set() for _ in range(n)]
    for u,v in arcs:base_adj[u].add(v);base_adj[v].add(u)
    mono=sum(c[u]==c[v] for u,ns in enumerate(adj) for v in ns if v>u)
    assert mono==n and all(len(ns)==3 for ns in adj)
    pieces=forest(n,allowed)
    assert all(z<=4 for z in pieces)
    if level==0:
        outcomes=trace_all(adj,c,cells)
        print('all 256 K4 cell subsets, even outcomes by component lengths',dict(outcomes))
        cycle=[0,1,2,3];extra=0
    else:
        # The base triangle 0,1,2 has voltage 2; two laps give a C6.
        cycle=[0,8,16,2,10,18];extra=4
    phys=[]
    for i,v in enumerate(cycle):
        a=index[v,cycle[i-1]];b=index[v,cycle[(i+1)%len(cycle)]]
        phys.append(a)
        if i<extra:phys.append(next(x for x in ports[v] if x not in (a,b)))
        phys.append(b)
    assert len(set(phys))==len(phys) and all(v in adj[u] for u,v in zip(phys,phys[1:]+phys[:1]))
    print(f'base order={n}, base girth={shortest(base_adj)}, physical order={3*n}, optimal monochromatic={mono}, forest component sizes={dict(Counter(pieces))}, simple C{len(phys)}={phys}')
    return {'level':level,'base_arcs':arcs,'physical_edges':[(u,v) for u,ns in enumerate(adj) for v in sorted(ns) if u<v],
            'color':[c[v] for v in range(3*n)],'allowed_external_edges':allowed,'physical_cycle':phys}


if __name__=='__main__':
    (HERE/'rectangle_examples.json').write_text(json.dumps([demo(0),demo(1)],indent=1)+'\n')
