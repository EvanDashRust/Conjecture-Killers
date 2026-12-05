"""Direct simple-cycle search in three consecutive admissible physical 12-rims."""

from collections import Counter
from itertools import permutations, product

from twelve_rim_edges_independent import (STATES, representatives,
                                          survives_physical_cuts)
from six_rim_transition_control import adjacency, cycles_of_length


def edge(a,b):
    return tuple(sorted((a,b)))


def physical_arcs(positions, selected):
    order = sorted(selected, key=positions.__getitem__)
    for shift in (0,1):
        pairs, cost = [], 0
        for i in range(shift, len(order)+shift, 2):
            a,b = order[i%len(order)], order[(i+1)%len(order)]
            pairs.append(edge(a,b))
            cost += (positions[b]-positions[a]) % 12
        yield tuple(sorted(pairs)),cost


def leaf(positions):
    spectrum = [set() for _ in STATES]
    for selected in [*STATES[:6], ((0,1,2,3),)]:
        for matching, length in physical_arcs(positions, selected[0]):
            spectrum[STATES.index(matching)].add(length + len(selected[0]))
    return tuple(tuple(sorted(s)) for s in spectrum)


def one_cycle(a,b):
    # b is the matching produced by central physical rim arcs; a comes from
    # outside physical leaf paths. Parallel matching pairs give genuine cycles.
    adj = {u:[] for pair in a for u in pair}
    for u,v in (*a,*b):
        adj[u].append(v)
        adj[v].append(u)
    assert all(len(nb)==2 for nb in adj.values())
    seen={next(iter(adj))}
    queue=list(seen)
    while queue:
        for n in adj[queue.pop()]:
            if n not in seen:
                seen.add(n)
                queue.append(n)
    return len(seen)==len(adj)


def clauses(left, right):
    positions = left+right
    clauses = []
    for i, j in product(range(-1,9), repeat=2):
        if i == j == -1:
            continue
        outside = (() if i<0 else STATES[i]) + (() if j<0 else
                  tuple((a+4,b+4) for a,b in STATES[j]))
        selected=[u for pair in outside for u in pair]
        for matching,cost in physical_arcs(positions, selected):
            if one_cycle(outside,matching):
                clauses.append((i,j,cost))
    return clauses


def bitmask(costs):
    return sum(1 << i for i in set(costs) if i >= 0)


def main():
    diagrams = []
    for w,_ in representatives():
        groups=[[i for i,c in enumerate(w) if c==letter] for letter in 'PXY']
        # P plays the unused third direction. Between the two chain sides
        # there is no distinguished left end, so swapping children is safe.
        diagrams.append((groups[1],groups[2],survives_physical_cuts(w)))
    end_shapes={leaf((0,)+p):(0,)+p for p in permutations(range(1,12),3)}
    ends=sorted(end_shapes)
    codes={s:tuple(bitmask(options) for options in s) for s in ends}
    powers=(4,8,16,32)
    count=Counter()
    survivors=[]
    for left,right,admissible in diagrams:
        allclauses=clauses(left,right)
        masks=[[0]*9 for _ in range(2)]
        double=[]
        for i,j,c in allclauses:
            if j<0:
                masks[0][i] |= bitmask(d-c for d in powers)
            elif i<0:
                masks[1][j] |= bitmask(d-c for d in powers)
            else:
                double.append((i,j,c))
        options=[[s for s in ends if not any(a & b for a,b in zip(codes[s],m))]
                 for m in masks]
        count['survive each two-rim test'] += len(options[0])*len(options[1])
        if admissible:
            count['admissible through both two-rim tests'] += len(options[0])*len(options[1])
        for a in options[0]:
            deny=[0]*9
            for i,j,c in double:
                deny[j] |= bitmask(d-c-l for l in a[i] for d in powers)
            for b in options[1]:
                if not any(x & y for x,y in zip(codes[b],deny)):
                    count['survive three rims'] += 1
                    assert not admissible
                    survivors.append((left,right,end_shapes[a],end_shapes[b]))
    print('distinct upright leaf cost signatures',len(ends))
    print(dict(count))
    print('unrestricted survivors', sorted(survivors))
    assert sum(leaf((0,)+p)==leaf((0,6,9,3)) for p in permutations(range(1,12),3))==2
    assert sorted(survivors)==[
        ([3,5,9,11],[4,6,8,10],(0,6,9,3),(0,6,8,10)),
        ([3,5,9,11],[4,6,8,10],(0,6,9,3),(0,10,8,2))]
    # A middle can never present the equal-gap-four-set at its inner seam.
    # Thus adjacent surviving triples have to meet through the second color
    # (cyclic gaps 2,2,2,6) on both sides. Try all its socket bijections.
    u=(3,5,9,11); v=(4,6,8,10); cap=(0,6,9,3)
    shortest=Counter()
    for perm in permutations(v):
        es={edge((j,i),(j,(i+1)%12)) for j in range(4) for i in range(12)}
        for i in range(4):
            es.add(edge((0,cap[i]),(1,u[i])))
            es.add(edge((1,v[i]),(2,perm[i])))
            es.add(edge((2,u[i]),(3,cap[i])))
        graph=adjacency(es)
        for length in (4,8,16,32):
            cycle=next(cycles_of_length(graph,length),None)
            if cycle:
                assert len(set(cycle))==length
                shortest[length]+=1
                break
        else:
            raise AssertionError(('four-rim survivor',perm))
    print('least dyadic in 24 potential four-rim joins',dict(sorted(shortest.items())))
    left=(2,3,5,7); right=(6,8,10,11); end=(0,10,4,6)
    word=''.join('X' if k in left else 'Y' if k in right else 'P' for k in range(12))
    assert survives_physical_cuts(word)
    es={edge((j,i),(j,(i+1)%12)) for j in range(3) for i in range(12)}
    for i in range(4):
        es.add(edge((0,end[i]),(1,left[i])))
        es.add(edge((1,right[i]),(2,end[i])))
    graph=adjacency(es)
    assert all(next(cycles_of_length(graph,k),None) is None for k in (4,8,16))
    cycle=next(cycles_of_length(graph,32))
    print('sharp admissible example C32', ' '.join(f'{j}.{i}' for j,i in cycle))


if __name__ == '__main__':
    main()
