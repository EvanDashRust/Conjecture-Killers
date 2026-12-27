"""Independent controls for tight incidence with two free columns.
Run with assertions. Only the zero-high lemma needs a finite check.
"""
from itertools import combinations, product
from collections import Counter


def three_space():
    # Nonzero vectors of F_2^4. Each pair determines its line.
    lines = [(u, v, u ^ v) for u in range(1, 16) for v in range(u+1, 16)
             if u ^ v > v]
    assert len(lines) == 35
    a, b = (1, 2, 3), (1, 4, 5)
    other = [l for l in lines if l not in (a,b)]
    # Literally walk the old bipartite incidence graph.
    from_point = [set() for _ in range(16)]
    seen = Counter()

    def add(line):
        for x in line:
            from_point[x].add(line)

    def remove(line):
        for x in line:
            from_point[x].remove(line)

    def allowed(line):
        if any(len(from_point[x]) >= 3 for x in line):
            return False
        for x, y in combinations(line, 2):
            for first in from_point[x]:
                for u in first:
                    if u in (x, y):
                        continue
                    for middle in from_point[u]:
                        if middle == first:
                            continue
                        for v in middle:
                            if v in (x, y, u):
                                continue
                            if from_point[y].intersection(from_point[v]) - {first, middle}:
                                return False
        return True

    def rec(candidates, size):
        seen[size] += 1
        if size == 11:
            raise AssertionError("eleven compatible lines")
        can = [line for line in candidates if allowed(line)]
        for i, line in enumerate(can):
            if size + len(can) - i < 11:
                break
            add(line)
            rec(can[i+1:], size+1)
            remove(line)

    add(a)
    add(b)
    rec(other, 2)
    print("Point-line DFS nodes", sorted(seen.items()))

    # Independently list conflicts by cyclic orders of four lines.
    masks = sorted(sum(1 << v for v in line) for line in lines)
    fixed = tuple(masks.index(sum(1 << v for v in line)) for line in (a,b))
    bad = []
    for u,v,w,z in combinations(range(35), 4):
        m = sum(1 << x for x in (u,v,w,z))
        if masks[u] & masks[v] & masks[w] & masks[z]:
            bad.append(m)
            continue
        for a1,a2,a3,a4 in ((u,v,w,z), (u,v,z,w), (u,w,v,z)):
            pts = {masks[i] & masks[j] for i,j in
                   ((a1,a2),(a2,a3),(a3,a4),(a4,a1))}
            if 0 not in pts and len(pts) == 4:
                bad.append(m)
                break
    # For each candidate, list the earlier choices that forbid it.
    order = list(fixed) + sorted((i for i in range(35) if i not in fixed),
                                 key=lambda i: (-(masks[i] & 62).bit_count(), -masks[i]))
    need = [set() for _ in range(35)]
    for m in bad:
        rest = [j for j,i in enumerate(order) if m >> i & 1 and j >= 2]
        need[rest[-1]].add(sum(1 << i for i in rest[:-1]))
    n = 0

    def branch(j, chosen, count):
        nonlocal n
        n += 1
        assert count < 11
        if count + 35 - j < 11:
            return
        if all(chosen & earlier != earlier for earlier in need[j]):
            branch(j+1, chosen | (1 << j), count+1)
        branch(j+1, chosen, count)

    branch(2,0,2)
    print("Four-line conflicts",len(bad),"binary decisions",n,"no eleven-set")


def one_high():
    # All translated diameter-two subsets of the four-cube.
    weight = int.bit_count
    good = []
    def pack(chosen,tail):
        good.append(chosen)
        for i,w in enumerate(tail):
            pack(chosen+(w,),[v for v in tail[i+1:] if weight(v^w)<=2])
    pack((0,),[v for v in range(1,16) if weight(v)<=2])
    # A profile keeps the point loads from marked edges, omitting isolates.
    profiles=set()
    types=Counter()
    for row in good:
        edges=[(x,y,x^y) for x,y in combinations(row,2) if weight(x^y)==1]
        for k in range(2,len(edges)+1):
            for selected in combinations(edges,k):
                loads = [sum(i for x,y,i in selected if v in (x,y)) for v in row]
                if any(weight(i)>3 for i in loads):
                    continue
                if k==4:
                    assert all(weight(i)==2 for i in loads)
                    continue  # all four sides of a square give C8
                assert k in (2,3)
                profiles.add(tuple(sorted(i for i in loads if i)))
    def kind(P):
        return { (1,1,1,3):'star3', (1,1,2,2):'path3',
                 (1,1,2):'star2', (1,1,1,1):'parallel' }[tuple(sorted(map(weight,P)))]
    for P in profiles:
        types[kind(P)]+=1
    small = [p for p in profiles if sum(map(weight,p))==4]
    large = [p for p in profiles if sum(map(weight,p))==6]
    survivors=Counter()
    for a,b,c in product(large,large,small):
        if any(sum(bool(x&i) for x in a+b+c)!=4 for i in (1,2,4,8)):
            continue  # two edges of each colour have four ends
        if any(weight(x&y)>=2 for p,q in combinations((a,b,c),2) for x,y in product(p,q)):
            continue  # two common directions in different fibres give C8
        assert kind(a)==kind(b)=='path3'
        assert all(weight(x|y)>=2 for x,y in product(a,b))
        survivors[kind(c)] += 1
    assert survivors
    print("Translated diameter-two sets",len(good),"profiles",sorted(types.items()))
    print("Before the transverse test",sorted(survivors.items()))
    print("Every transverse triple forces an eight-cycle")


if __name__ == '__main__':
    three_space()
    one_high()
