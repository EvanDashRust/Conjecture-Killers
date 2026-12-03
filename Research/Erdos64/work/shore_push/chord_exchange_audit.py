"""Independent cycle-space check of the aligned six-contact theta obstruction."""
from collections import defaultdict
from itertools import combinations_with_replacement


def menus():
    # pL,pw,p0,p1,p2,pR and qL,qw,q0,q1,q2,qR.
    upper = list(range(6))
    lower = list(range(6, 12))
    u, v = 18, 19
    arms = [[u, 12, 13, 14, v], [u, 15, 16, 17, v]]
    edges = [(u, v), (0, 6), (5, 11)]  # chord, left mate, right mate
    for rail in [upper, lower, *arms]:
        edges.extend(zip(rail, rail[1:]))
    edges.extend([(1, 7), *zip(upper[2:5], arms[0][1:-1]),
                          *zip(lower[2:5], arms[1][1:-1])])
    tree = defaultdict(list)
    generators = []
    for i, (a, b) in enumerate(edges):
        todo = [(a, -1, 0)]
        while todo:
            vertex, parent, path = todo.pop()
            if vertex == b:
                generators.append(path | (1 << i))
                break
            for w, label in tree[vertex]:
                if w != parent:
                    todo.append((w, vertex, path | (1 << label)))
        else:
            tree[a].append((b, i))
            tree[b].append((a, i))
    space = [0]
    for generator in generators:
        space += [generator ^ old for old in space]
    codes = []
    cycles = []
    for mask in space[1:]:
        chosen = [i for i in range(len(edges)) if (mask >> i) & 1]
        adj = defaultdict(list)
        for i in chosen:
            a, b = edges[i]
            adj[a].append(b)
            adj[b].append(a)
        assert all(len(neighbors) == 2 for neighbors in adj.values())
        seen = set()
        todo = [next(iter(adj))]
        while todo:
            w = todo.pop()
            if w not in seen:
                seen.add(w)
                todo.extend(adj[w])
        if len(seen) != len(adj):
            continue
        cycles.append(chosen)
        if mask & 6 == 6:
            codes.append((sum(5**i for i in chosen if i > 2), mask & 1))
    return codes, cycles, edges


def exchange(codes, k):
    groups = defaultdict(set)
    for choice in combinations_with_replacement(codes, k):
        count = sum(u for _, u in choice)
        groups[count].add(sum(x for x, _ in choice))
    return any(groups[c] & groups[c + 2] for c in range(k - 1))


if __name__ == '__main__':
    codes, cycles, edges = menus()
    print('simple cycles', len(cycles), 'two-mate cycles', len(codes))
    for k in (1, 2, 3, 4):
        print('copies', k, 'exact chord-only increment 2', exchange(codes, k))
    # A literal subdivision represented by its edge lengths. Assign colors
    # zero everywhere except at both right mate ends and at chord end v.
    colors = {5, 11, 19}
    length = [1, 1, 1]
    for i, (a, b) in enumerate(edges[3:]):
        length.append(3 * 16**(i + 1) + int((a in colors) != (b in colors)))
    assert all((L & 1) == ((a in colors) != (b in colors))
               for (a,b),L in zip(edges,length) if (a,b) not in edges[1:3])
    totals = set()
    for c in cycles:
        total = sum(length[i] for i in c)
        assert total & (total - 1)
        if 1 in c and 2 in c:
            totals.add(total - 2)
    for k in (1, 2, 3, 4):
        summed = {sum(choice) for choice in combinations_with_replacement(totals, k)}
        assert any(x+2 in summed for x in summed) == (k == 4)
    print('physical subdivision order', 20 + sum(x-1 for x in length),
          'distinct two-mate totals', len(totals), 'least step-two sumset order', 4)
