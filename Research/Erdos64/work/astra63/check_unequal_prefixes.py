"""Check actual tracks in the common-prefix restoration."""
from collections import Counter
from random import Random


def edge(x,y):
    return tuple(sorted((x,y)))


def check(test,rng):
    k = rng.randrange(1,19)
    h = rng.randrange(3,15)
    d = rng.randrange(1,h)
    V = {}
    owner = {}
    U = {}
    E = set()
    W = set()
    active = set()
    def attach(path):
        E.update(edge(a,b) for a,b in zip(path,path[1:]))
    for i in range(k):
        V[i] = [(i,j) for j in range(h+1)]
        W.add((i,0))
        a,b = sorted(rng.sample(range(d,h+1),2))
        mid = [(i,-j) for j in range(1,rng.randrange(1,11))]
        U[i] = [(i,a)] + mid + [(i,b)]
        for v in mid:
            owner[v] = i
        attach(U[i])
        # If consecutive along V, require a proper detour
        # or permit a longer bypass, never a duplicated edge.
        if not mid and b-a==1:
            mid = [(i,-1)]
            owner[(i,-1)] = i
            U[i] = [(i,a)] + mid + [(i,b)]
            attach(U[i])
        tail = rng.randrange(len(U[i])-1)
        active.add(edge(*U[i][tail:tail+2]))

    # Each intersection uses one site on a marker path. Space by
    # at least one private edge-vertex to preserve simplicity.
    inserts = {i:[] for i in range(k)}
    rest = list(owner)
    rng.shuffle(rest)
    for v in rest:
        if rng.randrange(4):
            i = rng.choice([rng.randrange(k),owner[v],rng.randrange(k)])
            inserts[i].append(v)
    requests = {}
    first = {}
    nohit = []
    for i in range(k):
        for j,v in enumerate(inserts[i]):
            V[i] += [(i,h+j+1),v]
        V[i].append((i,h+len(inserts[i])+1))
        W.add(V[i][-1])
        attach(V[i])
        trail = V[i]
        j = next((j for j,v in enumerate(trail) if v in owner and
                  owner[v] != i),len(trail)-1)
        last = max(t for t in range(j) if trail[t] in U[i])
        idx = U[i].index(trail[last])
        q = next(t for t in range(len(U[i])-1)
                 if edge(*U[i][t:t+2]) in active)
        if q < idx:
            stub = U[i][:idx+1]
        else:
            stub = U[i][idx:][::-1]
        path = trail[:trail.index(stub[0])] + stub + trail[last+1:j+1]
        assert len(path) == len(set(path))
        first[i] = path
        if j == len(trail)-1:
            nohit.append(path)
        else:
            receiver = owner[path[-1]]
            requests.setdefault(receiver,[]).append(i)
            test["foreign stops"] += 1
        test["last hit interior"] += int(trail[last] in owner)

    def verify(paths):
        seen = set()
        for path in paths:
            assert len(path)-1 >= d
            assert {path[0],path[-1]} == set(path)&W
            assert len(path) == len(set(path)) and seen.isdisjoint(path)
            seen.update(path)
            edges = {edge(a,b) for a,b in zip(path,path[1:])}
            assert edges <= E and edges & active
            test["verified paths"] += 1
    verify(nohit)
    bit = [rng.randrange(2) for _ in range(k)]
    paths = []
    for j,arrivals in requests.items():
        if not bit[j]:
            continue
        incoming = sorted([i for i in arrivals if not bit[i]],
                          key=lambda i:U[j].index(first[i][-1]))
        if len(incoming)==1:
            left = first[incoming[0]]
            q = U[j].index(left[-1])
            idx = V[j].index(U[j][0])
            paths.append(left + U[j][:q][::-1] + V[j][:idx][::-1])
            test["single extended"] += 1
        else:
            for a,b in zip(incoming[::2],incoming[1::2]):
                start = U[j].index(first[a][-1])
                end = U[j].index(first[b][-1])
                paths.append(first[a]+U[j][start+1:end]+first[b][::-1])
                test["paired"] += 1
    verify(paths)
    # Choosing the better of the no-hit list and the blue list.
    q = sum(map(len,requests.values()))
    assert max(12*len(nohit),q)*100 >= 4*k*12


if __name__ == "__main__":
    stats = Counter()
    rng = Random(641234)
    for _ in range(8000):
        check(stats,rng)
    print("common prefixes in 8000 trials",sorted(stats.items()))
