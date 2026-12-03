"""Find the smallest one-site extension of a sector supporting a physical two-mate cycle."""
from collections import Counter
from itertools import product
import argparse
import json
from pathlib import Path
from nine_sector_audit import GROUP, canonical, load_physical


def rooted_cycles(adj, m):
    """Cut the root mate and enumerate physical paths to its other end using the second mate."""
    found = set()
    def visit(u, route, seen, used):
        if u == 1:
            if used and len(route) >= 4 and len(route) & (len(route)-1) == 0:
                found.add(canonical(route))
            return
        for v in adj[u]:
            if v not in seen and not (u == 0 and v == 1):
                route.append(v)
                seen.add(v)
                visit(v, route, seen, used or {u,v} == {m,m+1})
                seen.remove(v)
                route.pop()
    visit(0, [0], {0}, False)
    return found


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    m, labs, edges = load_physical(json.loads(args.input.read_text()))
    universe = set(range(2*m))
    full = {i: set() for i in universe}
    for i,j in edges:
        full[i].add(j)
        full[j].add(i)
    out = {}
    for gx, gy in product("ABC", repeat=2):
        selected = {i for i in universe if GROUP[labs[i]] != (gx if i<m else gy)}
        base = {i: selected & full[i] for i in selected}
        assert not rooted_cycles(base,m)
        answers = []
        for w in sorted(universe - selected):
            adj = {i: ns.copy() for i,ns in base.items()}
            adj[w] = full[w] & selected
            if len(adj[w]) < 2:
                continue
            for i in adj[w]:
                adj[i].add(w)
            for route in sorted(rooted_cycles(adj,m), key=lambda r: (len(r),r)):
                assert w in route
                j = route.index(w)
                a,b = route[j-1],route[(j+1)%len(route)]
                assert (a<m)==(b<m) and (a<m)!=(w<m)
                assert sum((a<m)==(b<m) for a,b in zip(route, route[1:]+route[:1]))==2
                answers.append({"extra":w,"length":len(route),"ear":[a,w,b],"cycle":route})
        out[gx+gy] = answers
        print(gx+gy, "successful extra sites", len({x["extra"] for x in answers}),
              "cycle lengths", dict(sorted(Counter(x["length"] for x in answers).items())))
    if args.out:
        args.out.write_text(json.dumps(out,separators=(",",":"))+"\n")


if __name__ == "__main__":
    main()
