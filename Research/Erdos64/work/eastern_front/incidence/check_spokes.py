"""Supplementary finite checks for Spokes.md. No external dependencies."""
from itertools import combinations, product


def used_touching():
    # Each link at a vertex of L₀ is a touching path with an L₂ site,
    # classified by its remainder, or a link that cannot incur a charge.
    # Assigned paths without an L₂ site are harmlessly overcounted.
    cases = 0
    for slots in product((None, 0, 1, 2), repeat=3):
        assigned = [i for i, s in enumerate(slots) if s]
        for pair in combinations(assigned, 2 if len(assigned) >= 2 else 0):
            used = sum(s == 0 or (s == 1 and i in pair) for i, s in enumerate(slots))
            slack = 3 + 3 * bool(pair) - sum(s for s in slots if s)
            assert used <= 2 * slack
            cases += 1
    return cases


def witness_bounds():
    # Enumerate both remainder types and degrees up to the local caps.
    cases = 0
    for ra, rb in product((1, 2), (0, 1, 2)):
        for a, b in product(range(3), repeat=2):
            for fa in range(1 + int(a == 0)):
                for fb in range(1 + (int(b == 0) if rb else 2 - b)):
                    de, df = a + b, fa + fb
                    exceptional = (ra == 1 and a == 2 and b == 0) or (
                        rb == 1 and b == 2 and a == 0
                    )
                    star = (ra == 2 and a == 2 and b == 0) or (
                        rb == 2 and b == 2 and a == 0
                    )
                    if star:
                        assert df <= 2
                    if rb:
                        assert de + 2 * df <= 4
                    units = max(0, 2 - de) + max(0, 2 - df) + star
                    assert units + exceptional >= 1 + bool(rb)
                    cases += 1
    return cases


def designated():
    # O is the owner. A and R denote fresh distinct high neighbors of
    # their respective classes on each occurrence. Only the owner
    # separation at distance two is needed for these local tests.
    ends = ("OA", "OR", "AA", "AR", "RR")
    cases = 0
    for s in range(2, 11):
        for left, right, middle in product(ends, ends, product("OAR", repeat=s - 2)):
            sites = (left,) + middle + (right,)
            if sum("O" in z for z in sites) < 2:
                continue
            if any("O" in i and "O" in j for i, j in zip(sites, sites[2:])):
                continue
            alpha = (left == "OR") + (right == "OR")
            if left != "OR" and right == "OR":
                sites = sites[::-1]
            if alpha == 2 and s >= 6 and sites[-3] == "A":
                sites = sites[::-1]
            slots = (s - 2) // 3
            packed = [tuple(range(i, i + 3)) for i in range(1, 1 + 3 * slots, 3)]
            assert s // 3 - slots == int(s % 3 != 2)
            occupied = {j for triple in packed for j in triple}
            assert len(occupied) == 3 * slots
            assert not {0, s - 1}.intersection(occupied)
            charged = {j for i, _, k in packed for j in (i, k)}
            if alpha:
                assert sites[0] == "OR"
                if s >= 4:
                    assert sites[2] in ("A", "R") and 2 not in charged
                else:
                    assert s == 2 or s % 3 == 0
            if alpha == 2:
                assert s != 3
                if s >= 6 and sites[2] == "R":
                    assert sites[-3] == "R"
                    assert set(range(3)).isdisjoint(range(s - 3, s))
                if 4 <= s <= 5:
                    assert sum(sites[p] == "O" for p in charged) <= 1
            if s == 2:
                assert "O" in left and "O" in right
            cases += 1
    return cases


def short_paths():
    # Each vertex has two outgoing sites. Targets inside the group yield
    # exterior contacts there. Remaining targets are distinct outside highs.
    cases = 0
    for n in range(1, 6):
        targets = []
        for i in range(n):
            others = [v for v in range(n) if v != i]
            targets.append([sub for k in range(3) for sub in combinations(others, k)])
        for rows in product(*targets):
            incoming = [sum(i in row for row in rows) for i in range(n)]
            if max(incoming) > 2:
                continue
            # Maximum allowed F degrees produce the least possible savings.
            degrees = [2 - d for d in incoming]
            added = sum(not row for row in rows)
            assert n <= added + sum(2 - d for d in degrees)
            cases += 1
    return cases


def used_end():
    # A site shared by E' and an F' route is outside all designated paths.
    # With preference for R, if F' uses a high neighbor in A then
    # the other exterior contact can always pay for E'.
    cases = 0
    for pair in product("AR", repeat=2):
        for choice in (0, 1):
            if "R" in pair and pair[choice] != "R":
                continue
            available = {i for i, high in enumerate(pair) if high == "A"}
            if pair[choice] == "A":
                available.remove(choice)
            assert available or pair == ("R", "R")
            cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for check in (used_touching, witness_bounds, designated, short_paths, used_end):
        print(check.__name__, check())
