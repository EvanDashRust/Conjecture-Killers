"""Exact end profiles around a single expanded stage of a minimum critical pole."""
from itertools import permutations, product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent / "reviewer"
sys.path.insert(0, str(ROOT))
from two_defects import graph6, has_cycle
from balanced40 import spectrum


def vertices(mask):
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


def positive_cells():
    cells = set()
    for size in (6, 8):
        for token in (ROOT / f"cub{size:02}.g6").read_bytes().splitlines():
            graph = graph6(token)
            for left_hub in range(size):
                for right_hub in vertices(graph[left_hub]):
                    sites = [i for i in range(size) if i not in (left_hub, right_hub)]
                    inside = tuple(sum(1 << j for j, v in enumerate(sites)
                                       if graph[u] >> v & 1) for u in sites)
                    if has_cycle(inside, 4):
                        continue
                    left = [j for j,v in enumerate(sites) if graph[left_hub] >> v & 1]
                    right = [j for j,v in enumerate(sites) if graph[right_hub] >> v & 1]
                    for l, r in product(permutations(left), permutations(right)):
                        routes = [spectrum(inside, x, y) for x in l for y in r]
                        if not all(routes):
                            continue
                        d, b = list(map(min,routes)), list(map(max,routes))
                        m = min(d[0]+d[3],d[1]+d[2])
                        if max(b[0]+b[3],b[1]+b[2])-2*m-2 == 2:
                            cells.add((inside,l,r))
    return sorted(cells)


def extend(graph, tips, cell):
    inside, left, right = cell
    n = len(graph)
    out = list(graph) + [mask << n for mask in inside]
    for old, new in zip(tips, left):
        out[old] |= 1 << (n+new)
        out[n+new] |= 1 << old
    return tuple(out), tuple(n+i for i in right)


def profiles():
    rung = ((2,1),(0,1),(0,1))
    options = [(rung,0)] + [(cell,2) for cell in positive_cells()]
    answers = set()

    def visit(graph, tips, cost, depth):
        d0, d1 = (spectrum(graph,0,v) for v in tips)
        turn = tuple(spectrum(graph,*tips))
        answers.add((cost,(min(d0),min(d1)),(max(d0),max(d1)),turn))
        if depth == 3:
            return
        for cell, e in options:
            if cost+e > 2:
                continue
            extended, new_tips = extend(graph, tips, cell)
            if any(has_cycle(extended, k) for k in (4,8,16) if k<=len(extended)):
                continue
            visit(extended, new_tips, cost+e, depth+1)
    visit((0,), (0,0), 0, 0)
    return sorted(answers)


def critical_rows(width):
    rows = set()
    ends = profiles()
    for a,b in product(ends, repeat=2):
        cost = a[0]+b[0]
        if cost>2 or a[3]==b[3]==(0,):
            continue
        short = tuple(x+y for x,y in zip(a[1],b[1]))
        long = tuple(x+y for x,y in zip(a[2],b[2]))
        turns = tuple(sorted({x+y for x,y in product(a[3],b[3])}))
        for diff in range(6):
            for s,t in product(range(width,width+3), repeat=2):
                if s+t+cost>2*width+2:
                    continue
                # Arm minima a, a+diff. Longest arm = 2a-1+surplus.
                h = min(short[0], diff+short[1])
                B = max(s-1+long[0], 2*diff+t-1+long[1])
                if B == 2*h+width:
                    rows.add((cost,diff,s,t,turns))
    return sorted(rows)


if __name__ == "__main__":
    for width in (1, 2):
        print("Width surplus", width)
        for row in critical_rows(width):
            print(row)
