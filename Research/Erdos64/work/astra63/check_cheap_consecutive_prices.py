"""Finite one-ear checks on labelled graphs. Python standard library only."""
from itertools import combinations,product
from random import Random
from collections import Counter

if not __debug__:
    raise RuntimeError("enable assertions")
rng = Random(825)
counts=Counter()


def through(g,x,y,trail):
    if x==y:
        yield trail
        return
    for v in g[x]:
        if v not in trail:
            yield from through(g,v,y,trail+(v,))


def conn(g,k):
    todo=set(range(len(g)))-{k}
    stack=[todo.pop()]
    while stack:
        for y in g[stack.pop()] & todo:
            todo.remove(y)
            stack.append(y)
    return not todo


def E(x,y):
    return min(x,y),max(x,y)


for n in range(3,7):
    possible=list(combinations(range(n),2))
    for k in range(n,len(possible)+1):
        for chosen in combinations(possible,k):
            adj=[set() for _ in range(n)]
            for x,y in chosen:
                adj[x].add(y)
                adj[y].add(x)
            if min(map(len,adj))<2 or not all(conn(adj,j) for j in range(n)):
                continue
            counts["two-connected inputs"]+=1
            d={e:rng.randint(1,40) for e in chosen}
            def price(path):
                return sum(d[E(x,y)] for x,y in zip(path,path[1:]))
            base=min(through(adj,0,1,(0,)),key=price)
            hits={E(x,y) for x,y in zip(base,base[1:])}
            todo=set(chosen)-hits
            for a,b in combinations(range(len(base)),2):
                for ear in through(adj,base[a],base[b],(base[a],)):
                    if any(v in base for v in ear[1:-1]):
                        continue
                    sub={E(x,y) for x,y in zip(ear,ear[1:])}
                    if sub&hits or not sub&todo:
                        continue
                    assert len(ear)-1+b-a>=3
                    fresh=base[:a]+ear+base[b+1:]
                    assert len(set(fresh))==len(fresh)
                    assert price(fresh)<=price(base)+price(ear)+price(base[a:b+1])
                    for x,y in sub&todo:
                        counts["old ends on path "+str((x in base)+(y in base))]+=1
                    todo-=sub
            assert not todo

for k in range(1,10):
    for _ in range(40):
        t=rng.randrange(k+2)
        a=[rng.randrange(2,80) for _ in range(k)]
        menus=[(x,x+1) for x in a]
        values={t+sum(row) for row in product(*menus)}
        assert values==set(range(t+sum(a),t+sum(a)+k+1))
        counts["serial intervals"]+=1
for label in sorted(counts):
    print(label,counts[label])
print("Local tests only")
