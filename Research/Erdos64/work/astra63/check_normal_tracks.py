"""Small exact sums for normal_tracks.md. No graph-order search."""
from itertools import combinations_with_replacement, combinations, permutations

M = {1: {2, 6}, 2: {3, 5}, 3: {4}, 'r': {3, 4, 5, 6},
     'a': {2, 5, 6}, 's': {4, 5}, 'w': {3, 4, 5}}


def prices(word):
    out = {0}
    for t in word:
        out = {x+y for x in out for y in M[t]}
    return out


def hit(word):
    return any(x >= 4 and (x & (x-1)) == 0 for x in prices(word))


def d(x, y):
    return min((x-y) % 6, (y-x) % 6)


def main():
    # At least one r fills the interval. The note treats it symbolically.
    # With k copies of a and two arbitrary additional turns, k>=9 gives
    # slack >=10 and a full interval after losing the bottom six.
    for u,v in [(1,1), (1,2), (1,3), (2,2), (1,'s'), (1,'w'), (2,'s'),
                (2,'w'), ('s','w'), ('w','w')]:
        bad = [k for k in range(9) if not hit([u,v]+['a']*k)]
        target = {(1,1): [1], (1,2): [0], (1,3): [0],
                  (1,'s'): [0], (1,'w'): [0]}.get((u,v), [])
        assert bad == target, (u,v,bad)
        print("Endpoints",u,v,"missed all-a interior counts",bad)
    assert all(hit([x,y,'a','a']) for x,y in combinations_with_replacement((1,2,3),2))
    assert prices(['a']*3) >= set(range(12,19))

    for x in combinations(range(1,6),3):
        for y in permutations(range(1,6),3):
            # Three direct seams and an a route whose H sockets are both zero.
            if any(hit([d(x[i],x[j]),d(y[i],y[j])]) for i,j in combinations(range(3),2)):
                continue
            assert any(hit([d(x[i],0),d(y[i],0),'a']) for i in range(3))
    print("Three direct seams plus one a route always hit.")
    print("All local assertions passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
