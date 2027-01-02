"""Run python -B shared_anchor_matching_check.py. Pure standard library."""
from itertools import combinations, permutations, product


def connector():
    count = 0
    # A complete variable section lives just between vertices 3 and 4.
    # Check both possibilities separately at each gate or an exterior hit.
    for i,j in product(range(1,7), repeat=2):
        for first in (True,False):
            if (first and i < 4) or (not first and i > 3):
                continue
            rows = []
            for shift in range(2):
                x = [("x",a) for a in range(8)]
                y = [("y",a) for a in range(8)]
                if first:
                    xpart = x[:4]+[("unit",k) for k in range(2+shift)]+x[4:i+1]
                    ypart = y[:j+1]
                else:
                    xpart = x[:i-1:-1] if i>3 else x[7:3:-1]
                    xpart += [("unit",k) for k in range(2+shift)]+x[3:i-1:-1]
                    ypart = y[7:j-1:-1]
                assert xpart[-1] == ("x",i) and ypart[-1] == ("y",j)
                path = xpart + [("bridge",1)] + ypart[::-1]
                assert len(path) == len(set(path))
                rows.append(len(path))
            assert rows[1]-rows[0] == 1
            count += 1
    return count


def four():
    count = 0
    types = set()
    for C in (-1,1,3):  # A is 0 and B is 2
        for perm in permutations(range(4)):
            main = {2,3} if C == 1 else {0,1}
            raw = [((0,i), (2,3-i) if i in main else (C,perm[i])) for i in range(4)]
            points = sorted(t for e in raw for t in e)
            rank = {t:i+1 for i,t in enumerate(points)}
            edges = {tuple(sorted((rank[a],rank[b]))) for a,b in raw}
            for i,j in ((1,2),(3,4),(5,6),(7,8)):
                assert points[i-1][0] == points[j-1][0]
            links = {i:j for a,b in edges for i,j in ((a,b),(b,a))}
            seen = [1]
            while seen[-1] != 8:
                target = links[seen[-1]]
                assert target not in seen
                seen.append(target)
                if target != 8:
                    seen.append(target+1 if target%2==0 else target-1)
            assert len(seen)==len(set(seen))==8
            types.add(tuple(seen))
            count += 1
    assert len(types) == 3
    return count, len(types)


def bounds():
    cases = 0
    for r in range(1, 12):
        for tips in combinations(range(12),r):
            extended = (0,)+tips+(11,)
            lengths = [extended[i+2]-extended[i] for i in range(r)]
            assert sum(lengths) <= 22
            for i in range(r):
                for x in range(12):
                    bad = any((x-t)*(j-i)>0 for j,t in enumerate(tips) if j!=i)
                    assert bad == (x<extended[i] or x>extended[i+2])
                    cases += 1
    return cases


if __name__ == "__main__":
    print("Connector gates",connector(),"four-arm cases and rows",four(),
          "ordered contact tests",bounds())
