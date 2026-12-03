"""Search small cubic skeletons for a comparison that excludes a shore menu.

An ordinary, dyadic-free two-pole of spectrum S acts as a physical edge.
A series of k such private copies on one logical edge can contribute kS+h,
0<=h<=k+1, by terminal identifications or unit joins. At most one extra
subdivision in the entire graph is allowed (repair by a two-copy wedge).
No test in this file asserts there exists a two-pole with the given menu.
"""
import argparse
from functools import cache
from itertools import combinations
import os
import subprocess

from small_expander_donors import read_graph


MENU = {4,7,8,9,14}


def cycles(graph, edges):
    index = {e:i for i,e in enumerate(edges)}
    result = []
    for v in range(len(graph)):
        stack = [(v,)]
        while stack:
            path = stack.pop()
            for u in graph[path[-1]]:
                if u == v and len(path)>=3 and path[1]<path[-1]:
                    pairs = zip(path,(*path[1:],v))
                    result.append(tuple(index[tuple(sorted(e))] for e in pairs))
                elif u>v and u not in path:
                    stack.append((*path,u))
    return result


@cache
def reachable(k):
    if not k:
        return {0}
    return {s+t for s in MENU for t in reachable(k-1)}


@cache
def clean(k,h):
    return not any((n:=s+h)>=4 and n&(n-1)==0 for s in reachable(k))


def solve(graph, max_copies):
    edges = [e for e in combinations(range(len(graph)),2) if e[1] in graph[e[0]]]
    circuits = cycles(graph,edges)
    types = [(0,1,0),(0,2,1)]
    for k in range(1,max_copies+1):
        types.extend((k,h,int(h==k+2)) for h in range(k+3))

    @cache
    def possible(k,h,free,extra):
        if not free:
            return clean(k,h)
        return any(e<=extra and possible(k+l,h+t,free-1,extra-e) for l,t,e in types)

    # Finish short, restrictive cycles early. No graph symmetry is assumed.
    placed = []
    for circuit in sorted(circuits,key=len):
        placed.extend(i for i in circuit if i not in placed)
    assert set(placed)==set(range(len(edges)))
    incident = [[j for j,c in enumerate(circuits) if i in c] for i in placed]
    masks = [(0,0,len(c)) for c in circuits]
    def visit(i,extra,history,state):
        if i==len(placed):
            return sorted(zip(placed,history))
        for K,H,E in types:
            if E>extra:
                continue
            new = list(state)
            for j in incident[i]:
                k,h,free = state[j]
                new[j] = k+K,h+H,free-1
                if not possible(*new[j],extra-E):
                    break
            else:
                sol=visit(i+1,extra-E,history+[(K,H,E)],new)
                if sol:
                    return sol
        return None
    result = visit(0,1,[],masks)
    if result:
        weights = {i:t for i,t in result}
        for c in circuits:
            assert clean(sum(weights[i][0] for i in c),sum(weights[i][1] for i in c))
        return list(zip(edges,(w for _,w in result)))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--max-order",type=int,default=10)
    p.add_argument("--copies-per-edge",type=int,default=1)
    args=p.parse_args()
    if os.name=="nt":
        root="/tmp/erdos64-reviewer/tool/usr"
        cli=["wsl.exe","-d","TheoremFactory-Checker","--","env",
             f"LD_LIBRARY_PATH={root}/lib/x86_64-linux-gnu:{root}/lib",root+"/bin/nauty-geng"]
    else:
        cli=[os.environ.get("ERDOS_NAUTY_BIN","nauty-geng")]
    for n in range(4,args.max_order+1,2):
        lines=subprocess.check_output([*cli,"-q","-C","-d3","-D3",str(n)]).splitlines()
        for raw in lines:
            result=solve(read_graph(raw,n),args.copies_per_edge)
            if result:
                print("COMPARISON",n,raw.decode(),result,flush=True)
                return
        print("exhausted biconnected cubic skeletons",n,len(lines),flush=True)


if __name__=="__main__":
    main()
