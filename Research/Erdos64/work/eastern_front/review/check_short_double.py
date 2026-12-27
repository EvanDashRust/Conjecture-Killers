"""Acyclic doubles in WeightedMenus.md with one interior hole."""
from itertools import combinations


def pack(starts, width):
    total = end = 0
    for s in starts:
        if s >= end:
            total += 1
            end = s+width
    return total


def preliminary():
    for p in (4, 10, 13, 16, 19):
        P = 'D'+'A'*(p-2)+'D'
        for q in range(6, 35, 3):
            for v in combinations(range(1, q-1), 2):
                if v[1]-v[0] in (2, 6, 14, 30):
                    continue
                for x in range(1, q-1):
                    if x in v or x % 3 == 1:
                        continue
                    Q = ''.join('X' if i == x else 'V' if i in v else 'A' for i in range(q))
                    if Q > Q[::-1]:
                        continue
                    assert p % 3 == 1 and q % 3 == 0
                    f = p//3+pack((i for i in range(q-2) if Q[i] == Q[i+2] == 'A'), 3)
                    ceiling = (p+q)//3-1-f
                    assert ceiling <= 2
                    direct = [i for i in range(q-6) if Q[i] == Q[i+6] == 'A']
                    legs = [i for i in range(q-2) if {Q[i], Q[i+2]} == {'V', 'A'}]
                    if p//7+pack(direct, 7) > ceiling or min(2, pack(legs, 3)) > ceiling:
                        continue
                    if any(1+min(2, pack((j for j in legs if j+3 <= i or i+7 <= j), 3))
                           > ceiling for i in direct):
                        continue
                    if p % 7 >= 3 and p//7+min(2, pack(legs, 3)) > ceiling:
                        continue
                    yield P, Q, f, ceiling


def triangle(P, Q):
    word = P+'|'+Q
    adj = [[] for _ in range(len(word)+1)]

    def edge(i, j):
        adj[i].append(j)
        adj[j].append(i)

    for i, c in enumerate(word, 1):
        if c in 'VD':
            edge(0, i)
        if i > 1 and c != '|' and word[i-2] != '|':
            edge(i-1, i)

    def extend(path):
        if len(path) == 7:
            i, j = path[0], path[-1]
            if i < j and word[j-1] in 'AD':
                yield i, j
            return
        for t in adj[path[-1]]:
            if t not in path:
                yield from extend(path+[t])

    sites = [i for i, c in enumerate(word, 1) if c in 'AD']
    choices = {pair for i in sites for pair in extend([i])}
    return next(group for group in combinations(sites, 3)
                if all(pair in choices for pair in combinations(group, 2)))


if __name__ == "__main__":
    print("P Q lower-f upper-g triangle (0=owner and one blank index between P and Q)")
    for P, Q, f, g in preliminary():
        assert g == 1
        print(P, Q, f, g, triangle(P, Q))
