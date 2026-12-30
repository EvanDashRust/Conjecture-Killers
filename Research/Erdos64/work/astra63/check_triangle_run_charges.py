"""Local tests for triangle_run_charges.md, Python 3.10+."""

from itertools import combinations, product

from check_five_socket_orientation import adj, logical_paths, physical_paths


def works(charges, kind):
    ports = range(5) if kind == "path" else range(3)
    for i, j in combinations(ports, 2):
        for route in logical_paths(kind, i, j):
            q = len(route)
            if q == 3 and not adj(i, j) and charges[i] + charges[j] < 4:
                return False
            ds = [p - 2 * q for p, _ in physical_paths(i, j)]
            assert min(ds) <= 0 and 2 * max(ds) >= -charges[i] - charges[j]
            assert not (q == 3 and not adj(i, j) and charges[i] == charges[j] == 1)
    return True


if __name__ == "__main__":
    count = 0
    for s in combinations(range(5), 2):
        charges = [3 if i in s else 1 for i in range(5)]
        possible = [j for j in range(5) if works(charges[j:] + charges[:j], "path")]
        assert possible
        count += 1
    print("strong pairs with a center", count)
    print(
        "admissible fixed-center assignments",
        sum(works(c, "path") for c in product([1, 2, 3], repeat=5)),
    )
    n = 0
    for contacts in combinations(range(5), 3):
        for c in product([1, 2, 3], repeat=3):
            if any(
                not adj(contacts[i], contacts[j]) and c[i] + c[j] < 4
                for i, j in combinations(range(3), 2)
            ):
                continue
            for i, j in combinations(range(3), 2):
                for q in (2, 3):
                    ds = [
                        p - 2 * q for p, _ in physical_paths(contacts[i], contacts[j])
                    ]
                    assert min(ds) <= 0 and 2 * max(ds) >= -c[i] - c[j]
            n += 1
    print("admissible triangle positions and charges", n)
