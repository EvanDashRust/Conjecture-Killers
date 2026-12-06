"""Compare physical terminal reroutings with globally isometric flips."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import networkx as nx


def iso_cycles(graph):
    distance = dict(nx.all_pairs_shortest_path_length(graph))
    cycles = []
    for c in nx.chordless_cycles(graph):
        m = len(c)
        if all(distance[c[i]][c[j]] == min(j-i, m-j+i)
               for i,j in combinations(range(m),2)):
            cycles.append(c)
    return cycles


def arc_options(cycles):
    options = {}
    for ring in cycles:
        length = len(ring)
        for a in range(length):
            for count in range(1,length):
                arc = tuple(ring[(a+j)%length] for j in range(count+1))
                other = tuple(ring[(a-j)%length] for j in range(length-count+1))
                options.setdefault((arc[0],arc[-1]),[]).extend([(arc, other), (other, arc)])
    return options


def explore(paths, options):
    remaining = set(paths)
    comps = []
    while remaining:
        p = remaining.pop()
        stack = [p]
        comp = {p}
        while stack:
            p = stack.pop()
            for i,j in combinations(range(len(p)),2):
                for old, new in options.get((p[i],p[j]),[]):
                    if p[i:j+1] != old:
                        continue
                    q = p[:i]+new+p[j+1:]
                    if q in remaining:
                        remaining.remove(q)
                        comp.add(q)
                        stack.append(q)
        comps.append(comp)
    return comps


def main():
    count = Counter()
    records = {}
    for idx,g in enumerate(nx.graph_atlas_g()):
        if len(g)<3 or not nx.is_biconnected(g):
            continue
        count["graphs"]+=1
        cycles = iso_cycles(g)
        longest = max(map(len,cycles))
        options = arc_options(cycles)
        for a,b in combinations(g,2):
            count["pairs"]+=1
            paths = [tuple(p) for p in nx.all_simple_paths(g,a,b)]
            sizes = sorted({len(p)-1 for p in paths})
            gaps = [v-u for u,v in zip(sizes,sizes[1:])]
            if max(gaps,default=0)>longest-2:
                count["numeric_failures"]+=1
                records.setdefault("numeric",dict(atlas=idx,ports=[a,b],sizes=sizes,iso=cycles))
            if "flip" in records:
                continue
            comps=explore(paths,options)
            if len(comps)>1:
                records["flip"]=dict(atlas=idx,vertices=len(g),edges=sorted(g.edges()),
                                     ports=[a,b],sizes=sizes,iso=cycles,
                                     components=[sorted(c) for c in comps])
    print(json.dumps(dict(count),sort_keys=True))
    print(json.dumps({k:{a:b for a,b in r.items() if a!="components"}
                      for k,r in records.items()},sort_keys=True))
    Path(__file__).with_suffix(".json").write_text(json.dumps(records,indent=1)+"\n")


if __name__ == "__main__":
    main()
