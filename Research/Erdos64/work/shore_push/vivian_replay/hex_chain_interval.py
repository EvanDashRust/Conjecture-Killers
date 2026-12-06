"""Exhaust the reachable cost profiles of all oriented single-rung hexagon chains."""

from overlap_ladder_metric import path_hist


def extend(profile, a, b):
    u, v = profile
    return (u | (v << 1)) << a, (v | (u << 1)) << b


def physical(costs):
    adj = [set() for _ in range(2+2*(len(costs)-1))]
    def edge(u, v):
        adj[u].add(v)
        adj[v].add(u)
    def connect(u, v, length):
        for _ in range(length-1):
            w = len(adj)
            adj.append(set())
            edge(u,w)
            u = w
        edge(u,v)
    left = 0, 0
    for i, (a,b) in enumerate(costs):
        right = (2+2*i, 3+2*i) if i < len(costs)-1 else (1,1)
        connect(left[0],right[0],a)
        connect(left[1],right[1],b)
        if i < len(costs)-1:
            edge(*right)
        left = right
    return set(path_hist(adj,0,1))


def main():
    profiles = {(1 << a, 1 << (5-a)) for a in (1,2,3,4)}
    checked = 0
    for m in range(2, 65):
        for a in (1,2,3,4):
            for p in profiles:
                u, v = extend(p, a, 5-a)
                costs = u|v
                low = (costs & -costs).bit_length()-1
                mask = sum(1 << i for i in range(2*m+9,3*m-7) if (i-low) % 2 == 0)
                assert not (mask & ~costs)
                checked += 1
        if m in (6,18,32,64):
            print("rings",m,"reachable profiles before final cap",len(profiles),
                  "geometries",16*3**(m-2))
        profiles = {extend(p,a,4-a) for p in profiles for a in (1,2,3)}
    print("all cap/profile checks",checked)
    for m in (3,7,11):
        arcs = [(1,4)] + [(1+i%3,3-i%3) for i in range(m-2)] + [(3,2)]
        u, v = (1 << arcs[0][0], 1 << arcs[0][1])
        for a,b in arcs[1:]:
            u,v = extend((u,v),a,b)
        predicted = {i for i in range(6*m+1) if ((u|v) >> i) & 1}
        assert physical(arcs) == predicted
    print("direct physical path enumeration agrees in the 3,7,11-ring controls")


if __name__ == "__main__":
    main()
