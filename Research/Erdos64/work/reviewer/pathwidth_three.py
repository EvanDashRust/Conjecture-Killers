"""Exact automaton for simple cubic graphs of pathwidth at most three."""
import argparse
from collections import deque
from functools import cache
from itertools import combinations, permutations

PAIRS = ((0, 1), (0, 2), (1, 2))
OLD = {0,1,2}
PERMS = []
for order in permutations(range(3)):
    indices = tuple(PAIRS.index(tuple(sorted((order[a],order[b])))) for a,b in PAIRS)
    PERMS.append((order, tuple(2*i+j for i in indices for j in (0,1))))


def canon(degrees, paths):
    return min(tuple(degrees[i] for i in p)+tuple(paths[i] for i in q) for p,q in PERMS)


def formulas(vertices, edges, forgotten):
    """Term (-1,k) means a route of k new edges. Term (s,k) adds k to one old route."""
    active = [v for v in vertices if v!=forgotten]
    neighbors = {v:set() for v in vertices}
    for a,b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    cycles = set()
    answers = [set() for _ in range(6)]
    allowed_starts = active if forgotten is not None else []
    def past(i, used, at, s, k):
        if at!=i and i in neighbors[at] and (s>=0 or k>=2):
            cycles.add((s, k+1))
        if i in allowed_starts and at in active and at!=i and i<at:
            a,b = active.index(i),active.index(at)
            hits_third = bool((used-{i,at}) & set(active))
            answers[2*PAIRS.index((a,b))+hits_third].add((s,k))
        for v in neighbors[at]-used:
            past(i,used|{v},v,s,k+1)
        if at in OLD and s<0:
            for v in OLD-used:
                a,b=sorted((at,v))
                third=(OLD-{a,b}).pop()
                for mark in (0,1):
                    if mark and third in used:
                        continue
                    past(i,used|{v}|({third} if mark else set()),v,2*PAIRS.index((a,b))+mark,k)
    for start in vertices:
        past(start,{start},start,-1,0)
    return sorted(cycles), tuple(tuple(sorted(terms)) for terms in answers)


@cache
def transition_data(degrees):
    out=[]
    d=(*degrees,0)
    for u in range(4):
        available=[v for v in range(4) if v!=u and d[v]<3]
        for targets in combinations(available,3-d[u]):
            edge=tuple((u,v) for v in targets)
            nxt=tuple(d[v]+(v in targets) for v in range(4) if v!=u)
            rule=compiled(edge,u,False)
            out.append((nxt,rule,(u,targets)))
    return out


@cache
def terminal_data(degrees):
    out=[]
    for count in range(4):
        for edges in combinations(PAIRS,count):
            if all(d+sum(v in edge for edge in edges)==3 for v,d in enumerate(degrees)):
                out.append((compiled(edges,None,True)[0],edges))
    return out


@cache
def compiled(edges, u, terminal):
    return formulas(list(range(3 if terminal else 4)),edges,u)


def run(targets, budget):
    maximum=max(targets)
    relevant=(1<<(maximum+1))-1
    forbidden=sum(1<<s for s in targets)
    # Canonical labeling only quotients the active names, never partial graph histories.
    start=(0,)*9
    depth={start:3}
    queue=deque([start])
    while queue:
        state=queue.popleft()
        degrees=state[:3]
        values=(*state[3:],1)
        def closes(terms):
            return any((values[s]<<k)&forbidden for s,k in terms)
        for cycle, edges in terminal_data(degrees):
            if not closes(cycle):
                return {'outcome':'terminal','order':depth[state],'states':len(depth)}
        for deg,(cycles,answers),move in transition_data(degrees):
            if closes(cycles):
                continue
            masks=[]
            for terms in answers:
                mask=0
                for s,k in terms:
                    mask|=values[s]<<k
                masks.append(mask & relevant)
            nxt=canon(deg,masks)
            if nxt not in depth:
                depth[nxt]=depth[state]+1
                queue.append(nxt)
        if len(depth)>budget:
            return {'outcome':'budget','states':len(depth),'order':depth[state]}
    return {'outcome':'exhausted','states':len(depth),'maximum_first_reach_order':max(depth.values())}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('lengths',nargs='+',type=int)
    parser.add_argument('--budget',type=int,default=2000000)
    args=parser.parse_args()
    print(args.lengths,run(args.lengths,args.budget),flush=True)
