"""Independent checker. Input consists only of the physical residual adjacency.

Python stdlib; no generator, profiles module, or numerical solver imported.
Vertex names: A=0..m-1, B=m..2m-1, apex=2m. Last six of each part are terminals.
"""
from collections import Counter, deque
from itertools import combinations
import json
from pathlib import Path
import sys


def solve(rows, rhs):
    """Solve M X = rhs, packing six simultaneous right hand sides into each row."""
    n = len(rows)
    data = [u | v << n for u,v in zip(rows,rhs)]
    for i in range(n):
        j = next((j for j in range(i,n) if (data[j] >> i) & 1), None)
        if j is None:
            raise ValueError('singular nonterminal block')
        data[j],data[i] = data[i],data[j]
        for j in range(n):
            if j!=i and (data[j] >> i) & 1:
                data[j] ^= data[i]
    return [x >> n for x in data]


def colorable(adj):
    colors = {}
    for root in adj:
        if root in colors:
            continue
        colors[root] = 0
        todo = deque([root])
        while todo:
            v = todo.popleft()
            for w in adj[v]:
                if w not in colors:
                    colors[w] = 1 - colors[v]
                    todo.append(w)
                elif colors[v] == colors[w]:
                    return False
    return True


def example_cycle(adj, length):
    def dfs(path, used):
        if len(path) == length:
            return path if path[0] in adj[path[-1]] else None
        for w in sorted(adj[path[-1]]):
            if w > path[0] and w not in used:
                found = dfs(path+[w], used|{w})
                if found:
                    return found
        return None
    for x in range(len(adj)):
        found = dfs([x],{x})
        if found:
            return found
    return None


def diagnose(rows):
    m = len(rows)
    d = m-6
    mask = (1<<d)-1
    ints = [sum(1<<v for v in row) for row in rows]
    lab = solve([v&mask for v in ints[:d]],[v>>d for v in ints[:d]]) + [1<<i for i in range(6)]
    expected = [1<<((-i)%5) | 1<<((1-i)%5) for i in range(5)] + [32]
    faces = []
    for i,row in enumerate(rows):
        inc = [lab[x] for x in row]
        if i>=d:
            inc.append(expected[i-d])
        assert len(inc)==3 and all(inc) and inc[0]^inc[1]^inc[2]==0
        faces.append(tuple(sorted(inc)))
    spokes = {1<<i for i in range(5)}
    heavy = set(expected)
    allowed = spokes | {x|32 for x in spokes} | heavy
    assert set(lab)==allowed and len(allowed)==16
    allowed_tri = {tuple(sorted((x,y,x^y))) for x,y in combinations(allowed,2) if x^y in allowed}
    assert set(faces[:d]) == allowed_tri and len(allowed_tri)==15
    assert all(len(set(t)&heavy)==1 for t in faces)
    transitions = Counter()
    kernels = Counter()
    for cut in range(1,64):
        crosses = {l for l in allowed if (l&cut).bit_count()%2}
        abstract = {l:set() for l in crosses}
        physical = {x:set() for x,e in enumerate(lab) if e in crosses}
        for f,row in zip(faces,rows):
            retained = [x for x in row if lab[x] in crosses]
            if len(retained)==2:
                a,b = retained
                physical[a].add(b)
                physical[b].add(a)
            pair = set(f)&crosses
            if pair:
                e,g = pair
                abstract[e].add(g)
                abstract[g].add(e)
        transitions[colorable(abstract)]+=1
        kernels[colorable(physical)]+=1
    return lab, [kernels[True],transitions[True]], [sum(f==t for f in faces[:d]) for t in sorted(allowed_tri)]


def main(path):
    data = json.loads(Path(path).read_text())
    rows = data['B_neighbors_in_A']
    m = data['per_side']
    assert len(rows)==m and all(len(r)==len(set(r)) and all(0<=x<m for x in r) for r in rows)
    adj = [set() for _ in range(2*m+1)]
    cols = [[] for _ in range(m)]
    for i,row in enumerate(rows):
        for x in row:
            adj[x].add(m+i)
            adj[m+i].add(x)
            cols[x].append(i)
    for i in range(m-6,m):
        for u in (i,m+i):
            adj[u].add(2*m)
            adj[2*m].add(u)
    assert Counter(map(len,adj)) == {3:2*m,12:1}
    seen={0}
    todo=[0]
    while todo:
        for w in adj[todo.pop()] - seen:
            seen.add(w)
            todo.append(w)
    assert len(seen)==len(adj)
    residual={0};pending=[0]
    while pending:
        for w in adj[pending.pop()] - residual - {2*m}:
            residual.add(w);pending.append(w)
    assert len(residual)==2*m
    assert all(len(a&b)<=1 for a,b in combinations(adj,2)), 'physical square'
    lhs, lres, lcounts = diagnose(rows)
    rhs, rres, rcounts = diagnose(cols)
    print(f'vertices={len(adj)}, simple connected degrees={dict(Counter(map(len,adj)))}, C4 excluded')
    print('apex deletion connected; every proper subgraph has empty 3-core by cubic-neighbor propagation')
    print(f'nonterminal rank {m-6} in both orientations; S=(pentagon,singleton); all 15 ordinary triangles on both sides')
    print(f'ordinary triangle multiplicities A-labels {lcounts}, B-labels {rcounts}')
    print(f'bipartite cuts [physical,full label transitions] A {lres}, B {rres} out of 63 each')
    c = example_cycle(adj,8)
    if c:
        print(f'physical simple C8 {c}')
    else:
        print('no physical C8 (exact DFS)')
        print(f'physical simple C16 {example_cycle(adj,16)}')
    return adj, lhs, rhs


if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('apex_realization.json'))
