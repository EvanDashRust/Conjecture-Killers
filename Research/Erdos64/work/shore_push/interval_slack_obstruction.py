"""Check a physical a=5 family and all retained-subset / join-identification comparisons."""

import argparse
from collections import Counter
import json
from pathlib import Path


def add_site(graph):
    graph.append(set())
    return len(graph)-1


def join(graph,a,b):
    assert a != b and b not in graph[a]
    graph[a].add(b)
    graph[b].add(a)


def terminal_paths(graph,a,b,allowed):
    result = set()
    todo = [(a,{a})]
    while todo:
        v,used = todo.pop()
        if v == b:
            result.add(len(used)-1)
        else:
            for w in (graph[v]&allowed)-used:
                todo.append((w,used|{w}))
    return result


def add_pole(graph,switches):
    start = a = add_site(graph)
    spectrum = {0}
    internal_cycles = []
    for first,second in switches:
        b = add_site(graph)
        sector = {a,b}
        for length in (first,second):
            prev = a
            for _ in range(length-1):
                site = add_site(graph)
                sector.add(site)
                join(graph,prev,site)
                prev = site
            join(graph,prev,b)
        lengths = terminal_paths(graph,a,b,sector)
        assert lengths == {first,second}
        assert sum(len(graph[v]&sector) for v in sector)//2 == len(sector)
        assert all(len(graph[v]&sector)==2 for v in sector)
        internal_cycles.append(len(sector))
        spectrum = {x+y for x in spectrum for y in lengths}
        a=b
    return start,a,{x+1 for x in spectrum},internal_cycles


def sums(left,right):
    return {x+y for x in left for y in right}


def powers(spectrum):
    return sorted(x for x in spectrum if x>=4 and x & (x-1)==0)


def audit(sigma):
    graph,ports,cycles = [],[],[]
    p0,p1 = [(1,2)]*2+[(2,5)], [(1,2)]*3+[(1,4)]
    qswitch = [(sigma+3,sigma+4)]+[(1,2)]*(45-sigma)
    menus={}
    for kind,switches in [("Q",qswitch)]+[("P1",p1)]*sigma+[("P0",p0)]*(16-sigma):
        a,b,charge,inner=add_pole(graph,switches)
        assert len(graph[a])==len(graph[b])==2
        if kind in menus:
            assert charge==menus[kind]
        menus[kind]=charge
        ports.append((a,b))
        cycles.extend(inner)
    assert not powers(cycles)
    for i,(_,end) in enumerate(ports):
        join(graph,end,ports[(i+1)%len(ports)][0])
    degrees = dict(sorted(Counter(map(len,graph)).items()))
    assert degrees.get(2,0)>0
    assert menus["Q"]==set(range(49,96-sigma))
    assert menus["P0"]==set(range(5,11))
    if sigma:
        assert menus["P1"]==set(range(5,12))

    # Ordinary edge caps and identification of the two terminals of a single piece.
    # Each piece has terminal distance >=4, so identification cannot coalesce edges.
    singleton={k:dict(edge=powers(menu),identified=powers({x-1 for x in menu}))
               for k,menu in menus.items()}
    assert all(case["edge"] and case["identified"] for case in singleton.values())

    counts = Counter()
    escapes=[]
    original=None
    for j in range(1,17):
        for e in range(max(0,j-(16-sigma)), min(j,sigma)+1):
            retained={0}
            for i in range(j):
                retained=sums(retained, menus["P1" if i<e else "P0"])
            together=sums(retained,menus["Q"])
            for d in range(j+2):
                actual={length-d for length in together}
                if j==16 and d==0:
                    assert actual==set(range(129,256))
                    assert not powers(actual)
                    original=[min(actual),max(actual)]
                    continue
                counts["with_Q"]+=1
                if d==0:
                    counts["with_Q_without_contraction"]+=1
                if not powers(actual):
                    escapes.append([j,e,d,min(actual),max(actual)])
            # Any ring omitting Q, including a singleton edge cap / identification.
            for d in range(j+1):
                assert powers({length-d for length in retained})
                counts["without_Q"]+=1
    assert original and not any(d==0 for _,_,d,_,_ in escapes)
    if sigma<=3:
        assert not escapes
    return dict(sigma=sigma,order=len(graph),size=sum(map(len,graph))//2,
                degree_counts=degrees,physical_internal_cycle_lengths=sorted(set(cycles)),
                original_winding=original, singleton_caps=singleton,
                proper_cases=dict(counts),dyadic_free_proper_comparisons=escapes)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",type=Path)
    args=parser.parse_args()
    report=[audit(sigma) for sigma in range(8)]
    if args.check:
        assert json.loads(json.dumps(report))==json.loads(args.check.read_text(encoding="utf8"))
        print("Verified eight constructed graphs, all subsets by type, all join counts, "
              "both singleton caps, and all rings omitting Q.")
    else:
        print(json.dumps(report,indent=2))
