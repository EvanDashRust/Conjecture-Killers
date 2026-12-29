"""Independent checks for even_word and six_ports."""
from itertools import product
from random import Random
rng = Random(6400007)


def matchings(v):
    if not v:
        yield ()
        return
    for x in v[1:]:
        for a in matchings([y for y in v[1:] if y != x]):
            yield ((v[0],x),)+a


def connected(vertices,edges):
    reached = {next(iter(vertices))}
    while True:
        n = len(reached)
        for i,j in edges:
            if i in reached or j in reached:
                reached.update((i,j))
        if len(reached)==n:
            return n==len(vertices)


def six():
    rows = [((1,5),(3,6),(2,4)), ((1,2),(3,4),(5,6)),
            ((1,2),(4,5),(3,6)), ((3,4),(1,5),(2,6))]
    distribution = [0]*5
    for ext in matchings(list(range(1,7))):
        distribution[sum(connected(set(range(1,7)), ext+q) for q in rows)] += 1
    assert distribution[0]==0 and sum(distribution)==15
    for h in (0,1):
        ports = {1:(0,0),2:(1,0),3:(h,7),4:(1-h,7),5:(0,2),6:(h,5)}
        graph = {(i,j):[] for i in range(2) for j in range(8)}
        for i,j in graph:
            for y in ((i,j+1),(i,j-1),(1-i,j)):
                if y in graph and (y[0]==i or j in (1,3,4,6)):
                    graph[i,j].append(y)

        def walk(a,b,allowed,prefix,used):
            if a==b:
                yield prefix,used
                return
            for v in graph[a]:
                if v not in allowed or v in prefix or (v in ports.values() and v!=b):
                    continue
                yield from walk(v,b,allowed,prefix|{v},used or v[0]!=a[0])

        def route(q,allowed,used):
            if not q:
                return used
            a,b = map(ports.get,q[0])
            if not {a,b} <= allowed:
                return False
            return any(route(q[1:],allowed-p,u)
                       for p,u in walk(a,b,allowed,{a},used))
        assert all(route(q,set(graph),False) for q in rows)
    print("exterior matching counts by number of joining rows", distribution)


def enumerate_word(n, fixed, slots):
    m = sum(map(len,slots))
    successes = even = most = 0
    for mask in range(1<<m):
        seq, edges = [], []
        parity = [0]*n
        i = 0
        for j,a in enumerate(fixed):
            here = a
            for x,y in slots[j]:
                if mask>>i&1:
                    edges.append((here,x))
                    seq.append((x,y))
                    parity[x] ^= 1
                    parity[y] ^= 1
                    here = y
                i += 1
            edges.append((here,fixed[(j+1)%len(fixed)]))
        if any(parity):
            continue
        even += 1
        if connected(set(range(n)),edges):
            most = max(most,len(seq))
            successes += 1
        else:
            choice = next(c for c in range(1, 1<<(n-1))
                          if not any(((c>>x)^(c>>y))&1 for x,y in edges))
            signed = [(choice>>x)&1 for x,y in seq
                      if ((choice>>x)^(choice>>y))&1]
            assert signed and all(a!=b for a,b in zip(signed,signed[1:]+signed[:1]))
    return even,successes,most


def words():
    cases = even = split = 0
    for n in range(2,9):
        for _ in range(180):
            fixed = list(range(n))*2
            rng.shuffle(fixed)
            slots = [[] for x in fixed]
            for j in range(rng.randrange(4,11)):
                slots[rng.randrange(len(slots))].append((rng.randrange(n),rng.randrange(n)))
            u,v,x = enumerate_word(n,fixed,slots)
            even += u
            split += u-v
            cases += 1
    print("word cases, even subgraphs, necessarily alternating cuts", cases, even, split)
    assert split > 0


def orientation():
    cases = 0
    for n in range(3,16):
        worst = 0
        for bits in product(range(2),repeat=n):
            # Count alternating selected subsequences including empty.
            v = [0,0]
            for b in bits:
                v[b] += 1+v[1-b]
            worst = max(worst,1+sum(v))
            cases += 1
        assert worst*8**(n//3) <= (2**n)*7**(n//3)
    print("all direction strings for 3 through 15 slots", cases)


if __name__ == "__main__":
    six()
    words()
    orientation()
