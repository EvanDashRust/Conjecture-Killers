from itertools import combinations, product

def distance(a, b):
    gap = abs(a-b)
    return min(gap, 7-gap)

def compatible(u, v):
    a, b, h = u
    x, y, z = v
    return tuple(sorted((distance(a,x), distance(b,y), h, z))) in {
        (2,2,2,2), (1,1,3,3), (1,1,1,2)}

vertices = list(product(range(7), range(7), range(1,4)))
adj = [sum(1 << j for j, v in enumerate(vertices) if compatible(u,v))
       for u in vertices]
best = []

def visit(state, more):
    global best
    if len(state) > len(best):
        best = state[:]
    while more.bit_count() + len(state) > len(best):
        low = more & -more
        i = low.bit_length()-1
        more ^= low
        visit(state+[i], more & adj[i])

for i in range(3):
    visit([i], adj[i])
print(len(best), [vertices[i] for i in best])
