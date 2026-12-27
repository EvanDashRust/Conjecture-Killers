"""The three- and six-arm patterns in MergedMarks.md."""
from itertools import combinations, product


def enough(sets, need):
    return any(all(a.isdisjoint(b) for a, b in combinations(group, 2))
               for group in combinations(sets, need))


def patterns(t, cyclic):
    # The chosen edges form a connected path or cycle with at most 2t edges.
    for n in range(3, 2*t+2):
        if cyclic and (n > 2*t or n in (4, 8)):
            continue
        eligible = range(n) if cyclic else range(1, n-1)
        for chosen_tuple in combinations(eligible, t):
            chosen = set(chosen_tuple)
            if cyclic and 0 not in chosen:
                continue  # rotate one selected center to position zero
            edges = [(i, (i+1) % n) for i in range(n if cyclic else n-1)]
            if any(a not in chosen and b not in chosen for a, b in edges):
                continue
            triples = [{(c-1) % n, c, (c+1) % n} for c in chosen_tuple]
            if enough(triples, t//3 + 1):
                continue
            outer = set().union(*(T - {c} for c, T in zip(chosen_tuple, triples)))
            alphabets = ["FO" if i in outer else "FOU" for i in range(n)]
            for word in map("".join, product(*alphabets)):
                if any({word[c-1], word[(c+1) % n]} != {"F", "O"} for c in chosen):
                    continue
                bans = [None]
                if not cyclic:
                    if word[1] == "U":
                        bans.append(0)
                    if word[-2] == "U":
                        bans.append(n-1)
                for ban in bans:
                    long = set()
                    for i in range(n):
                        if word[i] != "F":
                            continue
                        for direction in (1, -1):
                            arm = [i + direction*j for j in range(4)]
                            if cyclic:
                                arm = [v % n for v in arm]
                            if any(v < 0 or v >= n for v in arm):
                                continue
                            if ban in arm or len(set(arm)) < 4:
                                continue
                            if word[arm[-1]] == "O":
                                long.add(i)
                    useful = [T for c, T in zip(chosen_tuple, triples)
                              if (T - {c}) & long]
                    yield n, chosen_tuple, word, ban, useful


for t in (3, 6):
    for cyclic in (False, True):
        count = 0
        overlap = 0
        for n, selected, word, ban, useful in patterns(t, cyclic):
            count += 1
            overlap += int(ban is not None)
            assert enough(useful, t//3), (selected, word, ban)
        print("centers", t, "cycle" if cyclic else "path",
              "checked", count, "with overlap", overlap, "failures 0")


def masks(n, position=0, owners=frozenset()):
    if position == n:
        yield owners
        return
    yield from masks(n, position+1, owners)
    for other in owners:
        if position-other in {2, 6, 14} or n+other-position in {2, 6, 14}:
            return
    yield from masks(n, position+1, owners | {position})


def cycle_check(n, owners):
    legs, direct = [], []
    for start in range(n):
        row = [(start+i) % n for i in range(7)]
        if row[0] in owners or row[2] in owners:
            legs.append(set(row[:3]))
        if n >= 7 and row[0] not in owners and row[6] not in owners:
            direct.append(set(row))
    if (enough(legs, 3) or enough(direct, 2)
            or any(enough([L for L in legs if L.isdisjoint(D)], 2) for D in direct)):
        return
    H = int(bool(direct) or enough(legs, 2))
    B = 0
    for start in range(n):
        used = 0
        kept = 0
        for j in range(n-2):
            if j < used:
                continue
            if (start+j) % n not in owners and (start+j+2) % n not in owners:
                kept += 1
                used = j+3
        B = max(B, kept)
    assert n <= 4+3*B+3*H, (n, owners, B, H)


for n in (5, 11, 14, 17, 20):
    count = 0
    for owners in masks(n):
        count += 1
        cycle_check(n, owners)
    print("marked cycle", n, "owner masks", count, "failures 0")
