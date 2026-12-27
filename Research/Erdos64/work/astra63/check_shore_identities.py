"""Local checks of identities only. No candidate graph search.

The star uses artificial pieces with extra bivalents. Its role is to check
the exact zero-class condition for all cycle lengths, not to model N.
"""
from itertools import combinations, product
from math import gcd


def add_path(graph, a, b, length):
    for step in range(length):
        v = b if step == length-1 else len(graph)
        if v == len(graph):
            graph.append(set())
        assert a != v and v not in graph[a]
        graph[a].add(v)
        graph[v].add(a)
        a = v


def cycle_lengths(graph):
    lengths = set()
    for start in range(len(graph)):
        stack = [(start,)]
        while stack:
            p = stack.pop()
            for y in graph[p[-1]]:
                if y == start and len(p) >= 3 and p[1] < p[-1]:
                    lengths.add(len(p))
                if y > start and y not in p:
                    stack.append(p+(y,))
    return lengths


def paths(graph, start, end):
    stack = [(start,)]
    while stack:
        p = stack.pop()
        if p[-1] == end:
            yield p
        else:
            for y in graph[p[-1]]:
                if y not in p:
                    stack.append(p+(y,))


def route_prices(state):
    return (4,5) if state == 2 else (state,)


def physical_graph(states):
    # Each ordinary high-to-high route has three edges.
    graph = [set() for i in range(4)]
    compressed = [0 if states[i] == 0 else i for i in range(4)]
    for i,j in combinations(range(4), 2):
        add_path(graph, compressed[i],compressed[j],3)
    for i in range(1,4):
        if states[i]:
            for price in route_prices(states[i]):
                add_path(graph,0,i,price)
    return graph


def virtual_lengths(states, privacy):
    exterior = [set() for i in range(4)]
    for i,j in combinations(range(4),2):
        add_path(exterior,i,j,3)
    lengths = set()
    if 2 in states[1:]:
        lengths.add(9)                  # two arms of one piece
    if privacy:
        # Exterior-only cycles survive exactly with <=1 member of the class.
        for n in (3,4):
            for group in combinations(range(4),n):
                if sum(states[i] == 0 for i in group) <= 1:
                    lengths.add(3*n)
    else:
        lengths.update((9,12))
    for i,j in combinations(range(4),2):
        for p in paths(exterior,i,j):
            if 0 in p[1:-1]:
                continue
            if privacy and any(y<4 and states[y]==0 for y in p[1:-1]):
                continue
            for a,b in product(route_prices(states[i]),route_prices(states[j])):
                lengths.add(len(p)-1+a+b)
    return lengths


def check_star():
    errors = 0
    for triple in product(range(3),repeat=3):
        states = (0,)+triple
        actual = cycle_lengths(physical_graph(states))
        expected = virtual_lengths(states,True)
        assert actual == expected, (states,actual,expected)
        errors += actual != virtual_lengths(states,False)
    print("all 27 star assignments matched; ignoring privacy changes",errors)


def check_fringe():
    tests = 0
    for h in range(1,9):
        for mask in range(1<<(h-1)):
            g = {0,h}|{j for j in range(1,h) if (mask>>(j-1))&1}
            if gcd(*g) != 1:
                continue
            C = h*h
            data = {0}
            semigroup = {0}
            for t in range(1,2*C+5):
                data = {x+y for x in data for y in g}
                semigroup = {x+h-y for x in semigroup for y in g}
                assert set(range(C,t*h-C+1)) <= data
                if t >= C:
                    for j in (1,2,h):
                        # Example full-menu shift at all t retained chambers.
                        for u in data:
                            if u-j in data:
                                continue
                            assert u < j+C or t*h-u+j < C
                            if t*h-u+j < C:
                                assert j not in semigroup
                tests += 1
    print("small integer sumset and fringe tests", tests)


if __name__ == "__main__":
    check_star()
    check_fringe()
