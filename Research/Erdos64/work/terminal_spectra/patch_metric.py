"""Decide short terminal constraints in every smaller simple attachment template."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def templates(ports, joins, pairs):
    for doubles in [pairs]+[pairs[:i]+pairs[i+1:] for i in range(len(pairs))]:
        demand = {v:2 for v in ports}
        for a,b in joins+doubles:
            demand[a] -= 1
            demand[b] -= 1
        singles = [(v,) for v in ports for _ in range(demand[v])]
        groups = doubles+singles
        yield groups
        if len(groups)<19:
            yield groups+[()]
            for v in ports:
                yield groups+[(v,)]


def obstruction(edges, menus, ports, depth):
    graph = {}
    for a,b in edges:
        graph.setdefault(a,set()).add(b)
        graph.setdefault(b,set()).add(a)
    for start in ports:
        def search(v, path, length):
            if v in ports and v>start and length not in menus[start,v]:
                return True
            if length==depth:
                return False
            return any(search(w,path|{w},length+1) for w in graph.get(v,()) if w not in path)
        if search(start,{start},0):
            return True
    # The original patch has no C4.
    seen = set()
    for ns in graph.values():
        for pair in combinations(sorted(ns),2):
            if pair in seen:
                return True
            seen.add(pair)
    return False


def decide(groups, joins, menus, ports, depth):
    anchor = max(ports)+1
    aux = list(range(anchor,anchor+len(groups)))
    mandatory = frozenset(joins+[(v,u) for u,sites in zip(aux,groups) for v in sites])
    pool = frozenset(combinations(aux,2))
    stats = Counter()

    def search(fixed, optional):
        stats["nodes"] += 1
        while True:
            if obstruction(fixed,menus,ports,depth):
                stats["fixed_obstruction"] += 1
                return None
            available = {e for e in optional if not obstruction(fixed|{e},menus,ports,depth)}
            forced = set()
            for u in aux:
                demand = 3-sum(u in e for e in fixed)
                incident = {e for e in available if u in e}
                if len(incident)<demand:
                    stats["degree_failure"] += 1
                    return None
                if len(incident)==demand:
                    forced |= incident
            if forced:
                fixed = fixed|forced
                optional = available-forced
                continue
            if all(sum(u in e for e in fixed)>=3 for u in aux):
                return sorted(fixed)
            # A solution must use at least one of these edges. Branch on the
            # first chosen edge to enumerate each possibility only once.
            need = [u for u in aux if sum(u in e for e in fixed)<3]
            u = min(need,key=lambda v:sum(v in e for e in available))
            for edge in sorted(e for e in available if u in e):
                available.remove(edge)
                ans = search(fixed|{edge},available)
                if ans is not None:
                    return ans
            return None

    return search(mandatory,pool),dict(stats)


def main():
    data = json.loads((HERE/"single_paths.json").read_text())["spectra"]
    menus = {tuple(r["ports"]):set(r["lengths"]) for r in data}
    ports = sorted({v for pair in menus for v in pair})
    joins = [e for e in menus if 1 in menus[e]]
    pairs = [e for e in menus if 2 in menus[e]]
    assert len(joins)==6 and len(set(sum((list(e) for e in joins),[])))==12
    assert len(pairs)==10 and sorted(sum((list(e) for e in pairs),[]))==ports
    rows = []
    for groups in templates(ports,joins,pairs):
        witness,stats = decide(groups,joins,menus,ports,4)
        rows.append(dict(groups=groups,witness=witness,stats=stats))
    print(len(rows),"templates,",sum(r["witness"] is not None for r in rows),"survive")
    print("Search nodes",sum(r["stats"]["nodes"] for r in rows))
    (HERE/"patch_metric.json").write_text(json.dumps(rows,separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
