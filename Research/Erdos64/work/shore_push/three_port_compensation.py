"""Replay depth-one dyadic compensation on the seven true three-socket states."""
from itertools import combinations
from pathlib import Path
from six_port_closure_audit import Part


def charges(part, source, target):
    lengths = set()
    def walk(u, used):
        if u == target:
            lengths.add(len(used))
            return
        for v in part.adj[u] - used:
            walk(v, used | {v})
    walk(source, {source})
    return lengths


def main():
    bank = Path(__file__).with_name("four_port_triangle_bank.rows")
    models = {}
    for index, line in enumerate(bank.read_text().splitlines(), 1):
        p = Part(line)
        if p.d != 3:
            continue
        ports = [u for u, count in enumerate(p.cap) for _ in range(count)]
        menus = [charges(p, a, b) for a, b in combinations(ports, 2)]
        for menu in menus:
            assert menu == set(range(min(menu), p.n + 1))
        models[index] = menus
        print(index, p.n, "minimums", [min(a) for a in menus], "maximum", p.n)
    proxy = {4: 1, 10: 4, 11: 4, 18: 4, 19: 4, 75: 11}
    assert set(models) == {1} | set(proxy)
    for host, child in proxy.items():
        for real in models[host]:
            for smaller in models[child]:
                for c in smaller:
                    assert {2*c, 2*c+1} <= real
    print("Every charged proxy transit has both physical costs 2c and 2c+1, in every port labeling.")


if __name__ == "__main__":
    main()
