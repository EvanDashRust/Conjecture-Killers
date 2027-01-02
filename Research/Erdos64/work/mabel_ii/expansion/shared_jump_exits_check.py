"""Run python -B shared_jump_exits_check.py.
Explicit lifts and local collision checks; no third-party packages.
"""
from itertools import combinations
from shared_jump_check import matchings


def rail(a,b):
    step = 1 if b >= a else -1
    return list(range(a,b+step,step))


def check_path(path, n):
    assert len(path) == len(set(path))
    assert path[0] in (-1,0) and path[-1] == n
    assert all(v not in (-1,0,n) for v in path[1:-1])
    assert len(path) >= 3


def test_list(n,m):
    # First position of the normalized list records the virtual designation.
    # True third label -1 is represented directly there for traversal.
    scale = 8
    g = n//3
    N = n * scale
    G = g * scale
    used = collisions = 0
    closing = set()
    orders = list(matchings(tuple(range(1,2*m+1))))
    for points in combinations(range(1,n+1),2*m-1):
        q = (0,0) + points
        F = sum(q[j]-q[j-1] for j in range(2,2*m+1,2))
        if F >= g:
            continue
        for order in orders:
            if any(q[j]-q[i] < g for i,j in order):
                continue
            mate = {a:b for i,j in order for a,b in ((i,j),(j,i))}
            # Follow matching and retained physical portions in alternation.
            path = [-1]
            active = set()
            p = 1
            while p < 2*m:
                assert p not in active
                p2 = mate[p]
                active.update((p,p2))
                path.extend([N+min(p,p2), q[p2]*scale])
                if p2 == 2*m:
                    break
                p = p2+1 if p2%2==0 else p2-1
                path.extend(rail(q[p2]*scale,q[p]*scale)[1:])
            if len(active) != 2*m:
                continue
            path.extend(rail(q[-1]*scale,N)[1:])
            check_path(path,N)
            loss = N - (len(path)-1)
            assert loss == F*scale-2*m and 0 < loss < G
            closing.add(order)
            used += 1
            # Each open meeting can be tested with a common internal vertex.
            # Pick a pair of tips in a common small omitted interval.
            for e,h in combinations(order,2):
                close = [(i,j) for i in e for j in h if (i-1)//2==(j-1)//2]
                assert close
                i,j = close[0]
                s,t = sorted((i,j))
                a,b = q[s]*scale,q[t]*scale
                v = N+100
                assert 2 < b-a < G
                if s == 1:
                    # The old endpoint is not on the joining path.
                    assert t == 2
                    corrected = [-1, v] + rail(b,N)
                    assert 0 < b-2 < G
                else:
                    corrected = rail(0,a)+[v]+rail(b,N)
                check_path(corrected,N)
                assert 0 < N - (len(corrected)-1) < G
                collisions += 1
    print("Jump count", m, "connected orders", len(closing),
          "proper lifts", used, "opening tests", collisions)


def rung_trials():
    tests = 0
    for g in range(6,19):
        n = 3*g
        # Two actual exit routes ending at the very same third label.
        left = rail(0,2*g-2)+[n+1,-1]
        right = [-1,n+2]+rail(g+2,n)
        assert len(left)-1 == len(right)-1 == n-g
        # Use one of two opposite rails at a time.
        for i,j in combinations(range(1,g),2):
            if j-i < 2:
                continue
            # Rungs i to n-i and j to n-j use private internal vertices.
            through_left = rail(0,i)+[n+3]+rail(n-i,n-j)+[n+4]+rail(j,2*g-2)+[n+1,-1]
            through_right = [-1,n+2]+rail(g+2,n-j)+[n+4]+rail(j,i)+[n+3]+rail(n-i,n)
            for old,new in ((left,through_left),(right,through_right)):
                assert len(new) == len(set(new))
                assert (new[0],new[-1]) == (old[0],old[-1])
                assert len(old) < len(new) <= n
                assert len(new)-len(old) == 4
                tests += 1
    print("Separate full-rung substitutions at a common third label", tests)


if __name__ == "__main__":
    test_list(18,2)
    test_list(18,3)
    rung_trials()
