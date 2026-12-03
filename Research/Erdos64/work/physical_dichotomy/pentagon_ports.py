"""Two attachments between pentagon components in a cubic physical graph.

Enumerate port choices modulo their literal block symmetries. Test all local
colors, then every vertex flip with the most favorable exterior for that cut.
"""
import json
from itertools import combinations, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BLOCKS = {
    "P": (5, [(i,(i+1)%5) for i in range(5)], range(5)),
    "H": (7, [(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)], range(2,7)),
}


def symmetries(kind):
    n, E, ports = BLOCKS[kind]
    edges = {frozenset(e) for e in E}
    return [p for p in permutations(range(n))
            if all(frozenset((p[a],p[b])) in edges for a,b in E)]


def run():
    autos = {k:symmetries(k) for k in BLOCKS}
    records = []
    for l,r in (("P","P"),("P","H"),("H","H")):
        n,A,I = BLOCKS[l]
        m,B,J = BLOCKS[r]
        reps = set()
        for (i,k),(j,h) in product(combinations(I,2), permutations(J,2)):
            images = {tuple(sorted(((p[i],q[j]),(p[k],q[h]))))
                      for p in autos[l] for q in autos[r]}
            if l==r:
                images |= {tuple(sorted((y,x) for x,y in t)) for t in images}
            reps.add(min(images))
        for links in sorted(reps):
            E = A+[(x+n,y+n) for x,y in B]+[(i,j+n) for i,j in links]
            N = n+m
            adj = [[] for _ in range(N)]
            for z,(a,b) in enumerate(E):
                adj[a].append((b,1<<z))
                adj[b].append((a,1<<z))
            cycles = set()
            def extend(start,v,used,mask):
                for w,b in adj[v]:
                    if w==start and used.bit_count()>=3:
                        cycles.add(mask|b)
                    elif w>start and not(used>>w)&1:
                        extend(start,w,used|1<<w,mask|b)
            for s in range(N):
                extend(s,s,1<<s,0)
            mixed = 3<<(len(E)-2)
            small = [c for c in cycles if c&mixed and c.bit_count()<=5]
            powers = [c for c in cycles if c.bit_count() in (4,8)]
            record = dict(left=l,right=r,links=links,
                          short_mixed=sorted(c.bit_count() for c in small))
            if small:
                records.append(record)
                continue
            open_sites = sum(1<<i for i in range(N) if len(adj[i])==2)
            full = (1<<len(E))-1
            vertex_stars = [sum(bit for w,bit in row) for row in adj]
            cuts = [0]*(1<<N)
            for s in range(1,1<<N):
                b = s & -s
                cuts[s] = cuts[s^b]^vertex_stars[b.bit_length()-1]
            # Overall color reversal fixes the first site's color.
            flips = [(cuts[s],min((s&open_sites).bit_count(),((~s)&open_sites).bit_count()))
                     for s in range(0,1<<N,2)]
            results = []
            pre = 0
            for s in range(0,1<<N,2):
                M = full ^ cuts[s]
                if any((M & v).bit_count()>1 for v in vertex_stars):
                    continue
                if any((C&M).bit_count()<=2 for C in powers):
                    continue
                pre+=1
                if all(2*(delta&M).bit_count()-delta.bit_count()<=cap
                       for delta,cap in flips):
                    results.append(s)
            record.update(local_before_flips=pre, extendible_colors=results,
                          has_eight=any(c.bit_count()==8 for c in powers))
            records.append(record)
    for l,r in (("P","P"),("P","H"),("H","H")):
        rows=[s for s in records if (s["left"],s["right"])==(l,r)]
        print(l+r, "shapes",len(rows),"geometric",sum(not s["short_mixed"] for s in rows),
              "surviving shapes",sum(bool(s.get("extendible_colors")) for s in rows),
              "colorings",sum(len(s.get("extendible_colors",[])) for s in rows),flush=True)
    (ROOT/"pentagon_ports.json").write_text(json.dumps(records,indent=1)+"\n")


if __name__=="__main__":
    run()
