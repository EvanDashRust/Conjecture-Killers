"""Enumerate a 3-connected unary context up to reflection of each two-site band."""

from itertools import product, combinations
import json


def cycle_in_augmented(n, edges, protected, forbidden=(4, 8)):
    graph = [set() for _ in range(n+1)]
    for x, y, length in edges:
        if length == 0:
            continue
        for _ in range(length-1):
            z = len(graph)
            graph.append({x})
            graph[x].add(z)
            x = z
        if x == y or y in graph[x]:
            return True
        graph[x].add(y)
        graph[y].add(x)
    apex = n
    marked = [i for i in range(len(graph)) if i != apex and i not in protected and len(graph[i]) == 2]
    for i in marked:
        graph[i].add(apex)
        graph[apex].add(i)
    limit = max(forbidden)
    for start in range(len(graph)):
        stack = [(start,1 << start,0)]
        while stack:
            v, used, length = stack.pop()
            if length+1 in forbidden and start in graph[v]:
                return True
            if length+1 < limit:
                for w in graph[v]:
                    if w > start and not (used >> w) & 1:
                        stack.append((w,used | (1 << w),length+1))
    return False


def band(h, left_internal, right_internal):
    # Its internal forced edges are a matching together with at most one hole.
    # Connectedness leaves only an edge, a path of two, or a path of three.
    for masks in product((1,2,3), repeat=h-2):
        masks = (3,) + masks + (3,)
        left = [i for i,x in enumerate(masks) if x & 1]
        right = [i for i,x in enumerate(masks) if x & 2]
        if left_internal and len(left) != 2 or right_internal and len(right) != 2:
            continue
        yield left,right


def skeletons():
    for q in (1,2,3):
        for sizes in product((2,3,4),repeat=q):
            if sum(h!=2 for h in sizes)>1:
                continue
            for parts in product(*(list(band(h,i>0,i+1<q)) for i,h in enumerate(sizes))):
                for flips in product((False,True),repeat=q-1):
                    edges, forced = [], set()
                    offset = 2
                    previous = None
                    for i,(h,(lx,rx)) in enumerate(zip(sizes,parts)):
                        left = [offset+x for x in lx]
                        right = [offset+x for x in rx]
                        for x in range(offset,offset+h-1):
                            forced.add(len(edges))
                            edges.append((x,x+1))
                        if previous is None:
                            edges.extend((0,x) for x in left)
                        else:
                            edges.extend(zip(previous,reversed(left) if flips[i-1] else left))
                        previous = right
                        offset += h
                    edges.extend((x,1) for x in previous)
                    yield offset,edges,forced


def placements(edges, forced, hole, g):
    flen = {3:3,4:2,6:3}.get(g)
    def step(i, weights, used):
        if i == len(edges):
            yield tuple(weights)
            return
        x,y=edges[i]
        if i==hole:
            options=(0,)
        elif i in forced:
            options=() if flen is None else (flen,)
        else:
            options=(1,2,3)
        for w in options:
            if w>1 and (x in used or y in used):
                continue
            yield from step(i+1,weights+[w],used|{x,y} if w>1 else used)
    yield from step(0,[],set())


def possible(n,edges,weights,hole,g):
    graph=[[] for _ in range(n)]
    for i,(x,y) in enumerate(edges):
        graph[x].append((y,i)); graph[y].append((x,i))
    residues=[set(),set()]
    stack=[(0,1,0,False)]
    while stack:
        x,used,value,uses=stack.pop()
        if x==1:
            residues[uses].add(value%g)
            if len(residues[uses])>1:
                return None
        else:
            for y,i in graph[x]:
                if not (used>>y)&1:
                    stack.append((y,used | (1<<y),value+weights[i],uses or i==hole))
    if not all(len(s)==1 for s in residues):
        return None
    u=next(iter(residues[0]))
    return u,(u-next(iter(residues[1])))%g


def generate():
    out=set()
    for n,edges,forced in skeletons():
        for hole,(hx,hy) in enumerate(edges):
            for g in range(3,9):
                for weights in placements(edges,forced,hole,g):
                    uv=possible(n,edges,weights,hole,g)
                    if uv is None:
                        continue
                    real=tuple((x,y,w) for (x,y),w in zip(edges,weights) if w)
                    if cycle_in_augmented(n,real,{0,1,hx,hy}):
                        continue
                    out.add((g,*uv,n,hx,hy,real))
    return sorted(out)


if __name__=="__main__":
    for g,u,v,n,hx,hy,edges in generate():
        print(json.dumps(dict(g=g,u=u,v=v,n=n,hole=[hx,hy],edges=edges)))
