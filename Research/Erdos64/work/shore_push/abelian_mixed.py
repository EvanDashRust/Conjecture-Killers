"""Branch on identifications of a physical dyadic in abelian covers of K3,3-e."""
from collections import Counter, deque
from functools import cache
from itertools import combinations
import json
from pathlib import Path


ZERO = (0, 0, 0)
# The first five oriented edges form a spanning tree.
TREE = [(0, 4), (0, 5), (1, 4), (1, 3), (2, 3)]
CHORDS = [(1, 5), (2, 4), (2, 5)]
ADJ = [[] for _ in range(6)]
for x, y in TREE + CHORDS:
    label = tuple(int(e == (x, y)) for e in CHORDS)
    ADJ[x].append((y, label))
    ADJ[y].append((x, tuple(-v for v in label)))


def normal_form(rows):
    rows = [list(r) for r in rows if any(r)]
    piv = 0
    for i in range(3):
        while True:
            hits = [k for k in range(piv, len(rows)) if rows[k][i]]
            if not hits:
                break
            k = min(hits, key=lambda j: abs(rows[j][i]))
            rows[piv], rows[k] = rows[k], rows[piv]
            if rows[piv][i] < 0:
                rows[piv] = [-a for a in rows[piv]]
            for j in range(piv+1, len(rows)):
                q = rows[j][i] // rows[piv][i]
                rows[j] = [x-q*y for x,y in zip(rows[j],rows[piv])]
            if not any(row[i] for row in rows[piv+1:]):
                for j in range(piv):
                    q = rows[j][i] // rows[piv][i]
                    rows[j] = [x-q*y for x,y in zip(rows[j],rows[piv])]
                piv += 1
                break
    return tuple(tuple(r) for r in rows[:piv])


@cache
def reduce_voltage(lattice, vector):
    for r in lattice:
        i = next(j for j,x in enumerate(r) if x)
        q = vector[i] // r[i]
        if q:
            vector = tuple(x-q*y for x,y in zip(vector,r))
    return vector


def difference(a,b):
    return tuple(x-y for x,y in zip(a,b))


def witness(lattice, budget, lengths=(4,8,16,32)):
    @cache
    def neighbors(v):
        x,h = v
        return tuple((y,reduce_voltage(lattice,tuple(a+b for a,b in zip(h,t)))) for y,t in ADJ[x])

    def words(start,length):
        origin=(start,ZERO)
        distances={origin:0}
        todo=deque([origin])
        while todo:
            v=todo.popleft()
            if distances[v]>=length//2:
                continue
            for w in neighbors(v):
                if w not in distances:
                    distances[w]=distances[v]+1
                    todo.append(w)
        path=[origin]
        visited={origin}
        def visit():
            v=path[-1]
            remaining=length-len(path)+1
            if remaining==1:
                if origin in neighbors(v) and path[1][0]<v[0]:
                    yield list(path)
                return
            for w in neighbors(v):
                if w in visited:
                    continue
                if remaining-1<=length//2 and distances.get(w,length)>remaining-1:
                    continue
                path.append(w)
                visited.add(w)
                yield from visit()
                visited.remove(w)
                path.pop()
        yield from visit()

    best=None
    for length in lengths:
        num=0
        for start in (v for v in (1,2,4,5,0,3) if ADJ[v]):
            for path in words(start,length):
                diffs={difference(u[1],v[1]) for u,v in combinations(path,2) if u[0]==v[0]}
                children={normal_form(lattice+(d,)) for d in diffs}
                assert lattice not in children
                score=len(children)
                if best is None or score<best[0]:
                    best=(score,[z[0] for z in path],children)
                num+=1
                if not score or num>=budget:
                    break
            if best and (best[0]==0 or num>=budget):
                break
        if best:
            break
    neighbors.cache_clear()
    return best


def run():
    root=()
    seen={}
    todo=[root]
    while todo:
        lattice=todo.pop()
        if lattice in seen:
            continue
        hit=witness(lattice,32)
        if hit is None:
            print('survivor through 32',lattice,flush=True)
            seen[lattice]=(None,[])
        else:
            _,word,children=hit
            seen[lattice]=(word,sorted(children))
            todo.extend(sorted(children,reverse=True))
        if len(seen)%100==0:
            print('processed',len(seen),'queued',len(todo),flush=True)
    out=[dict(lattice=k,word=w,children=c) for k,(w,c) in sorted(seen.items())]
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('nodes',len(out),'lengths',Counter(len(r['word'] or []) for r in out))


if __name__=='__main__':
    run()
