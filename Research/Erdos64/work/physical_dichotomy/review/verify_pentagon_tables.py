"""Independent fixed-port optimum check for pairs of pentagon components."""
from itertools import combinations, permutations, product
from pathlib import Path
import json


RINGS = {
    "P": (5, [(i, (i+1) % 5) for i in range(5)], range(5)),
    "H": (7, [(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)], range(2,7)),
}


def automorphisms(kind):
    if kind == "P":
        return [tuple((a+b*i) % 5 for i in range(5)) for a in range(5) for b in (1,-1)]
    return [(0,1,2,3,4,5,6),(1,0,2,4,3,6,5),
            (0,1,2,5,6,3,4),(1,0,2,6,5,4,3)]


def key(l, r, joins):
    variants = set()
    for p, q in product(automorphisms(l),automorphisms(r)):
        pairs = tuple(sorted((p[a],q[b]) for a,b in joins))
        variants.add(pairs)
        if l == r:
            variants.add(tuple(sorted((y,x) for x,y in pairs)))
    return min(variants)


def block_paths(kind, u, v):
    _, edges, _ = RINGS[kind]
    def walk(path):
        if path[-1] == v:
            yield path
            return
        for x,y in edges:
            for a,b in ((x,y),(y,x)):
                if a == path[-1] and b not in path:
                    yield from walk((*path,b))
    return list(walk((u,)))


def masks_for(l, r, joins):
    n, E, _ = RINGS[l]
    m, F, _ = RINGS[r]
    (i,j),(p,q) = joins
    # Each mixed circle uses both connecting edges. The original blocks have
    # only C5, or C5 and C6, before any connecting edges are supplied.
    mixed = [left + tuple(n+v for v in right[::-1])
             for left,right in product(block_paths(l,i,p),block_paths(r,j,q))]
    small = sorted(len(c) for c in mixed if len(c) <= 5)
    if small:
        return small, []
    edges = E + [(n+v,n+w) for v,w in F] + [(i,n+j),(p,n+q)]
    stars = [sum(1 << v if w == z else 1 << w if v == z else 0 for v,w in edges)
             for z in range(n+m)]
    ports = sum(1<<v for v,row in enumerate(stars) if row.bit_count()==2)
    assert ports.bit_count() == 6
    optimum = {}
    candidates = []
    for c in range(0, 1 << (n+m), 2):
        opposite = [((~c if c>>v & 1 else c) & row).bit_count() for v,row in enumerate(stars)]
        score = sum(opposite)//2
        a = c & ports
        optimum[a] = max(optimum.get(a,0),score)
        optimum[a^ports] = optimum[a]
        if any(row.bit_count()-d > 1 for row,d in zip(stars,opposite)):
            continue
        if any(sum(((c>>x)^(c>>y)) & 1 for x,y in zip(circ,circ[1:]+circ[:1])) >= len(circ)-2
               for circ in mixed if len(circ) in (4,8)):
            continue
        candidates.append((c,score))
    # Reversal symmetry gives the same optimum at complementary signatures.
    assert all(optimum[a] == optimum[a^ports] for a in optimum)
    kept = []
    for c,score in candidates:
        if all(best-score <= min((sig ^ (c & ports)).bit_count(),
                                 (sig ^ (c & ports) ^ ports).bit_count())
               for sig,best in optimum.items()):
            kept.append(c)
    return [], kept


def main():
    data = Path(__file__).resolve().parents[1] / "pentagon_ports.json"
    supplied = {(x["left"],x["right"],tuple(map(tuple,x["links"]))):x
                for x in json.loads(data.read_text())}
    for l,r in (("P","P"),("P","H"),("H","H")):
        I,J = RINGS[l][2],RINGS[r][2]
        shapes = {key(l,r,tuple(zip(xs,ys))) for xs in combinations(I,2) for ys in permutations(J,2)}
        assert shapes == {links for a,b,links in supplied if (a,b) == (l,r)}
        keep = {}
        for links in shapes:
            small, masks = masks_for(l,r,links)
            row = supplied[l,r,links]
            assert row["short_mixed"] == small
            assert row.get("extendible_colors",[]) == masks
            if masks:
                keep[links] = len(masks)
        triples = 0
        for xs,ys in product(combinations(I,3),permutations(J,3)):
            if all(key(l,r,two) in keep for two in combinations(tuple(zip(xs,ys)),2)):
                triples += 1
        assert triples == 0
        print(f"{l}{r}: {len(shapes)} double-attachment orbits, "
              f"surviving colors {keep}, surviving triples {triples}")


if __name__ == "__main__":
    main()
