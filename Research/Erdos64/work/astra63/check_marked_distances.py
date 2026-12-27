"""Direct parity controls for marked_distances.md and endpoint_forest.md."""
from collections import Counter
from itertools import combinations
from check_forest_turns import data, edges_at, compatible, subsets, power

assert __debug__
totals = Counter()


def block_series(limit, J):
    L = [0]*(limit+1)
    for i in range(limit+1):
        if (J >> i) & 1:
            for j in range(limit-i+1):
                if j == 0 or power(j):
                    L[i+j] ^= 1
    assert L[0] == 1 and J & 1 and not any((J >> i)&1
                                              for i in range(1,limit+1,2))
    L[0] = 0
    linear = [1]+[0]*limit
    for i in range(1,limit+1):
        linear[i] = sum(L[j]*linear[i-j] for j in range(1,i+1)) % 2
        circle = sum(j*L[j]*linear[i-j] for j in range(1,i+1)) % 2
        assert circle == int(power(i))
    return L, linear


def check(n, pairs, alphabets, allgraphs):
    E = [(i,j,1) for i,j in pairs]
    m = len(E)
    size = 1<<m
    info = [data(n,edges_at(E,S)) for S in range(size)]
    cyclic = []
    open_paths = []
    for s in range(1,size):
        odd, components, degree, _, _ = info[s]
        if components == 1 and degree <= 2:
            if not odd:
                cyclic.append(s)
            else:
                assert odd.bit_count() == 2
                open_paths.append(s)
    for J in alphabets:
        L, linear = block_series(m,J)
        allowed_left = [s for s in cyclic if power(s.bit_count())]
        allowed_left += [s for s in open_paths if linear[s.bit_count()]]
        allowed_right = [s for s in cyclic if s.bit_count()%2 and L[s.bit_count()]]
        allowed_right += [s for s in open_paths if s.bit_count()>1 and L[s.bit_count()]]
        leftways = [1]+[0]*(size-1)
        rightways = [1]+[0]*(size-1)
        for s in range(1,size):
            first = s & -s
            for t in allowed_left:
                if t&first and t&s == t and not (info[t][0] & info[s^t][0]):
                    leftways[s] += leftways[s^t]
            for t in allowed_right:
                if t&first and t&s == t:
                    # No disjointness requirement on the path endpoints.
                    rightways[s] += rightways[s^t]
        for G in (range(size) if allgraphs else [size-1]):
            left = Counter()
            right = Counter()
            collapsed = 0
            for D in subsets(G):
                odd, _, _, _, _ = info[D]
                left[odd] += leftways[D]
                _, _, _, forest, roots = info[G^D]
                if not forest:
                    continue
                if rightways[D]:
                    for A in range(1<<n):
                        if compatible(n,roots,A^odd):
                            right[A] += rightways[D]
                if J == 1 and info[G][2] <= 3 and compatible(n,roots,odd):
                    p,q,d,f,r = info[D]
                    assert d <= 2
                    if f:
                        components = Counter(r)
                        if all(v == 1 or power(v+1) for v in components.values()):
                            collapsed += 1
            if J == 1 and info[G][2] <= 3:
                assert (collapsed-left[0]) % 2 == 0
                totals["even complementary forests"] += 1
            for A in range(1<<n):
                if not A.bit_count()%2:
                    assert (right[A]-left[A]) % 2 == 0, (n,J,G,A,left[A],right[A])
                    totals["marked graph and terminal tests"] += 1
                    totals["right systems"] += right[A]
            if not allgraphs:
                print("n,m,J and closed counts",n,m,J,left[0],right[0])


def endpoint(n, E):
    # All-short surviving configurations for fixed I. Only existence
    # of a perfect matching on the residual paths is needed here.
    deg=[set() for _ in range(n)]
    for i,j in E:
        deg[i].add(j)
        deg[j].add(i)
    assert all(len(s) == 3 for s in deg)
    for bits in range(1,(1<<n)-1):
        I = {i for i in range(n) if bits>>i & 1}
        U = set(range(n))-I
        if any(len(deg[x]&I) not in (1,2) for x in U):
            continue
        FU=[(i,j,1) for i,j in E if i in U and j in U]
        FI=[(i,j,1) for i,j in E if i in I and j in I]
        _,q,_,good,r = data(n,FU)
        if not good or any(t%2 for t in Counter(r[i] for i in U).values()):
            continue
        F=FI+[(i,j,1) for i in U for j in deg[i]&I]
        _,_,_,good,r=data(n,F)
        if not good or not compatible(n,r,sum(1<<i for i in U)):
            continue
        c=len(I)-len(FI)
        h=sum(len(deg[i]&I)==2 for i in U)
        assert h == 2*q <= c-1
        assert len(U) == len(I)+2*c-2*q
        assert len(U)-2*q >= len(I)+2
        assert len(set(r)) == c-2*q
        assert all(sum(r[i] == a for i,j,_ in FI) % 2 for a in set(r))
        assert n == 2*(len(I)+q+len(set(r))) >= 6*(q+len(set(r)))
        totals["all-short endpoint systems"] += 1


def main():
    for n in range(2,6):
        check(n,list(combinations(range(n),2)),[1,5,17,21],True)
    for n in (6,7,8,9,10):
        check(n,[(i,(i+1)%n) for i in range(n)],[1,5,17,21,85,341],False)
    check(7,[(0,i) for i in range(1,7)]+[(1,2),(3,4),(5,6)],
          [1,5,17,21,85,341],False)
    for n in range(3,7):
        E = [(i,(i+1)%n) for i in range(n)]
        endpoint(2*n, E+[(n+i,n+j) for i,j in E]+[(i,n+i) for i in range(n)])
    # The graphs used to test the endpoint identities can contain powers.
    for n in (8,10,12):
        E=[(i,(i+1)%n) for i in range(n)]
        endpoint(n,E+[(i,i+n//2) for i in range(n//2)])
    print(sorted(totals.items()))
    print("OK")


if __name__ == "__main__":
    main()
