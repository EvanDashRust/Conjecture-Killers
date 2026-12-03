"""Check the double signed cap by direct ordered paths and augmenting flows."""
from collections import deque
from itertools import product


def graph(edges, order):
    g = [set() for _ in range(order)]
    for u,v in edges:
        g[u].add(v)
        g[v].add(u)
    return g


def edge_list(g):
    return [(u,v) for u,N in enumerate(g) for v in N if u<v]


cap_edges = [
    (0,1),(0,2),(0,3),(1,2),(1,4),(2,5),(3,6),(3,7),(4,8),(4,9),
    (5,10),(5,11),(6,8),(6,10),(7,9),(7,11),(8,12),(9,13),(10,12),
    (11,13),(12,13)
]
cap = graph(cap_edges,14)


def alternating_paths(g,e):
    s,t=e
    A=g[s]-{t}
    B=g[t]-{s}
    assert len(A)==len(B)==2 and A.isdisjoint(B)
    def step(path,count):
        if count==4:
            yield path
            return
        v=path[-1]
        for w in g[v]-set(path)-{s,t}:
            if w in (A if count%2 else B):
                continue
            yield from step(path+(w,),count+int(w in A|B))
    for start in A:
        yield from step((start,),1)


def capacity_flow(g,supply):
    n=len(g)
    source,sink=n,n+1
    C=[{} for _ in range(n+2)]
    for u,v in edge_list(g):
        C[u][v]=C[v][u]=1
    for v,d in supply.items():
        if d>0:
            C[source][v],C[v][source]=d,0
        elif d<0:
            C[v][sink],C[sink][v]=-d,0
    out=0
    while True:
        pred={source:None}
        bfs=deque([source])
        while bfs and sink not in pred:
            v=bfs.popleft()
            for w,room in C[v].items():
                if room>0 and w not in pred:
                    pred[w]=v
                    bfs.append(w)
        if sink not in pred:
            return out
        v=sink
        while v!=source:
            w=pred[v]
            C[w][v]-=1
            C[v][w]+=1
            v=w
        out+=1


def forest(g,sites):
    remaining=set(sites)
    while remaining:
        root=remaining.pop()
        queue=[(root,None)]
        while queue:
            v,prev=queue.pop()
            for w in (g[v]&sites)-{prev}:
                if w not in remaining:
                    return False
                remaining.remove(w)
                queue.append((w,v))
    return True


def check_exterior():
    Q=graph([(0,2),(0,3),(1,4),(1,5),(2,4),(2,6),(3,5),(3,6),
             (4,7),(5,7),(1,7)],8)
    edges=edge_list(Q)
    opt=[len(edges),len(edges)]
    for mask in range(0,1<<8,2):
        phase=(mask>>6)&1
        bad={e for e in edges if not ((mask>>e[0])^(mask>>e[1]))&1}
        opt[phase]=min(opt[phase],len(bad))
        if mask==142:
            assert bad=={(1,7)} and phase==0
            good=set(edges)-bad
            for edge in good:
                blocked=good-{edge}
                h=graph(blocked,8)
                seen={0}
                todo=[0]
                while todo:
                    v=todo.pop()
                    fresh=h[v]-seen
                    seen.update(fresh)
                    todo.extend(fresh)
                assert len(seen)==8
    assert opt==[1,3]
    print("Exterior phase minima:",opt,"; equal phase 142 has bridgeless crossing graph.")


def main():
    cap_paths=list(alternating_paths(cap,(12,13)))
    assert cap_paths and all(0 not in path for path in cap_paths)
    print("Cap alternating paths:",len(cap_paths),"; hub coverage: 0")
    left=[(a-1,b-1) for a,b in cap_edges if a>0]
    core=graph(left+[(a+13,b+13) for a,b in left]+[(i,i+13) for i in range(3)],26)
    e,f=(11,12),(24,25)
    for root,mate in ((e,f),(f,e)):
        paths=list(alternating_paths(core,root))
        assert all(all({a,b}!=set(mate) for a,b in zip(path,path[1:])) for path in paths)
        print("Double-cap alternating paths:",root,len(paths),"; opposite mate coverage: 0")
    marks={(0,1),(13,14)}
    B=graph([p for p in edge_list(core) if p not in {e,f}|marks]
            +[(0,26),(26,1),(13,27),(27,14)],28)
    # Verify actual bipartition and colors of the three mate/demand pairs.
    colors={0:0}
    stack=[0]
    while stack:
        u=stack.pop()
        for v in B[u]:
            if v in colors:
                assert colors[v]!=colors[u]
            else:
                colors[v]=1-colors[u]
                stack.append(v)
    assert len(colors)==28
    x,y=26,27
    assert colors[x]!=colors[y] and colors[e[0]]==colors[e[1]]!=colors[f[0]]==colors[f[1]]
    for a,b,c in product((1,-1),repeat=3):
        supply={e[0]:a,e[1]:-a,f[0]:b,f[1]:-b,x:2*c,y:-2*c}
        assert capacity_flow(B,supply)==4
    print("All eight signed demands route four units.")
    P=graph(edge_list(B)+[e,f],28)
    stable={*e,*f,x,y,7,8,9,10,20,21,22,23}
    assert forest(P,stable)
    print("Physical shore induced on all ports and eight parents is a forest.")
    check_exterior()


if __name__=="__main__":
    main()
