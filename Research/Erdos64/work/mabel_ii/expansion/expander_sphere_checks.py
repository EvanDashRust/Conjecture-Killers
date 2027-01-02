"""Independent checks for the guarded trim, midpoint recovery, and caps."""

from collections import Counter
from random import Random
import networkx as nx


def dist(G, x):
    return dict(nx.single_source_shortest_path_length(G, x))


def component(G, vertices, x):
    G0 = G.subgraph(vertices)
    return G.subgraph(nx.node_connected_component(G0, x)).copy()


def verify_guard(X, J, a, b, left=0, right=0):
    f = dist(J, a)
    g = dist(J, b)
    D = f[b]
    for w in J:
        if len(J[w]) < len(X[w]):
            assert f[w] >= D-right-1 or g[w] >= D-left-1
    if not left+right:
        return
    assert left+right < D
    P = nx.shortest_path(J, a, b)
    x = P[left]
    y = P[D-right]
    U = component(J, [w for w in J if f[w]>=left and g[w]>=right], x)
    assert nx.shortest_path_length(U, x, y) == D-left-right
    assert not set(P[:left]) & set(U)
    assert not set(P[D-right+1:]) & set(U)
    verify_guard(X, U, x, y)


def add_arm(J, a, b, n):
    first = max(J)+1
    row = [a] + list(range(first, first+n-1)) + [b]
    nx.add_path(J, row)
    return row


def halo(J, allowed, rng):
    X = J.copy()
    for x in sorted(allowed):
        if rng.randrange(3):
            X.add_edge(x, max(X)+1)
    return X


