"""Test a center pentagon component with two distinct double-bond neighbors."""
import json
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from pentagon_ports import BLOCKS, symmetries

ROOT = Path(__file__).resolve().parent


def main():
    catalog=json.loads((ROOT/"pentagon_ports.json").read_text())
    # Restore labeled colorings under both block automorphism groups, the
    # global color swap, and reversal of the direction of a double bond.
    tables={}
    autos={k:symmetries(k) for k in BLOCKS}
    def insert(a,b,L,x,y):
        tables.setdefault((a,b,tuple(sorted(L))),set()).add((x,y))
    for row in catalog:
        if not row.get("extendible_colors"):
            continue
        a,b=row["left"],row["right"]
        n,m=BLOCKS[a][0],BLOCKS[b][0]
        for p,q,s,flip in product(autos[a],autos[b],row["extendible_colors"],(0,1)):
            L=[(p[i],q[j]) for i,j in row["links"]]
            x=sum((((s>>i)&1)^flip)<<p[i] for i in range(n))
            y=sum((((s>>(n+j))&1)^flip)<<q[j] for j in range(m))
            insert(a,b,L,x,y)
            insert(b,a,[(j,i) for i,j in L],y,x)
    # The central block is placed first. Minimize its own automorphisms,
    # each neighbor's automorphisms, and the interchange of the two neighbors.
    shapes=set()
    for mid in BLOCKS:
        options=sorted((a,L) for a,b,L in tables if b==mid)
        @lru_cache(None)
        def canonical(a,L,p):
            return min(tuple(sorted((q[x],p[y]) for x,y in L)) for q in autos[a])
        for (a,L),(b,R) in combinations(options,2):
            if {j for i,j in L} & {j for i,j in R}:
                continue
            shapes.add((mid,min(tuple(sorted(((a,canonical(a,L,p)),
                                              (b,canonical(b,R,p))))) for p in autos[mid])))
    results=[]
    for mid,((a,L),(b,R)) in sorted(shapes):
        kinds=(mid,a,b)
        sizes=[BLOCKS[k][0] for k in kinds]
        offsets=[0,sizes[0],sizes[0]+sizes[1]]
        n=sum(sizes)
        internal=[BLOCKS[k][1] for k in kinds]
        edges=[(i+o,j+o) for B,o in zip(internal,offsets) for i,j in B]
        edges += [(j,i+offsets[h]) for h,Z in enumerate((L,R),1) for i,j in Z]
        A=[[] for _ in range(n)]
        for k,(i,j) in enumerate(edges):
            A[i].append((j,1<<k));A[j].append((i,1<<k))
        masks=set()
        def walk(s,v,visited,E):
            for w,z in A[v]:
                if w==s and visited.bit_count() in (4,8,16):
                    masks.add(E|z)
                elif w>s and not(visited>>w)&1 and visited.bit_count()<16:
                    walk(s,w,visited|1<<w,E|z)
        for s in range(n):
            walk(s,s,1<<s,0)
        exposed=[sum(1<<i for i in range(sizes[k]) if len(A[i+offsets[k]])==2)
                 for k in range(3)]
        monos=[[sum(not((s>>i ^ s>>j)&1) for i,j in E) for s in range(1<<m)]
               for E,m in zip(internal,sizes)]
        @lru_cache(None)
        def leaf(h,ref,flags):
            links=(L,R)[h-1]
            return min(cost+((s^ref)&exposed[h]).bit_count()
                       +sum(not((s>>i ^ flags>>j)&1) for i,j in links)
                       for s,cost in enumerate(monos[h]))
        def optimal(ref,old):
            for s,cost in enumerate(monos[0]):
                value=cost+((s^ref[0])&exposed[0]).bit_count()
                for h,Z in enumerate((L,R),1):
                    value+=leaf(h,ref[h]&exposed[h],s&sum(1<<j for i,j in Z))
                if value<old:
                    return False
            return True
        by_c={c:[y for y,t in tables[b,mid,R] if t==c]
              for c in range(1<<sizes[0])}
        count=miss=0
        hits=[]
        for x,c in sorted(tables[a,mid,L]):
            if c&1:continue
            for y in by_c[c]:
                count+=1
                s=c|(x<<offsets[1])|(y<<offsets[2])
                M=sum(1<<k for k,(i,j) in enumerate(edges) if not((s>>i ^ s>>j)&1))
                if any((M&mask).bit_count()<=2 for mask in masks):continue
                miss+=1
                if optimal((c,x,y),M.bit_count()):hits.append(s)
        results.append(dict(center=mid,left=a,right=b,L=L,R=R,order=n,
                            compatible=count,local_avoid=miss,extendible_colors=hits))
    for rec in results:
        print(rec["left"]+rec["center"]+rec["right"],rec["L"],rec["R"],
              rec["compatible"],rec["local_avoid"],len(rec["extendible_colors"]))
    (ROOT/"pentagon_junctions.json").write_text(json.dumps(results,indent=1)+"\n")


if __name__=="__main__":
    main()
