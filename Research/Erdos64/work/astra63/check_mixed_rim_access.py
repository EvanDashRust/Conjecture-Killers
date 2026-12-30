"""Brute-force disjoint-start tests for mixed_rim_access.md."""
from itertools import combinations
from random import Random
from check_high_route import reach, vertices, subsets, boundary


def packing(G,A,S):
    # Enumerate actual simple paths. Remove only sites preceding
    # the receiving vertex from further use.
    paths = set()
    def search(v,H):
        if G[v]&S:
            paths.add(H)
        for n in vertices(G[v] & ~(A|S|H)):
            search(n, H|(1<<n))
    for start in vertices(A&~S):
        search(start,1<<start)
    sums = {0:0}
    for mask in paths:
        for old,c in list(sums.items()):
            if mask & old == 0:
                sums[old|mask] = max(sums.get(old|mask,0),c+1)
    return max(sums.values())+(A&S).bit_count()


def check(G, parts, S):
    A = sum(parts)
    V = (1<<len(G))-1
    for p in parts:
        if reach(G,V^S,p)&(A^p):
            return False
    mu = packing(G,A,S)
    X = min((X for X in subsets(V^S)
             if not reach(G,V^X,A&~S)&S),key=int.bit_count)
    assert X.bit_count()+(S&A).bit_count()==mu
    used = 0
    losses = 0
    for p in parts:
        live = reach(G,V&~(S|X),p)
        tips = boundary(G,live)
        assert tips & ~X == 0
        block = live|tips|p
        assert used & block == 0 and block&A==p
        used |= block
        for v in vertices(block):
            if G[v]&~block:
                assert (X|(S&A)) & (1<<v)
                losses += 1
        # With class edges put back, each restored component
        # is connected to an assigned class site.
        assert reach(G,block,p)==block
    assert losses<=mu
    return True


def main():
    n = 6
    pairs = [e for e in combinations(range(n),2)
             if not(e[1]<4 and (e[1]-e[0])%2)]
    ok = trials = 0
    for pattern in range(1<<len(pairs)):
        G = [0]*n
        for i in vertices(pattern):
            a,b = pairs[i]
            G[a] |= 1<<b
            G[b] |= 1<<a
        for S in range(1,1<<n):
            ok += int(check(G,[3,4,8],S))
            trials += 1
    print("exhaustive tests",trials,"separators",ok)
    rng = Random(451281)
    passed = 0
    for n in range(7,12):
        for _ in range(600):
            G = [0]*n
            for a,b in combinations(range(n),2):
                if b<6 and b-a in (1,5):
                    continue
                if rng.randrange(6)==0:
                    G[a] |= 1<<b
                    G[b] |= 1<<a
            S = rng.randrange(1,1<<n)
            passed += int(check(G, [3,12,48],S))
            D = rng.randrange(1,6)
            valid = sum(1<<i for i in range(n) if G[i].bit_count()<=D)
            for x in vertices(valid):
                acc = 1<<x
                for r in range(5):
                    assert acc.bit_count() <= (1+D)**r
                    acc |= boundary(G,acc)&valid
    print("seeded separators", passed, "assignment graphs",3000)
    G = [1<<10]*10 + [(1<<10)-1]
    assert check(G,[15,48,960],1<<10)
    assert packing(G,1023,1<<10)==10
    print("single shared destination",10)


if __name__ == '__main__':
    main()
