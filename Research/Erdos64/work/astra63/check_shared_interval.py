"""A shared interval between two short approaches. See shared_interval.md."""
from functools import lru_cache
from small_matching import add, lengths, pairs
from check_tight_chart import moves


def solve(D, f):
    forbidden = (2, 5, 6) if D == 7 else (4, 5)
    floors = {(i, j): D-f[i]-f[j] for i, j in pairs}

    def valid(g):
        for u, v in ((0,1), (2,3)):
            if any(d in forbidden for d in lengths(g,u,v,limit=6)):
                return False
        for (i,j), floor in floors.items():
            for d in lengths(g,i,j):
                if d<floor or d>12:
                    return False
        return True

    def direct(g,i,j):
        low = 2 if (i,j) in ((0,1),(2,3)) or j in g[i] else 1
        for t in range(low,13):
            if any(d+t in (4,8) for d in lengths(g,i,j,limit=7)):
                continue
            if valid(add(g, ((i,j),(t,)))):
                yield t

    def jump(g,i,j):
        low = 2 if (i,j) in ((0,1),(2,3)) or j in g[i] else 1
        high = 12
        bad = {l-d for d in lengths(g,i,j,limit=7) for l in (4,8)}
        for u, v in ((0,1), (2,3)):
            bad.update(l-d for d in lengths(g,u,v,jump=(i,j)) for l in forbidden)
        for (s,t), floor in floors.items():
            for d in lengths(g,s,t,jump=(i,j)):
                low, high = max(low,floor-d), min(high,12-d)
        return (d for d in range(low,high+1) if d not in bad)

    seen = set()
    queries = 0
    def visit(g):
        nonlocal queries
        if g in seen:
            return
        seen.add(g)
        assert valid(g)

        @lru_cache(None)
        def options(i,j):
            nonlocal queries
            queries += 1
            result = tuple(direct(g,i,j))
            assert result == tuple(jump(g,i,j))
            return result
        minimum = None
        for i,row in enumerate(g):
            if len(row) < 3-(i<4):
                choices = list(moves(g,i,options))
                if not choices:
                    return
                if minimum is None or len(minimum)>len(choices):
                    minimum = choices
        assert minimum is not None, g
        for move in minimum:
            visit(add(g, move))

    legs = [(0,2), (1,2), (1,3)]
    assert sum(floors[e] for e in legs) == 12
    initial = add(((),)*4,*[(e,(floors[e],)) for e in legs])
    if valid(initial):
        visit(initial)
    return len(seen), queries, max(map(len,seen), default=0)


if __name__ == '__main__':
    assert __debug__
    for D,f in [(7,(1,2,1,2)),(7,(2,1,2,1)),(8,(2,2,2,2))]:
        print(D, ''.join(map(str,f)), *solve(D,f), flush=True)
