"""All small rooted three-tree charts, mandating BOTH actual boundary layers."""

from itertools import combinations_with_replacement
from three_display_omissions import connected, omissions, pairing_table, trees


def rooted_code(edges):
    adjacent = {}
    for v, w in edges:
        adjacent.setdefault(v, []).append(w)
        adjacent.setdefault(w, []).append(v)

    def code(v, parent):
        subs = sorted(code(w, v) for w in adjacent[v] if w != parent)
        return "(" + "".join(subs) + ")"

    return code(0, None)


def run(slots):
    n = slots + 1  # the additional shared leaf 0 is the cap at the boundary.
    rules = [v for v in omissions(n) if v[0] & 1 == 0]
    pool = trees(n)
    tables = [pairing_table(n, tree) for tree in pool]
    representatives = {}
    for i, tree in enumerate(pool):
        representatives.setdefault(rooted_code(tree), i)
    tried = 0
    last_success = 0
    for i in representatives.values():
        for j, k in combinations_with_replacement(range(len(pool)), 2):
            tried += 1
            for q, (a, b, c) in enumerate(rules, 1):
                if connected((tables[i][a], tables[j][b], tables[k][c]), n):
                    last_success = max(last_success, q)
                    break
            else:
                raise AssertionError(("missing fixed root turn", pool[i], pool[j], pool[k]))
    print(f"slots={slots}, rooted_shapes={len(representatives)}, "
          f"chart_tests={tried}, allowed_assignments={len(rules)}, "
          f"latest_first_witness={last_success}")


if __name__ == "__main__":
    for slots in range(2, 6):
        run(slots)
