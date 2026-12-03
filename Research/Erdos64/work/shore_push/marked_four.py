"""Test the four crossing demands and cyclability on labeled choices, modulo color reversal."""
from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path
import argparse
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'physical_dichotomy'))
from blocks import cut_table, cycles_paths, graph6


def connected_with_deletions(n, edges, removed):
    active = set(range(n)) - set(removed)
    adj = {u: [] for u in active}
    for u,v in edges:
        if u in active and v in active:
            adj[u].append(v)
            adj[v].append(u)
    reached = {next(iter(active))}
    todo = list(reached)
    while todo:
        for v in adj[todo.pop()]:
            if v not in reached:
                reached.add(v)
                todo.append(v)
    return reached == active


def core(n, edges):
    current = [set() for _ in range(n)]
    for u,v in edges:
        current[u].add(v)
        current[v].add(u)
    for i, neighbors in enumerate(current):
        if len(neighbors) == 2:
            a,b = neighbors
            current[a].remove(i)
            current[b].remove(i)
            if b in current[a]:
                return None
            current[a].add(b)
            current[b].add(a)
            neighbors.clear()
    keep = {v:i for i,v in enumerate(v for v in range(n) if current[v])}
    return [(keep[u],keep[v]) for u in keep for v in current[u] if u<v]


def rooted_flow(n, edges, mates):
    x,y = n-2,n-1
    for direc in product((0,1), repeat=2):
        cap = [[0]*(n+2) for _ in range(n+2)]
        for a,b in edges:
            cap[a][b] = cap[b][a] = 1
        for e,s in zip(mates,direc):
            cap[n][e[s]] = cap[e[1-s]][n+1] = 1
        cap[n][x] = cap[y][n+1] = 2
        for _ in range(4):
            pred = {n:n}
            todo = deque([n])
            while todo and n+1 not in pred:
                u = todo.popleft()
                for v,c in enumerate(cap[u]):
                    if c and v not in pred:
                        pred[v] = u
                        todo.append(v)
            if n+1 not in pred:
                return False
            v = n+1
            while v != n:
                u = pred[v]
                cap[u][v] -= 1
                cap[v][u] += 1
                v = u
    return True


def test_t(line, count, examples, three_connected=True):
    n, es = graph6(line)
    cuts = [(d,c) for d,c in cut_table(n, es) if d.bit_count() == 4 and c.bit_count()*2 == n]
    if not cuts:
        return
    if three_connected and not all(connected_with_deletions(n,es,uv) for uv in combinations(range(n),2)):
        return
    all_cycles = list(cycles_paths(n,es))
    for f,col in cuts:
        count['four_sets'] += 1
        if any(f & c == f for c in all_cycles):
            continue
        count['not_cyclable'] += 1
        pairs = [[i for i,(u,v) in enumerate(es) if f >> i & 1 and col >> u & 1 == side] for side in (0,1)]
        assert [len(p) for p in pairs] == [2,2]
        for m0,m1 in product(*pairs):
            m = {m0,m1}
            marker = [i for pair in pairs for i in pair if i not in m]
            B = [e for i,e in enumerate(es) if not f >> i & 1]
            for k,i in enumerate(marker):
                for v in es[i]:
                    B.append((n+k,v))
            mates = [es[i] for i in (m0,m1)]
            if not rooted_flow(n+2,B,mates):
                continue
            count['admissible_flows_not_cyclable'] += 1
            K = core(n+2,B)
            valid = K and all(connected_with_deletions(n-4,K,uv) for uv in combinations(range(n-4),2))
            if valid:
                name = 'three_connected_K'
            elif all(connected_with_deletions(n+2,B,(v,)) for v in range(n+2)):
                name = 'only_biconnected_B'
            else:
                name = 'general_B'
            count[name] += 1
            if name not in examples:
                examples[name] = dict(T=line,edges=es,marked=[i for p in pairs for i in p],mates=mates,
                                      B=B, x=n, y=n+1, K=K, number_of_simple_T_cycles=len(all_cycles))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--limit', type=int)
    parser.add_argument('--all-connected', action='store_true')
    parser.add_argument('--save', type=Path)
    args=parser.parse_args()
    examples={}
    for n in args.orders:
        count=Counter()
        lines=(HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines()[:args.limit]
        for line in lines:
            test_t(line,count,examples,three_connected=not args.all_connected)
        print(n,len(lines),dict(count),flush=True)
        if args.save:
            args.save.write_text(json.dumps(examples,indent=2))


if __name__=='__main__':
    main()
