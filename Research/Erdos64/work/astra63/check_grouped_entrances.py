"""Verify grouped path recovery using actual terminal walks."""
from itertools import product, combinations
from collections import Counter

assert __debug__
totals = Counter()


def partitions(n, cap, items=(), highest=-1):
    if not n:
        yield items
    else:
        for i in range(highest+2):
            if items and items[-1]==i or items.count(i)>=cap:
                continue
            yield from partitions(n-1,cap,items+(i,),max(highest,i))


def check(chains,marks):
    # Use negative names for terminals and nonnegative for identified patches.
    edges = []
    labels = {}
    degree = Counter()
    capacity = Counter()
    for r, (w,j) in enumerate(zip(chains,marks)):
        v = [-2*r-1]+list(w)+[-2*r-2]
        i = len(edges)
        for z,g in enumerate(w):
            labels[g,i+z] = (r,z,0)
            labels[g,i+z+1] = (r,z,int(z==j))
            capacity[g] += 1+(z==j)
        edges.extend(zip(v,v[1:]))
    adj = {}
    for i,(x,y) in enumerate(edges):
        adj.setdefault(x,[]).append((i,y))
        adj.setdefault(y,[]).append((i,x))
        degree[x]+=1
        degree[y]+=1
    k = max(capacity.values())
    assert max(degree.values())<=2*k
    totals["walk families"]+=1
    if any(len(set(w))!=len(w) for w in chains):
        totals["self-return families"]+=1
    options = set()

    def step(path, last, change):
        x = path[-1]
        if x<0 and len(path)>1:
            assert change
            options.add(frozenset(path))
            totals["terminal routes"]+=1
            return
        for e,y in adj[x]:
            if y not in path:
                step(path+[y],e,change or (x>=0 and labels[x,e]!=labels[x,last]))
    for t in adj:
        if t<0:
            step([t],None,False)
    # Independent set packing on the vertices of recovered routes.
    def pack(q,need):
        if not need:
            return True
        for i,x in enumerate(q):
            if pack([b for b in q[i+1:] if b.isdisjoint(x)],need-1):
                return True
        return False
    target = (len(chains)+k-1)//k
    assert pack(list(options),target)
    if target>1:
        totals["multiple required"]+=1


for lengths in [(1,),(2,),(3,),(3,3),(2,3,2),(2,2,2,2)]:
    for w in partitions(sum(lengths),3):
        shapes = []
        first = 0
        for size in lengths:
            shapes.append(w[first:first+size])
            first+=size
        for marks in product(*[range(x) for x in lengths]):
            if len({q[j] for q,j in zip(shapes,marks)})==len(marks):
                check(shapes,marks)
for k in sorted(totals):
    print(k,totals[k])
print("All recoveries verified")


def path_list(E,u,v):
    steps = {}
    for a,b in E:
        steps.setdefault(a,set()).add(b)
        steps.setdefault(b,set()).add(a)
    def gen(p):
        if p[-1]==v:
            yield p
        else:
            for y in sorted(steps.get(p[-1],())):
                if y not in p:
                    yield from gen(p+[y])
    return list(gen([u]))


E = [(a+i,a+(i+1)%6) for a in (0,6) for i in range(6)]
E += [(12,0),(13,3),(1,6),(2,14),(14,7)]
routes = path_list(E,12,13)
sizes = sorted(len(p)-1 for p in routes)
cycles = set()
for i,(x,y) in enumerate(E):
    cycles.update(len(p) for p in path_list(E[:i]+E[i+1:],x,y))
    assert any(any({a,b}=={x,y} for a,b in zip(p,p[1:])) for p in routes)
assert cycles == {5,6,9,13}
assert sizes==[5,5,8,12]
grouped = [(15,i) for i in range(3)] + [(16,i) for i in range(6,9)]
grouped += [(12,0),(13,0),(1,6),(2,14),(14,7)]
assert path_list(grouped,12,13)==[[12,0,13]]
print("Two-hexagon cycles",sorted(cycles),"terminal lengths",sizes,"grouped",[2])
