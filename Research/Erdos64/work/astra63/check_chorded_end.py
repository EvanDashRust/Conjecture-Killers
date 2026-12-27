"""Check the alternate endpoint proof, using the unoptimized loopless survivors.
Use with check_hexagon_parallel.py and check_chorded_hexagons.py.
"""
from collections import Counter, defaultdict
from itertools import product
from check_chorded_hexagons import old, pure_rows, q, M


def classify(row):
    odd = {x.age for u,x in zip(old.ORDINARY,row) if x.age >= 2 and
           (x.z+int(q(u)=='2')+int(x.j=='2'))%2}
    assert odd
    data = tuple((x.age, x.t, x.f) for x in row)
    # Reflect the terminal if needed. All t values below are in the old sites.
    choice = min(data, data[::-1])
    one = {x.f for x in row if x.age == 1}
    if min(x.age for x in row) >= 3:
        l = min(x.age for x in row)
        assert l % 2 == 1
        assert max(x.age for x in row) >= 6
        assert next(x.f for x in row if x.age == l) == 5
        socket, = [u for u,x in zip(old.ORDINARY,row) if x.age == l]
        assert q(socket) == ('1' if l % 4 == 3 else '2')
        assert odd == set(range(l,l+4))
        return 'far'
    if one == {3,4}:
        assert choice[0] == (1,1,4) and choice[2] == (1,1,3)
        assert choice[3] in ((2,2,1), (2,2,5))
        return 'A'
    if one == {5}:
        assert choice == ((3,1,3), (2,1,4), (1,2,5), (4,2,3))
        assert {3,4} <= odd
        return 'B'
    assert one <= {3}
    assert all(x.t==2 for x in row if x.age==1)
    assert any(x.age == 2 and x.f == 3 and x.t == 1 and q(u)=='2'
               for u,x in zip(old.ORDINARY,row))
    assert max(x.age for x in row) >= 5
    assert min(odd) >= 3 and any(i+1 in odd or i+2 in odd for i in odd)
    return 'Z'


def local_routes(t1, f2):
    # Number v, x1, x2, x3 with offsets 0,10,20,30.
    g = defaultdict(set)
    def add(x,y):
        assert x != y and y not in g[x]
        g[x].add(y)
        g[y].add(x)
    for i in range(3 if t1 == 1 else 4):
        for j in range(6):
            add(10*i+j, 10*i+(j+1)%6)
    add(0,10)
    add(10+t1,20)
    if t1 == 1:
        add(1,14)
        add(4,13)
        add(5,20+f2)
    else:
        assert f2 == 4
        add(4,15)
        add(2,24)
        add(21,30)
        add(1,33)
    assert max(map(len,g.values())) <= 3

    def menu(end):
        start = 10+2*t1
        assert len(g[end]) == len(g[start]) == 2
        values = set()
        def walk(path):
            if path[-1] == end:
                values.add(len(path))  # internal edges plus one
                return
            for w in g[path[-1]]-set(path):
                walk(path+(w,))
        walk((start,))
        return values

    far = 22 if t1 == 1 else 31
    expected = ({5}|set(range(7,17))) if t1 == 1 else set(range(7,23))
    assert expected <= menu(far)
    tests = 0
    for end in sorted(v for v in g if v>=20 and len(g[v])==2 and v!=far):
        for closing in ([0], M['a'], M['r']):
            values = {x+y for x,y in product(menu(end),closing)}
            assert values & {4,8,16,32}, (end, closing, values)
            tests += 1
    print("Head",t1,f2,"far values",sorted(menu(far)),"short tests",tests)


def main():
    counts = Counter(map(classify, pure_rows()))
    assert counts == {'far': 52, 'Z': 822, 'A': 12, 'B': 2}
    print("Pure row families before any tie-break",sorted(counts.items()))
    for t1,f2 in ((1,1),(1,5),(2,4)):
        local_routes(t1,f2)
    print("All endpoint checks passed.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
