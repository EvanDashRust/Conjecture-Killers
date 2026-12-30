"""Pairing and parity controls for a terminal piercing of a short menu."""
from itertools import combinations, permutations, product
from random import Random


def possible(p, boundary, i):
    n = len(p)
    ports = [a for a, live in enumerate(boundary) if live]
    out = {}
    for side in range(2):
        for mask in range(1 << n):
            if mask & (1 << i):
                continue
            used = {u for u in range(n) if mask >> u & 1}
            parent = list(range(n+5))
            def root(a):
                while parent[a] != a:
                    a = parent[a]
                return a
            ends = []
            for k, order in enumerate((range(n), p)):
                path = ([n+2*k] if boundary[2*k] else [])
                path += [u for u in order if u in used or (side == k and u == i)]
                path += ([n+2*k+1] if boundary[2*k+1] else [])
                if len(path) % 2:
                    break
                ends.extend(zip(path[::2], path[1::2]))
            else:
                for a, b in ends:
                    a, b = root(a), root(b)
                    if a == b:
                        break
                    parent[a] = b
                else:
                    key = next(a for a in ports if root(a+n) == root(i))
                    out.setdefault(key, set()).add((side, tuple(k+1 for k in sorted(used))))
    return out


def table():
    p = (0,2,3,4,1)
    rows = [(0,1,(),(1,2,3)), (0,2,(1,5),(1,3,5)),
            (1,2,(2,3),(2,)), (1,3,(1,2),(1,)),
            (2,0,(1,3,5),(1,2)), (2,1,(1,),(1,2,3,5)),
            (3,0,(5,),(2,3)), (3,1,(1,),(1,2))]
    controls = 0
    for gap, u, links, others in rows:
        bounds = [k != gap for k in range(4)]
        matchings = possible(p,bounds,3)
        assert (0,links) in matchings[u]
        assert (1,others) in matchings[u]
        for w in range(2,82,2):
            for a,b in ((1,w-1),(w-1,1)):
                assert ((len(links)-len(others))*w + a-b) % 4 == 2
                controls += 1
    print("pierced table, layouts and residue controls",2*len(rows),controls)


def gap_choice():
    def matchings(L):
        if not L:
            yield []
            return
        i,*rest = L
        for j in rest:
            for others in matchings([v for v in rest if v!=j]):
                yield [(i,j)]+others
    count = 0
    k = 6
    for pairs in matchings(list(range(2*k))):
        valid = False
        for a,b in pairs:
            for t in range(2*k+1):
                if t<=a:
                    removed = [range(t,a)]
                elif t>b:
                    removed = [range(b+1,t)]
                else:
                    removed = [range(a+1,t), range(t,b)]
                max_left = max(sum(i not in gap and j not in gap and i!=a
                                   for i,j in pairs) for gap in removed)
                if max_left < k//4:
                    break
            else:
                valid = True
                break
        assert valid
        count += 1
    print("six-pair orders with a universal sacrificial gap choice", count)


def turned_path():
    rng = Random(20261230)
    count = 0
    for _ in range(4000):
        n = 32
        p = rng.randrange(1,32)*2
        X, Y = [], []
        for positions in (X,Y):
            w = rng.randrange(4)
            for t in range(n):
                positions.append(w)
                w += 4*rng.randrange(1,50)
        l,i,k,j,r = sorted(rng.sample(range(n),5))
        C0 = 2+2*p+X[i]-X[j]
        C1 = 4*p+X[i]-Y[j]+Y[k]-X[k]
        assert (C1-C0)%4 == 2
        for mode in (0,1):
            total = 1
            trace = [('u',i), (0,i)]
            def add(a,b):
                nonlocal total
                prior,at = trace[-1]
                if a!=prior:
                    assert b==at
                    total+=p
                else:
                    cur = (X,Y)[a]
                    assert abs(at-b)==1
                    total+=abs(cur[at]-cur[b])
                trace.append((a,b))
            for s in range(i-1,l-1,-1):
                add(0,s)
            add(1,l)
            delta = 0
            s = l
            while s < k:
                if i<s and s+1<k and rng.randrange(2):
                    a=rng.randrange(s+1,k)
                    add(0,s)
                    for u in range(s+1,a+1):
                        add(0,u)
                    add(1,a)
                    delta+=2*p+X[a]-X[s]-Y[a]+Y[s]
                    s=a
                s+=1
                add(1,s)
            if mode:
                add(0,k)
            for v in range(k+1,r+1):
                add(1-mode,v)
            add(mode,r)
            for v in range(r-1,j-1,-1):
                add(mode,v)
            total+=p-1 if mode else 1
            trace.append(('u',j))
            assert len(trace)==len(set(trace))
            assert delta%4==0
            assert total==X[r]-X[l]+Y[r]-Y[l]+(C0,C1)[mode]+delta
            count+=1
    print("variable-cost two-sweep routes and fourth residues",count)


if __name__ == "__main__":
    assert __debug__
    table()
    gap_choice()
    turned_path()
