"""Enumerate the last single R-band in the physical short-arm monitor."""
from itertools import combinations, product
import json


ARMS = [(1,""),(2,"B"),(3,"B"),(2,"H"),(3,"H"),(4,"H"),(5,"H")]


def alternatives(foot,forced,root):
    result=[]
    incident={typ for a,b,(_,typ) in forced if foot in (a,b)}
    for k,t in ARMS:
        if root=="a" and k>1 or root=="b" and t=="H":
            continue
        # B1, B1 are distance two; H2, H2 are distance four.
        if "B" in incident and (t=="B" or t=="H" and k>=4):
            continue
        if "H" in incident and t=="H" and k>=3:
            continue
        result.append((k,t))
    return result


def same_class(options):
    for r in range(3):
        yield from product(*([v for v in opts if v[0]%3==r] for opts in options))


def obstruction(n,edges,flags):
    graph=[[] for _ in range(n)]
    mark=[""]*n
    for u,v,(k,t) in edges:
        for _ in range(k-1):
            w=len(graph)
            graph.append([u])
            graph[u].append(w)
            mark.append(t)
            u=w
        graph[u].append(v)
        graph[v].append(u)
    ghosts={v for v,f in enumerate(flags) if f}
    root_a=flags.index('a') if 'a' in flags else -1
    root_b=flags.index('b') if 'b' in flags else -1
    # Any augmented C4 is excluded by the first-end monitor; a C8 avoiding
    # a lifts physically or opens at b to a forbidden length-eight xy path.
    for start in range(n):
        stack=[(start,1<<start,0)]
        while stack:
            u,seen,d=stack.pop()
            for v in graph[u]:
                if v==start and (d==3 or d==7 and (root_a<0 or not seen>>root_a&1)):
                    return "cycle"
                if v>start and d<7 and not seen>>v&1:
                    stack.append((v,seen|1<<v,d+1))
    near_b=set()
    if root_b>=0:
        near_b.update(v for v in graph[root_b] if v!=root_a)
        near_b.update(w for v in tuple(near_b) for w in graph[v] if w!=root_a)
    if any(mark[v]=="H" for v in near_b):
        return "first-end"
    near_B=set()
    for u,t in enumerate(mark):
        if not t:
            continue
        stack=[(u,1<<u,0)]
        while stack:
            v,seen,d=stack.pop()
            if d and mark[v]:
                ends=tuple(sorted((t,mark[v])))
                if (ends==("B","B") and d in (2,6) or
                    ends==("B","H") and d in (1,5) or
                    ends==("H","H") and d==4):
                    return "short-arms"
                if t=="B" and mark[v]=="H" and d==2:
                    near_B.add(v)
            if d<6:
                for w in graph[v]:
                    if w not in ghosts and not seen>>w&1:
                        stack.append((w,seen|1<<w,d+1))
    if any(w in near_B for v in near_B for w in graph[v]):
        return "two-pole"


def check():
    examples=[]
    count=0
    for h in (2,3,4):
        for row in product("BH",repeat=h-1):
            pattern="".join(row)
            if any(z in pattern for z in ("BB","HH","BHB")):
                continue
            force=[(i+2,i+3,(3,c)) for i,c in enumerate(row)]
            # Each endpoint of the interior path needs both root neighbors.
            # At interior path vertices choose any nonempty subset of roots.
            for middle in product((1,2,3),repeat=h-2):
                masks=(3,*middle,3)
                sides=[[j+2 for j,m in enumerate(masks) if m>>i&1] for i in (0,1)]
                for flags in (("",""),("a",""),("","a"),("b",""),("","b"),("a","b"),("b","a")):
                    menus=[list(same_class([alternatives(j,force,flags[i]) for j in sides[i]]))
                           for i in (0,1)]
                    for left,right in product(*menus):
                        if all(flags) and (left[0][0]+right[0][0])%3!=1:
                            continue
                        edges=force+[(i,j,arm) for i,vals in enumerate((left,right))
                                     for j,arm in zip(sides[i],vals)]
                        count+=1
                        if obstruction(h+2,edges,flags) is None:
                            examples.append((h,pattern,masks,flags,left,right))
    return count,examples


if __name__=='__main__':
    count,examples=check()
    print("Assignments tested",count,"survivors",len(examples))
    for v in examples[:40]:
        print(json.dumps(v))