def pairs():
    rng, A = Random(6231), Counter()
    for _ in range(85):
        m = rng.randrange(2, 6)
        d = rng.randrange(42, 57)
        P = list(range(d+1))
        J = nx.path_graph(P)
        i = d//2
        l = d-i-m
        for _ in range(rng.randint(1, 3)):
            ex = (rng.randint(1, min(14, 3*m)) if rng.randrange(3)
                  else rng.randint(l+1,2*l))
            row = add_arm(J, 0, d, d+ex)
            add_arm(J, i+m//2, row[i+(m+ex)//2], (ex+1)//2 + 2)
        f, g = dist(J,0), dist(J,d)
        assert f[d] == d
        X = halo(J, [w for w in J if max(f[w],g[w])>=d-1],rng)
        verify_guard(X,J,0,d)
        left = {w for w in J if f[w]<=i}
        right = {w for w in J if g[w]<=l}
        W = component(J, set(J)-left-right, i+1)
        L = {v for w in W for v in J[w]} & left
        R = {v for w in W for v in J[w]} & right
        for x in sorted(L):
            for y in sorted(R):
                M = J.subgraph(set(W)|{x,y}).copy()
                p = nx.shortest_path_length(M,x,y)
                sx = g[x]-d+i
                sy = f[y]-d+l
                assert p>=m+max(sx,sy)
                if sx>=i or sy>=l or p>10*m:
                    continue
                A["changed hits"] += bool(sx+sy)
                A["two-hit tests"] += 1
                H = component(J, {v for v in J if f[v]<i}|{x}, 0)
                K = component(J, {v for v in J if g[v]<l}|{y}, d)
                verify_guard(X,H,0,x,sx,0)
                verify_guard(X,K,d,y,sy,0)
                assert set(H)&set(M)=={x} and set(K)&set(M)=={y}
                assert not set(H)&set(K)
                middle = 2*m+sx+sy-p
                if middle > 0:
                    verify_guard(X,M,x,y,p-m-sy,p-m-sx)
                    A["third children"] += 1
                    A["nonempty middle trims"] += 2*p>2*m+sx+sy
                Q = nx.shortest_path(H,0,x)
                A["opposite-ball failures without trim"] += any(g[z]>=d for z in Q[1:])
        X1 = halo(J, [w for w in J if f[w]>=d-1],rng)
        outer = component(J, {w for w in J if f[w]>=i+m}, d)
        h = dist(outer, d)
        B = outer.subgraph([w for w in outer if h[w]<=2*l]).copy()
        W = component(J, set(J)-left-set(B), i+1)
        R = {v for w in W for v in J[w]} & set(B)
        for y in R:
            b = h[y]
            assert f[y]==i+m or b==2*l
            assert l<=b<=2*l
            if b<2*l:
                verify_guard(X1,B,y,d,b-l,b-l)
            A["right caps"] += 1
            A["active intrinsic cap"] += b==2*l
    print("Guarded trials",dict(A))


def growth():
    rng, result = Random(7212), Counter()
    for _ in range(40000):
        m = rng.randint(2000, 9000)
        d = m*1000000000
        epsilon = rng.randint(2,240)/1000
        c = rng.uniform(1.0000001, 2-epsilon)
        s = 2-c
        p = rng.randint(int((2-epsilon/10)*m)+1, 10*m)
        sx, sy = rng.randint(0,p-m), rng.randint(0,p-m)
        tot = sx+sy
        p0 = rng.randint(m+max(sx,sy),p)
        L = 2*m+tot-p0
        if tot <= s*m/4 or L < epsilon*m/8:
            gain = p-c*m-(c-1)*tot
            result["fixed crossing"] += 1
        else:
            gain = (2-c)*(p0-m)
            assert abs(gain-(p0-L+tot+c*(L-m-tot))) < .0001
            result["reused middle"] += 1
        assert gain>=s*s*m/8-.0001
        assert d+9*m+.000000001*d+3 <= (1+.0000001)*d
    print("Interval accounting",dict(result))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pairs()
    growth()

def balanced():
    rng, out = Random(121314), Counter()
    for trial in range(65):
        m = rng.randrange(3, 9)
        d = 40*m
        J = nx.path_graph(d+1)
        i = d//2
        l = d-i-m
        for _ in range(4):
            j = rng.randrange(i+1,i+m)
            e = rng.randrange(2*m)
            path = add_arm(J,0,d,d+e)
            pos = j+e//2
            add_arm(J, j, path[pos], e//2+2)
        f, g = dist(J,0), dist(J,d)
        assert f[d]==d
        h = {v:f[v]-g[v]+d for v in J}
        assert all(abs(h[a]-h[b])<=2 for a,b in J.edges)
        A = {x for x in J if h[x]<=2*i}
        B = {x for x in J if h[x]>=2*(i+m)}
        W = component(J, set(J)-A-B, i+1)
        near = {v for w in W for v in J[w]}
        ends = [(x,i,h,f,g,0) for x in sorted(near&A)]
        reverse = {v:2*d-h[v] for v in J}
        ends += [(y,l,reverse,g,f,d) for y in sorted(near&B)]
        for x,b,H,F,G,source in ends:
            assert 2*b-2<=H[x]<=2*b
            Q = nx.shortest_path(J,source,x)
            L = len(Q)-1
            assert L==F[x]
            assert all(H[w]<=2*b for w in Q)
            alpha = [2*j-H[w] for j,w in enumerate(Q)]
            assert alpha==sorted(alpha)
            assert all(G[w]==d-j+alpha[j] for j,w in enumerate(Q))
            for t in range(1,m+1):
                s0 = max(j for j,w in enumerate(Q) if G[w]>=d-t)
                s1 = min(j for j,w in enumerate(Q) if H[w]>=2*(b-t))
                assert s0<s1
                assert s0+L-s1<=2*(L-b)+2*t+1
                out["paid slips"] += 1
                out["positive slack"] += int(L>b)
                out["half levels"] += H[x]%2
    for m in range(3,24):
        Z = nx.grid_2d_graph(11*m,m-1)
        source = (0,0)
        ds = dist(Z,source)
        for i,j in sorted(Z):
            if ds[i,j] != 8*m:
                continue
            left = {(0,x) for x in range(m-1)}
            right = {(i,x) for x in range(m-1)}
            conn = nx.shortest_path(Z,(0,j),(i,j))
            assert not set(conn[1:-1]) & (left|right)
            path = [(0,x) for x in range(j)] + conn + [(i,x) for x in range(j+1,m-1)]
            assert nx.is_simple_path(Z,path)
            assert 5*m/2 < len(path)+1 <= 12*m
            assert max(ds[x] for x in path)<=11*m
            out["open connectors"] += 1
    print("Balanced levels",dict(out))


if __name__=="__main__":
    balanced()
