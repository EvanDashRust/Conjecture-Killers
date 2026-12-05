"""Comparison graphs for the dyadic-minimum fork at ordinary surplus two."""
import argparse
from itertools import combinations, product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent / "reviewer"
sys.path.insert(0, str(ROOT))
from two_defects import graph6


def all_cycles(edges, n):
    adj = [[] for _ in range(n)]
    for i, (a,b) in enumerate(edges):
        adj[a].append((b,i))
        adj[b].append((a,i))
    ans = set()
    def walk(root, v, sites, mask):
        for w,i in adj[v]:
            if w == root and sites.bit_count() >= 3:
                ans.add(mask | (1<<i))
            if w > root and not sites >> w & 1:
                walk(root,w,sites|1<<w,mask|1<<i)
    for v in range(n):
        walk(v,v,1<<v,0)
    return sorted(ans)


def templates(order):
    seen = set()
    for n in range(4,order+1,2):
        for line in (ROOT / f"cub{n:02}.g6").read_bytes().splitlines():
            g = graph6(line)
            base = [(u,v) for v in range(n) for u in range(v) if g[u]>>v & 1]
            for sub in range(-1,len(base)):
                edges = list(base)
                if sub >= 0:
                    u,v = edges[sub]
                    edges[sub] = (u,n)
                    edges.append((v,n))
                cycles = all_cycles(edges, n+(sub>=0))
                for i,j in combinations(range(len(edges)),2):
                    marks = (1<<i)|(1<<j)
                    if any(not c & marks and c.bit_count() in (4,8,16) for c in cycles):
                        continue
                    classes = [set() for _ in range(3)]
                    for c in cycles:
                        a, b = (c>>i)&1, (c>>j)&1
                        if a or b:
                            classes[a+2*b-1].add(c.bit_count())
                    for flip in (False,True):
                        left,right,both = classes if not flip else [classes[1],classes[0],classes[2]]
                        for p,q in product(range(3),repeat=2):
                            menu = (tuple(sorted(s-3+p for s in left)),
                                    tuple(sorted(s-3+q for s in right)),
                                    tuple(sorted(s-6+p+q for s in both)))
                            if menu not in seen:
                                seen.add(menu)
                                yield menu, (line.decode(),sub,i,j,flip,p,q)


def solve(order,D,endpoints,template_types):
    import z3
    solver = z3.Solver()
    ranges = [range(D,2*D+t+1) for t in endpoints]
    menus = [{v:z3.Bool(f"m{i}_{v}") for v in ran} for i,ran in enumerate(ranges)]
    powers = [2**k for k in range(2,(4*D+order+16).bit_length())]
    for menu,ran in zip(menus,ranges):
        solver.add(menu[ran[0]],menu[ran[-1]])

    singles, pairs = {}, {}
    def single(i,q):
        if (i,q) not in singles:
            singles[i,q] = z3.Or([menus[i][d-q] for d in powers if d-q in menus[i]])
        return singles[i,q]
    def pair(i,j,q):
        if (i,j,q) not in pairs:
            pairs[i,j,q] = z3.Or([z3.And(v,menus[j][d-q-a])
                                   for a,v in menus[i].items() for d in powers if d-q-a in menus[j]])
        return pairs[i,j,q]
    for i in range(2):
        for q in (-3,-2,-1,0):
            solver.add(single(i,q))
        solver.add(z3.Or(single(i,1),single(i,2)))
    for q in (1,2):
        solver.add(z3.Not(pair(0,1,q)))
    recorded = {}
    for ids in template_types:
        for menu,source in templates(order):
            a,b=ids
            term = z3.Or([single(a,q) for q in menu[0]]+[single(b,q) for q in menu[1]]+
                         [pair(a,b,q) for q in menu[2]])
            name=f"c{len(recorded)}"
            solver.assert_and_track(term,name)
            recorded[name]=(ids,menu,source)
    result=solver.check()
    print("scale",D,"upper excess",endpoints,"constraints",len(recorded),result)
    if result==z3.unsat:
        for label in solver.unsat_core():
            print(recorded[str(label)])
    elif result==z3.sat:
        model=solver.model()
        print([[v for v,z in tab.items() if z3.is_true(model.eval(z))] for tab in menus])


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--order",type=int,default=8)
    parser.add_argument("--scale",type=int,default=32)
    parser.add_argument("--self",action="store_true")
    args=parser.parse_args()
    for upper in ((1,2),(2,2)):
        solve(args.order,args.scale,upper,[(0,1),(0,0),(1,1)] if args.self else [(0,1)])
