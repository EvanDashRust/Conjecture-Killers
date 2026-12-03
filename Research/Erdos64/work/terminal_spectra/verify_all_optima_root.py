"""Independently read the whole cubic graph, the literal optimum and rooted witness."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from verify_rooted_cubic import minimum_defects

HERE = Path(__file__).resolve().parent


def edge(a,b):
    return min(a,b),max(a,b)


def cycles(edges):
    adj = {}
    for a,b in edges:
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    for start in adj:
        def walk(path,seen):
            for w in adj[path[-1]]:
                if w==start and len(path)>2 and path[1]<path[-1]:
                    yield tuple(path)
                elif w>start and w not in seen:
                    yield from walk(path+[w],seen|{w})
        yield from walk([start],{start})


def cycle_edges(walk):
    return [edge(a,b) for a,b in zip(walk,walk[1:]+walk[:1])]


def dyadic(n):
    return n>=4 and n&(n-1)==0


def main():
    data = json.loads((HERE/"all_optima_root_10960.json").read_text())
    base = json.loads((HERE.parent/"physical_dichotomy"/"completion_results.json").read_text())[-1]["result"]
    col = data["colors"]
    edges = {edge(a,b) for a,b in data["edges"]}
    assert len(col)==10960 and len(edges)==len(data["edges"])==16440
    adj = [set() for _ in col]
    for a,b in edges:
        assert 0<=a<b<len(col)
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(s)==3 for s in adj)
    seen = {0}
    queue = [0]
    for u in queue:
        for w in adj[u]-seen:
            seen.add(w)
            queue.append(w)
    assert len(queue)==len(col)
    assert all(not (adj[a]&adj[b]) for a,b in edges)
    assert all(len(adj[a]&adj[b])==1 for s in adj for a,b in combinations(s,2))
    r = data["blocks"]
    root = tuple(data["root"])
    assert r==4 and root==(0,6) and list(col[:12])==[j%2 for j in range(12)]
    core = {e for e in edges if max(e)<12*r}
    block = {e for e in core if max(e)<12}
    assert block=={(0,6)}|{edge(i,(i+1)%12) for i in range(12)}
    opts = [mask for mask in range(1<<11) if
            sum((mask>>u^mask>>v)&1==0 for u,v in block)<=1]
    assert len(opts)==1 and ((opts[0]>>0^opts[0]>>6)&1)==0
    projected = set()
    for i in range(r):
        projected.update((a+12*i,b+12*i) for a,b in block)
        projected.add(edge(12*i+9,12*((i+1)%r)+3))
    assert projected==core
    block_cycles = Counter(map(len,cycles(block)))
    assert block_cycles=={7:2,12:1}
    crossing_core = {e for e in core if col[e[0]]!=col[e[1]]}
    crossing_spectrum = Counter(map(len,cycles(crossing_core)))
    rooted = Counter()
    for c in cycles(core):
        es = cycle_edges(c)
        if root in es and dyadic(len(c)):
            rooted[len(c),sum(col[u]==col[v] for u,v in es)] += 1
    assert rooted=={(32,4):16} and not any(dyadic(j) for j in crossing_spectrum)

    pole = data["pole"]
    pc = pole["colors"]
    pe = {edge(a,b) for a,b in pole["edges"]}
    assert len(pc)==341 and len(pe)==511 and pole["port"]==4
    assert sum(pc[a]==pc[b] for a,b in pe)==81
    restored = {edge(a,b) for a,b in base["T"]+base["M"]}
    assert minimum_defects(sorted(restored))[0]==10
    x,y = base["M"][0]
    ce = restored-{edge(x,y)}
    base_cross = {e for e in ce if base["color"][e[0]]!=base["color"][e[1]]}
    assert not any(dyadic(len(c)) for c in cycles(base_cross))
    wires = pole["wires"]
    assert [(w[0],w[-1],len(w)) for w in wires]==[(0,1,10),(2,3,10)]
    assert [w[1:-1] for w in wires]==[list(range(5,13)),list(range(13,21))]
    small = {edge(j,(j+1)%5) for j in range(5)}
    for w in wires:
        small.update(edge(a,b) for a,b in zip(w,w[1:]))
    cross_small = {e for e in small if pc[e[0]]!=pc[e[1]]}
    assert Counter(map(len,cycles(cross_small)))=={10:2}
    exact = set(small)
    for i,(lo,u,v) in enumerate(pole["caps"]):
        assert lo==21+40*i and [u,v]==wires[i//4][1+2*(i%4):3+2*(i%4)]
        assert {e for e in ce if pc[lo+e[0]]!=pc[lo+e[1]]}==base_cross
        exact.update((lo+a,lo+b) for a,b in ce)
        exact.update((edge(u,lo+x),edge(v,lo+y)))
        assert (pc[u]!=pc[lo+x])+(pc[v]!=pc[lo+y])==1
    assert len(pole["caps"])==8 and exact==pe
    full = set(core)
    used = set()
    for j,(u,lo) in enumerate(data["attachments"]):
        assert lo==48+341*j and u%12 in {1,2,4,5,7,8,10,11} and 0<=u<48 and u not in used
        used.add(u)
        flip = pc[0]^col[lo]
        assert all(col[lo+a]==b^flip for a,b in enumerate(pc))
        assert col[u]!=col[lo+4]
        full.update((lo+a,lo+b) for a,b in pe)
        full.add(edge(u,lo+4))
    assert len(used)==32 and full==edges
    assert sum(col[a]==col[b] for a,b in edges)==r+81*len(used)==2596
    C = data["rooted_cycle"]
    assert len(C)==len(set(C))==32 and root in cycle_edges(C)
    assert set(cycle_edges(C))<=edges and sum(col[a]==col[b] for a,b in cycle_edges(C))==4
    print("10960 vertices, 16440 edges, connected cubic, girth at least five")
    print("32 single-bridge attachments, each a 341-site one-pole of certified minimum defect 81")
    print("one-pole crossing cycles outside caps: two C10s; the caps are crossing-hard")
    print("global minimum defect 2596; projected crossing spectrum",dict(crossing_spectrum))
    print("all global optima force the identical block mates; rooted dyadic spectrum",dict(rooted))


if __name__=="__main__":
    main()
