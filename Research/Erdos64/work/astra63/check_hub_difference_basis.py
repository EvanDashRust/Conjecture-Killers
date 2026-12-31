"""The modular test from hub_difference_basis.md. Standard Python 3.10+."""
if not __debug__:
    raise RuntimeError("enable assertions")


def maximal(graph, taken, pending, past):
    if not pending and not past:
        yield taken
        return
    pivot = max(pending | past, key=lambda v: (len(pending & graph[v]),-v))
    for v in sorted(pending - graph[pivot]):
        yield from maximal(graph, taken | {v}, pending & graph[v], past & graph[v])
        pending.remove(v)
        past.add(v)


def check(h):
    powers = {pow(2, k, h) for k in range(h, 3*h)}
    order = h // (2 if h%2==0 else 1)
    need = {2*i % h for i in range(order)}
    if h % 4 == 0:
        need.discard(h//2)
    vertices = {x for x in range(h) if 2*x % h not in powers}
    graph = {x: {y for y in vertices if x!=y and (x+y)%h not in powers}
             for x in vertices}
    surviving = None
    total = 0
    for B in maximal(graph, set(), vertices.copy(), set()):
        total += 1
        assert not {(x+y)%h for x in B for y in B} & powers
        assert not any(all((x+y)%h not in powers for x in B) for y in vertices-B)
        if need <= {(x-y)%h for x in B for y in B}:
            surviving = B
            break  # one witness suffices on a surviving row
    if h <= 20:
        # A second search on arbitrary subsets, independent of maximality.
        direct = False
        for mask in range(1<<len(vertices)):
            trial = [x for j,x in enumerate(sorted(vertices)) if (mask>>j)&1]
            if len(trial)*(len(trial)-1)+1 < len(need):
                continue
            if any((x+y)%h in powers for x in trial for y in trial):
                continue
            direct |= all(any((x-y)%h==d for x in trial for y in trial) for d in need)
        assert direct == bool(surviving)
    return total, bool(surviving)


sums = 0
alive = []
for h in range(3,65):
    if (h & (h-1)) == 0:
        continue
    count, possible = check(h)
    sums += count
    if possible:
        alive.append(h)
assert alive == [21,24,28,30,31,35,40,42,48,51,56,60,62,63]
print("maximal cliques examined through 64",sums)
print("surviving H",alive)
print("minimum d",min(h//(1+(h%2==0)) for h in alive))

B = {0,3,6,7,12,14}
P = {pow(2,i,21) for i in range(100)}
assert not P & {(a+b)%21 for a in B for b in B}
assert {(a-b)%21 for a in B for b in B} == set(range(21))
prices = [min(c for c in range(1,22) if (c-i)%21 in B and (c+i)%21 in B)
          for i in range(21)]
assert all((a+b+u*i+v*j)%21 not in P
           for i,a in enumerate(prices) for j,b in enumerate(prices)
           for u in (-1,1) for v in (-1,1))
print("one-label arithmetic control H=21", prices)
