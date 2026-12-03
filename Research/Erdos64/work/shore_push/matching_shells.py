"""Find all dyadic-free prisms made of consecutively peeled six-port matchings."""

def build(word, mates=()):
    edges = []
    for i, shift in enumerate(word):
        for j in range(3):
            edges.append((6*i+j, 6*i+3+(j+shift)%3))
        if i:
            edges.extend((6*(i-1)+j,6*i+j) for j in range(6))
    return edges + list(mates)


def cycle(edges):
    adj = {}
    for a,b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    for k in (4,8,16,32):
        if k > len(adj):
            return
        def dfs(start, u, route, seen):
            if len(route) == k:
                return route[:] if start in adj[u] else None
            for v in adj[u]:
                if v <= start or v in seen:
                    continue
                c = dfs(start, v, route+[v], seen|{v})
                if c:
                    return c
        for u in adj:
            c = dfs(u, u, [u], {u})
            if c:
                return c


def surviving(mates):
    words = [(0,)]
    for depth in range(2,10):
        children = []
        covered = []
        for w in words:
            for x in range(3):
                if x == w[-1]:
                    continue
                new = w+(x,)
                c = cycle(build(new,mates))
                if c:
                    covered.append((new,c))
                else:
                    children.append(new)
        print("layers",depth,"survivors",children[:12],"total",len(children),
              "hit lengths",sorted(set(len(c) for _,c in covered)))
        words = children
        if not words:
            break

if __name__ == "__main__":
    print("crossing rings only")
    surviving(())
    print("two physical mates; exposed rails 0 and 4")
    surviving(((1,2),(3,5)))
