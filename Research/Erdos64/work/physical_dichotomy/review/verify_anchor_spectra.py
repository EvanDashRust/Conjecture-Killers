"""Reconstruct all four-terminal dyadic path sums on the fixed crossing graph."""
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    g = json.loads((ROOT / "completion_results.json").read_text())[-1]["result"]
    entries = json.loads((ROOT / "anchor_capacity.json").read_text())
    T = [set() for _ in g["color"]]
    for a,b in g["T"]:
        T[a].add(b)
        T[b].add(a)
    sites = tuple(i for i,row in enumerate(T) if len(row) == 2)
    valid = [(i,j) for i,j in combinations(sites,2) if g["color"][i]==g["color"][j]
             and not (T[i] & T[j])]

    @lru_cache(None)
    def paths(a,b):
        lengths = defaultdict(list)
        def extend(v, mask, length):
            if v == b:
                lengths[length].append(mask)
                return
            if length == 29:
                return
            for w in T[v]:
                if not (mask >> w) & 1:
                    extend(w, mask | (1 << w), length+1)
        extend(a, 1 << a, 0)
        return lengths

    def pairs(x,y):
        return paths(*sorted((x,y)))

    def admits(P,Q,n):
        for x,A in P.items():
            B = Q.get(n-2-x)
            if B and any(not(ma & mb) for ma in A for mb in B):
                return True
        return False

    degree = {lim: Counter() for lim in (8,16,32)}
    exact = Counter()
    lone = []
    for e,f in combinations(valid,2):
        a,b=e
        c,d=f
        if len({a,b,c,d})!=4:
            continue
        sums = tuple(n for n in (4,8,16,32) if
                     admits(pairs(a,c),pairs(b,d),n) or admits(pairs(a,d),pairs(b,c),n))
        exact[sums]+=1
        if 32 not in sums:
            lone.append((e,f,sums))
        for lim in degree:
            if not any(n<=lim for n in sums):
                for h in (e,f):
                    degree[lim][h]+=1
    assert len(valid)==80
    for lim, rows in entries.items():
        assert {tuple(r["anchor"]):r["neutral"] for r in rows} == {
            e:degree[int(lim)][e] for e in valid}
    data = dict(possible_mates=len(valid), disjoint_pairs=sum(exact.values()),
                spectra={",".join(map(str,s)):n for s,n in sorted(exact.items())},
                without_exact_32=lone)
    (ROOT / "review/anchor_spectra.json").write_text(json.dumps(data,indent=1)+"\n")
    print("disjoint pairs",data["disjoint_pairs"],"spectra",data["spectra"],
          "without exact C32",len(lone))


if __name__ == "__main__":
    main()
