"""Ten explicit small torsos between two Petersen shores, screened physically."""
from itertools import combinations
from pathlib import Path
import json


def edge(g, u, v):
    assert u != v and v not in g[u]
    g[u].add(v)
    g[v].add(u)


def add_site(g):
    i = len(g)
    g[i] = set()
    return i


def far_shore():
    # Petersen graph in its usual outer pentagon/inner pentagram model.
    g = {i: set() for i in range(10)}
    for i in range(5):
        for a,b in ((i,(i+1)%5),(5+i,5+(i+2)%5),(i,5+i)):
            edge(g,a,b)
    ports = sorted(g[0])
    part = {i-1: {j-1 for j in ns if j} for i,ns in g.items() if i}
    return part,[p-1 for p in ports]


def step(g,ports,kind,payload):
    N = 4 if kind == "K4" else 6
    logical = ([tuple(pair) for pair in combinations(range(4),2)] if N==4
               else [(a,b) for a in range(3) for b in range(3,6)])
    hole = 1 if N==4 else 3
    incidence = {}
    factor = {}
    for v in range(N):
        incidence[v] = sorted(b if a==v else a for a,b in logical if v in (a,b))
        if v==0:
            continue
        if v==hole:
            ends = ports
        elif v==payload:
            ends = [add_site(g) for _ in range(3)]
            for a,b in combinations(ends,2):
                edge(g,a,b)
        else:
            ends = [add_site(g)]*3
        factor[v] = dict(zip(incidence[v],ends))
    for a,b in logical:
        if a:
            edge(g,factor[a][b],factor[b][a])
    return [factor[v][0] for v in incidence[0]]


def physical_spectrum(g):
    found = set()
    def walk(p):
        for w in g[p[-1]]:
            if w==p[0] and len(p)>=3:
                found.add(len(p))
            elif w>p[0] and w not in p:
                walk(p+[w])
    for i in g:
        walk([i])
    return sorted(found)


def path_masks(g,ports):
    masks = []
    for omitted in range(3):
        s,t = [p for i,p in enumerate(ports) if i!=omitted]
        m=0
        if s in g and t in g:
            def visit(u,seen):
                nonlocal m
                if u==t:
                    m |= 1 << (len(seen)-1)
                else:
                    for w in g[u]-seen:
                        visit(w,seen|{w})
            visit(s,{s})
        masks.append(m)
    return masks


def main():
    g,ports = far_shore()
    protected = set(g)
    stages = [("K33",5),("K4",None),("K33",5),("K4",None),("K33",2)]
    expected = [24,98,7384,29538,2030812]
    for idx,(kind,triangle) in enumerate(stages):
        ports = step(g,ports,kind,triangle)
        cut = {i:row-protected for i,row in g.items() if i not in protected}
        assert path_masks(cut,ports) == [expected[idx],0,0]
    n = len(g)
    graph = {i:row.copy() for i,row in g.items()}
    graph.update({i+n:{v+n for v in row} for i,row in g.items()})
    for a,b in zip(ports,(ports[1],ports[0],ports[2])):
        edge(graph,a,n+b)
    assert all(len(row)==3 for row in graph.values())
    for a,b in combinations(graph,2):
        live=set(graph)-{a,b}
        seen={min(live)}
        frontier=seen.copy()
        while frontier:
            frontier=(set.union(*(graph[v] for v in frontier))&live)-seen
            seen.update(frontier)
        assert seen==live
    both = protected | {i+n for i in protected}
    actual = {i:row-both for i,row in graph.items() if i not in both}
    spectrum = physical_spectrum(actual)
    assert not set(spectrum)&{4,8,16,32}
    output = dict(order=len(graph),edges=sorted([u,v] for u,row in graph.items()
                 for v in row if u<v),far_shores_removed=sorted(both),
                 all_cycle_lengths_after_removal=spectrum,
                 adjacent_half_stages=stages, final_socket_permutation=[1,0,2])
    Path(__file__).with_name("ten_atom_tube.json").write_text(json.dumps(output,indent=2)+"\n")
    print("cubic 3-connected host order",len(graph),"two far Petersen shores",len(both))
    print("physical tube order",len(actual),"edges",sum(map(len,actual.values()))//2)
    print("all simple cycle lengths of the physical tube",spectrum)


if __name__=="__main__":
    main()
