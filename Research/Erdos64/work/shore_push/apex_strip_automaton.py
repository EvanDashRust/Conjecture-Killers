"""Finite local obstructions for consecutive parallel/series unary SPQR contexts."""

import argparse
import json


def has_forbidden_cycle(rungs, joins, forbidden):
    graph = [set(), set(), set()]  # apex, first left pole, first right pole
    left, right = 1, 2

    def vertex():
        graph.append(set())
        return len(graph)-1

    def edge(x, y):
        assert x != y and x not in graph[y]
        graph[x].add(y)
        graph[y].add(x)

    def wire(x, y, length):
        for _ in range(length-1):
            z = vertex()
            edge(x, z)
            edge(0, z)
            x = z
        edge(x, y)

    for i, length in enumerate(rungs):
        if i:
            a, c = joins[i-1]
            if a:
                nxt = vertex()
                wire(left, nxt, a)
                left = nxt
            if c:
                nxt = vertex()
                wire(right, nxt, c)
                right = nxt
        wire(left, right, length)
    for start in range(len(graph)):
        stack = [(start, 1 << start, 0)]
        while stack:
            current, used, length = stack.pop()
            if length+1 in forbidden and start in graph[current]:
                return True
            if length+1 >= max(forbidden):
                continue
            for nxt in graph[current]:
                if nxt > start and not used & (1 << nxt):
                    stack.append((nxt, used | (1 << nxt), length+1))
    return False


def run(modulus, memory, forbidden):
    # Word entries are (left advance, right advance, next rung); keep an initial rung.
    def extend(state):
        first, word = state
        rung = word[-1][2] if word else first
        for a in range(4):
            for c in range(4):
                if not a+c:
                    continue
                for nxt in range(1, 4):
                    if (a+c+nxt-rung) % modulus:
                        continue
                    full = word + ((a, c, nxt),)
                    if has_forbidden_cycle([first]+[x[2] for x in full],
                                           [x[:2] for x in full], forbidden):
                        continue
                    if len(full) > memory:
                        yield full[0][2], full[1:]
                    else:
                        yield first, full

    queue = [(rung, ()) for rung in range(1,4)]
    succ = {}
    for state in queue:
        if state in succ:
            continue
        succ[state] = list(extend(state))
        queue.extend(x for x in succ[state] if x not in succ)
    # Longest local survivor, or an actual cycle in the finite transition graph.
    depth = {}
    active = []
    def visit(s):
        if s in active:
            start = active.index(s)
            raise RuntimeError(active[start:]+[s])
        if s in depth:
            return depth[s]
        active.append(s)
        h = 1
        for t in succ[s]:
            h = max(h, 1+visit(t))
        active.pop()
        depth[s] = h
        return h
    try:
        bound = max(visit((r,())) for r in range(1,4))
        return dict(g=modulus, states=len(succ), max_rungs=bound)
    except RuntimeError as err:
        return dict(g=modulus, states=len(succ), local_period=err.args[0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--memory", type=int, default=3)
    parser.add_argument("--cycles", type=int, nargs="+", default=[4,8])
    args = parser.parse_args()
    for g in range(3,9):
        print(json.dumps(run(g, args.memory, set(args.cycles))), flush=True)
