"""Test the only partial matchings left by the zero-repair equality argument."""
from itertools import product


def check(gaps, first_hole_on_top, longs):
    # Two descending two-site blocks. Each contains one omitted site, on opposite rails.
    rails = [[],[]]
    rungs = []
    location = [0,0]
    def singleton():
        for j in range(2):
            location[j] += 1
        rungs.append((*location,1))
    for i in range(2):
        if gaps[i]:
            singleton()
        location[:] = [x+1 for x in location]
        a,b = location
        t = 1 + int((i == 0) == first_hole_on_top)
        u = 3-t
        rungs.extend([(a,b+u,longs[i]),(a+t,b,3-longs[i])])
        location[:] = [a+t,b+u]
    if gaps[2]:
        singleton()
    if any(abs(x-y) > w for x,y,w in rungs):
        return None
    d = location[0]+1
    assert location[1]+1 == d
    # Ordinary, unweighted graph including every subdivision vertex.
    g = [set() for _ in range(2*d)]
    def edge(a,b):
        assert b != a and b not in g[a]
        g[b].add(a)
        g[a].add(b)
    for row in range(2):
        rails[row] = [0, *range(1+row*(d-1),1+(row+1)*(d-1)),2*d-1]
        for a,b in zip(rails[row],rails[row][1:]):
            edge(a,b)
    for x,y,w in rungs:
        row = [rails[0][x]]
        if w == 2:
            row.append(len(g))
            g.append(set())
        row.append(rails[1][y])
        for a,b in zip(row,row[1:]):
            edge(a,b)
    def paths(v, used, length):
        if v == 2*d-1:
            yield length
        else:
            for w in g[v]-used:
                yield from paths(w, used|{w}, length+1)
    def dyadic_cycle(start,v,used):
        for w in g[v]:
            if w == start and len(used)>=4 and len(used)&(len(used)-1)==0:
                return True
            if w > start and w not in used and dyadic_cycle(start,w,used|{w}):
                return True
        return False
    b = max(paths(0,{0},0))
    has_cycle = any(dyadic_cycle(v,v,{v}) for v in range(len(g)))
    assert b>2*d or has_cycle, (gaps,first_hole_on_top,longs,rungs,d)
    return d,b,has_cycle


if __name__ == '__main__':
    for d in range(6,10):
        rows = [row for gaps in product(range(2),repeat=3)
                for side in (False,True) for w in product((1,2),repeat=2)
                if (row := check(gaps,side,w)) and row[0] == d]
        print(d, 'geometric cases',len(rows),'narrow',sum(b<=2*d for _,b,_ in rows))
