"""Check triangle_density_rank on small graphs. Python 3, no dependencies."""
from collections import Counter
from itertools import combinations
from random import Random
from check_dyadic_slack_rank import cycle_masks, union_list, val, rank, power

count = Counter()
rng = Random(750064)


def graph(n, E):
    C = cycle_masks(n,E)
    if not C:
        return
    r = rank(n,E,(1<<len(E))-1)
    M = sum(sum(v in e for e in E)//2 for v in range(n))
    V = {c: {v for i,e in enumerate(E) if c>>i&1 for v in e} for c in C}
    J = {c: c.bit_count() for c in C}
    d = {c: 1 << (J[c].bit_length()-1-int(power(J[c]) == J[c])) for c in C}
    stats = []
    P = 0
    for m, F in union_list(C):
        l = m.bit_count()
        ell = r - rank(n,E,((1<<len(E))-1)^m)
        D = sum(d[c] for c in F)
        P ^= 1 << (l-D)
        stats.append((F,l,ell,l-D,r-ell+D))
    assert P & 1
    deg = P.bit_length()-1
    F = next(f for f in stats if f[3] == deg)
    W = min(stats, key=lambda x:x[4])
    assert F[0] and W[4] <= val(P) <= deg
    count['quotients'] += 1
    count['cycle families'] += len(stats)
    if n <= 5:
        patterns = range(1 << n)
    else:
        patterns = {rng.randrange(1 << n) for _ in range(35)} | {0}
    for S in patterns:
        marked = {v for v in range(n) if S>>v&1}
        if any(sum(v in e for e in E) > 3 for v in set(range(n))-marked):
            continue
        loss = {c:len(V[c]&marked) for c in C}
        if any(power(2*J[c]-loss[c]) <= 3*J[c]-2*loss[c] for c in C):
            continue
        count['eligible turn systems'] += 1
        if any(J[c] == power(J[c]) for c in C):
            count['eligible with logical power'] += 1
        s = sum(sum(v in e for e in E)//2 for v in marked)
        a = {c: 4*d[c]-3*J[c]+2*loss[c] for c in C}
        assert min(a.values()) > 0
        f = M-F[1]+sum(a[c] for c in F[0])
        w = r-W[2]+3*(W[1]-W[2])+sum(a[c] for c in W[0])
        assert f > 0 and w > 0 and (f-M)%2 == (w-r)%2 == 0
        assert 4*s >= 2*sum(loss[c] for c in F[0]+W[0]) >= 3*r-M+f+w
        assert 4*s >= 3*r-M+2+int(M%2==0)+int(r%2==0)
        if n<=5 and marked != set(range(n)):
            # Replace all unmarked sites by physical triangles.
            p = n
            A = []
            ends = {}
            for v in range(n):
                nbr = sorted(w for w in range(n) if tuple(sorted((v,w))) in E)
                if v in marked:
                    ends[v] = {w:v for w in nbr}
                else:
                    ends[v] = dict(zip(nbr,[v,p,p+1]))
                    A.extend([(v,p),(p,p+1),(v,p+1)])
                    p += 2
            A.extend((ends[v][w],ends[w][v]) for v,w in E)
            actual = {c.bit_count() for c in cycle_masks(p,A)}
            pred = {3}
            for c in C:
                pred.update(range(2*J[c]-loss[c], 3*J[c]-2*loss[c]+1))
            assert actual == pred and not any(power(k) == k for k in actual)
            MG = sum(sum(v in edge for edge in A)//2 for v in range(p))
            rg = rank(p, A, (1<<len(A))-1)
            triangles = n - len(marked)
            et = sum(sum(v in e for e in E) >= 2 for v in set(range(n))-marked)
            assert s == MG-3*triangles and M == s+et
            assert rg == r+triangles
            assert 5*MG >= 3*rg+12*triangles-et+2+int(M%2==0)+int(r%2==0)
            count['physical realizations'] += 1


for n in range(3,6):
    edges = list(combinations(range(n), 2))
    for mask in range(1<<len(edges)):
        graph(n,[e for i,e in enumerate(edges) if mask>>i&1])
for n in range(6,11):
    for _ in range(110):
        E = list(combinations(range(n),2))
        graph(n,rng.sample(E,rng.randint(n, n+4)))
assert count['eligible with logical power'] > 0
for name in sorted(count):
    print(name,count[name])
