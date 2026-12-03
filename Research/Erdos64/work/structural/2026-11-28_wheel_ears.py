from collections import Counter
from itertools import product


def cycles(n, edges):
    nei = [[] for _ in range(n)]
    for e, (v, w) in enumerate(edges):
        nei[v].append((w, e))
        nei[w].append((v, e))
    out = []
    for s in range(n):
        def visit(v, used, path):
            for w, e in nei[v]:
                if w == s and len(path) >= 2 and path[0] < e:
                    out.append(path+[e])
                if w > s and w not in used:
                    visit(w, used | {w}, path+[e])
        visit(s, {s}, [])
    return out


base=[(0,1),(0,2),(0,3),(1,4),(4,2),(2,5),(5,3),(3,1),(4,5)]
cy=cycles(6,base)
allowed=[]
for i,j,c in product(range(6),repeat=3):
    w=[1,1,1,i,5-i,j,5-j,5,c]
    if all(sum(w[e] for e in path)%6 in [0,1,3,5] for path in cy):
        allowed.append((i,j,c))
print(len(allowed),allowed)
