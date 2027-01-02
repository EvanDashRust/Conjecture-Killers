"""Run python -B shared_jump_actual_check.py. Pure standard library."""
from itertools import combinations, product


def matching():
    # Left indices are separated start bins. All right indices are different
    # physical sites even when they lie in the same limiting bin.
    pairs = list(product(range(4), range(3)))
    graphs = orders = 0
    for mask in range(1 << len(pairs)):
        E = [e for i,e in enumerate(pairs) if mask >> i & 1]
        for k in range(3,-1,-1):
            lists = [M for M in combinations(E,k)
                     if len({a for a,b in M}) == len({b for a,b in M}) == k]
            if lists:
                break
        for M in lists:
            starts = {a for a,b in M}
            targets = {b for a,b in M}
            assert all(y in targets for x,y in E if x not in starts)
            orders += 1
        graphs += 1
    print("Separated-start graphs", graphs, "maximum lists", orders)


def crossing():
    trials = 0
    for conflicts in product(range(-1,5), repeat=2):
        assert len(set(range(5))-set(conflicts)) >= 3
    for g in (1000,10000,100000):
        for a,b in product((0,1), repeat=2):
            for i,j in product((1,2,3,4), repeat=2):
                p = [0]
                for k in range(4):
                    gap = (i,j)[k%2]*g//100 if k in (2*a,1+2*b) else 1
                    p.extend([2*(k+1)*g, 2*(k+1)*g+gap])
                n = 10*g
                edges = ((1,6),(2,5),(3,8),(4,7))
                for costs in product((1,2,3),repeat=4):
                    stops = (1,6,7,4,5,2,3,8)
                    runs = [(0,p[1]), (p[8],n)]
                    new, paid = [], []
                    for k,(u,v) in enumerate(zip(stops,stops[1:])):
                        if k % 2:
                            runs.append(tuple(sorted((p[u],p[v]))))
                        else:
                            idx = edges.index(tuple(sorted((u,v))))
                            new.extend((idx,t) for t in range(costs[idx]-1))
                            paid.append(costs[idx])
                    assert len(new) == len(set(new))
                    for (x,y),(u,v) in combinations(runs,2):
                        assert y < u or v < x
                    price = sum(paid) + sum(y-x for x,y in runs)
                    save = sum(p[t+1]-p[t] for t in range(1,9,2))-sum(costs)
                    assert n-price == save and 0 < save < g
                    trials += 1
    print("Two-versus-five conflict placements",36,"four-jump lifts",trials)


def exits():
    cases = 0
    g = 64
    for n in (3*g,4*g,5*g):
        for a,b in ((2,n-5),(6,n-3),(7,n-1)):
            for x in range(g,n-g,7):
                for y in range(x+1,min(x+20,n-g+1)):
                    path = [-1,n+1] + list(range(x,a-1,-1))
                    path += [n+2] + list(range(b,y-1,-1)) + [n+3,-2]
                    assert len(path) == len(set(path))
                    assert 0 not in path and n not in path
                    assert n-g < len(path)-1 < n
                    cases += 1
    print("Third-label paths with two true internal landing tips",cases)


if __name__ == "__main__":
    matching()
    crossing()
    exits()
