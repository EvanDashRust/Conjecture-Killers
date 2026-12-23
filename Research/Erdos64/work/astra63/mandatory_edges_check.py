"""Independent small checks of the incidence and two-choice parity tests.
Run python3 mandatory_edges_check.py. No external packages are required.
"""
from itertools import permutations, product, combinations
from random import Random
from collections import Counter

def physical(rows):
    # Put a separate mandatory site between consecutive lists, even when
    # the end of one and the start of the next are matched by a chord.
    labels = []
    for row in rows:
        labels.append(None)
        labels.extend(row)
    n = len(labels)
    match = {}
    adj = [[(i-1)%n, (i+1)%n] for i in range(n)]
    need = 0
    for i, e in enumerate(labels):
        if e is None:
            need |= 1 << i
        elif e in match:
            j = match[e]
            adj[i].append(j)
            adj[j].append(i)
        else:
            match[e] = i

    def dfs(u, used, changed):
        for v in adj[u]:
            if not v:
                if u == n-1 and used & need == need and changed:
                    return True
                continue
            if used >> v & 1:
                continue
            if dfs(v, used | 1 << v, changed or abs(u-v) > 1):
                return True
        return False
    # Fix the direction at the first mandatory site.
    return dfs(1, 3, False)

def algebraic(rows):
    # Independent direct incidence test, pruning odd subsets as soon
    # as they show an odd degree at a vertex.
    m = sum(map(len, rows))//2
    sections = [sum(1 << i for i in row) for row in rows]
    for mask in range(1, 1 << m):
        if any((mask & s).bit_count() & 1 for s in sections):
            continue
        seq = [e for row in rows for e in row if mask >> e & 1]
        # Build the partner table without using physical paths.
        loc = {}
        mate = {}
        for i, e in enumerate(seq):
            if e in loc:
                mate[i] = loc[e]
                mate[loc[e]] = i
            loc[e] = i
        pos, seen = 0, 0
        while True:
            target = mate[pos]
            seen |= (1 << pos) | (1 << target)
            pos = (target+(1 if target%2 else -1))%len(seq)
            if pos == 0:
                break
        if seen.bit_count() == len(seq):
            return True
    return False

def row_data(n, edges):
    return [[j for j, uv in enumerate(edges) if i in uv] for i in range(n)]

def extremes(rows):
    counts = Counter(e for r in rows for e in (r[0],r[-1]))
    return sum(v==2 for v in counts.values())

def ordered_tests():
    tally = Counter()
    for rows in product(*(list(permutations(row)) for row in row_data(4, list(combinations(range(4), 2))))):
        a = physical(rows)
        assert a == algebraic(rows)
        tally["K4",a] += 1
    rng = Random(6401)
    for n in (4,5,7,9):
        # Balanced orientation on a simple four-regular bipartite graph.
        # At a vertex put the outgoing edges first and last.
        for attempt in range(64):
            q = list(range(2*n))
            rng.shuffle(q)
            edges = [(q[i], q[n+(i+s)%n]) for i in range(n) for s in range(4)]
            rows = row_data(2*n,edges)
            for v,row in enumerate(rows):
                out = [e for e in row if (v==edges[e][0]) == (e%4 < 2)]
                other = [e for e in row if e not in out]
                rng.shuffle(out)
                rng.shuffle(other)
                row[:] = [out[0]] + other + [out[-1]]
            if attempt % 2:
                rows[0][0], rows[0][1] = rows[0][1], rows[0][0]
            assert extremes(rows) == attempt%2
            # Use constructive traversal of the binary cycle space
            # for large cases. Direct physical DFS on the small ones.
            if n==4 and attempt<8:
                assert physical(rows) and algebraic(rows)
            assert cycle_basis_test(rows, edges)
            tally["few", attempt%2] += 1
    return sorted(tally.items())

def cycle_basis_test(rows, edges):
    tree = [[] for row in rows]
    basis = []
    for e,(i,j) in enumerate(edges):
        todo=[(i,-1,1<<e)]
        while todo:
            x,back,path=todo.pop()
            if x==j:
                basis.append(path)
                break
            todo.extend((y,x,path|(1<<f)) for y,f in tree[x] if y!=back)
        else:
            tree[i].append((j,e))
            tree[j].append((i,e))
    for t in range(1,1<<len(basis)):
        mask=0
        for i,p in enumerate(basis):
            if t>>i&1:
                mask ^= p
        seq=[e for row in rows for e in row if mask>>e&1]
        graph = {e:[] for e in seq}
        for i in range(1,len(seq),2):
            a,b=seq[i],seq[(i+1)%len(seq)]
            graph[a].append(b)
            graph[b].append(a)
        seen, todo=set(),[seq[0]]
        while todo:
            u=todo.pop()
            if u not in seen:
                seen.add(u)
                todo.extend(graph[u])
        if len(seen) == len(graph):
            return True
    return False

def hub_tests():
    cases=0
    for n in range(2,5):
        choices = [[u for u in range(n) if u != i] for j in range(n-1) for i in (j,j+1)]
        origins = [i for j in range(n-1) for i in (j,j+1)]
        for other in product(*choices):
            ways=0
            for assign in product(*zip(origins,other)):
                adj=[[] for _ in range(n)]
                for x,y in zip(assign[::2],assign[1::2]):
                    adj[x].append(y)
                    adj[y].append(x)
                if [len(a) for a in adj] != [1]+[2]*(n-2)+[1]:
                    continue
                seen,todo=set(),[0]
                while todo:
                    v=todo.pop()
                    if v not in seen:
                        seen.add(v)
                        todo.extend(adj[v])
                ways += len(seen)==n
            assert ways>=2 and ways%2==0
            cases+=1
    return cases

if __name__ == "__main__":
    print("Ordered checks", ordered_tests())
    print("Hub instances", hub_tests())
