"""Find exact weighted three-port comparisons where minimum and maximum meet."""

import argparse
import json
from itertools import combinations

import z3

from check_primitive_torso import BASE, sites, unpack
from scaled_pole_check import ENCODINGS


def connected_after(graph, deleted):
    eligible = ((1 << len(graph)) - 1) ^ deleted
    reached = eligible & -eligible
    frontier = reached
    while frontier:
        neighbors = 0
        for vertex in sites(frontier):
            neighbors |= graph[vertex]
        frontier = neighbors & eligible & ~reached
        reached |= frontier
    return reached == eligible


def terminal_masks(graph, root, ports):
    results = []
    for first, last in combinations(ports, 2):
        paths = set()
        stack = [(first, 1 << first)]
        while stack:
            vertex, mask = stack.pop()
            if vertex == last:
                paths.add(mask)
            else:
                for other in sites(graph[vertex] & ~mask & ~(1 << root)):
                    stack.append((other, mask | (1 << other)))
        results.append(paths)
    return results


def solve(graph, root, bound, support):
    ports = list(sites(graph[root]))
    families = terminal_masks(graph, root, ports)
    weight = [z3.Real(f"w{i}") for i in range(len(graph))]
    toll = z3.Real("toll")
    solver = z3.Solver()
    for term in weight:
        solver.add(term >= 0, term <= 1)
    solver.add(weight[root] == 0)
    if support:
        extras = [term > 0 for i, term in enumerate(weight)
                  if i != root and i not in ports]
        solver.add(z3.Or(*extras, z3.And([weight[i] > 0 for i in ports])))
        solver.add(z3.Sum(weight) == 1)
    else:
        solver.add(toll > bound)
    costs = {mask: z3.Sum([weight[i] for i in sites(mask)])
             for family in families for mask in family}
    for left in range(3):
        for right in range(3):
            solver.push()
            solver.add([costs[mask] >= toll for mask in families[left]])
            solver.add([costs[mask] <= toll for mask in families[right]])
            status = solver.check()
            if status == z3.sat:
                model = solver.model()
                return dict(root=root, ports=ports, minimum_pair=left,
                            maximum_pair=right, toll=str(model.eval(toll)),
                            weights=[str(model.eval(term)) for term in weight])
            if status != z3.unsat:
                raise RuntimeError(status)
            solver.pop()
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="*")
    parser.add_argument("--bound", type=int, default=2)
    parser.add_argument("--support", action="store_true",
                        help="test whether equality can use an ordinary site or all three ports")
    args = parser.parse_args()
    for name, code in ENCODINGS.items():
        graph = unpack(code.encode())
        ports = [i for i, mask in enumerate(graph) if mask.bit_count() == 2]
        root = len(graph)
        graph.append(sum(1 << i for i in ports))
        for i in ports:
            graph[i] |= 1 << root
        witness = solve(graph, root, args.bound, args.support)
        print("catalogued pole", name, json.dumps(witness), flush=True)
    for order in args.orders:
        count = 0
        for code in (BASE / f"cub{order:02}.g6").read_bytes().splitlines():
            graph = unpack(code)
            if not all(connected_after(graph, (1 << a) | (1 << b))
                       for a, b in combinations(range(order), 2)):
                continue
            for root in range(order):
                witness = solve(graph, root, args.bound, args.support)
                if witness is not None:
                    print("witness", code.decode(), json.dumps(witness), flush=True)
                    return
                count += 1
        print("no witness", order, count, "rooted caps", flush=True)


if __name__ == "__main__":
    main()
