"""Validate the three equality examples without running the upper-bound search."""
import json
from pathlib import Path
from witness import check, cycle_counts


def main():
    cases = json.loads(Path(__file__).with_name("prefixes.json").read_text())
    check(len(cases) == 3, "wrong number of cases")
    for case, (t, b) in zip(cases, [(15, 3), (23, 4), (30, 5)]):
        check((case['processed'], case['boundary']) == (t, b), "case label")
        adj = [set() for _ in range(t + b)]
        for u, v in case['edges']:
            check(0 <= u < t and u < v < t + b and v not in adj[u], "bad edge")
            adj[u].add(v)
            adj[v].add(u)
        check(all(len(adj[v]) >= 3 for v in range(t)), "low degree")
        for i in range(1, t + 1):
            external = set.union(*adj[:i]) - set(range(i))
            check(len(external) <= 5, "wide prefix")
        check(external == set(range(t, t + b)), "final boundary")
        check(cycle_counts(adj) == (0, 0, 0), "forbidden cycle")
        print(f"Verified {t} processed vertices with boundary {b}.")


if __name__ == "__main__":
    main()
