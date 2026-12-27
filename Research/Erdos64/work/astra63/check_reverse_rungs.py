"""Controls for reverse_rungs.md. Python 3.10+, assertions enabled."""
from itertools import combinations, product
from collections import Counter


def power(d):
    return d >= 4 and d & (d-1) == 0


def physical(A):
    return all(not power(p+q+2*(j-i))
               for i,j in combinations(range(len(A)),2) for p in A[i] for q in A[j])


def check(A,counts):
    assert physical(A)
    counts['systems'] += 1
    n = len(A)
    E = [{p for p in S if p%2==0 and any(power(p+x) for x in S)} for S in A]
    used = set()
    for j in range(n):
        for p in E[j]:
            z = j-p//2
            assert z not in used
            used.add(z)
    for j,S in enumerate(A):
        for q in S:
            z = j-q//2
            earlier = {k for k in range(j) for u in A[k] if u%2==q%2 and k-u//2==z}
            for i in range(j+1):
                if not any(power(p+q-2*(j-i)) for p in A[i]):
                    continue
                counts["certificates"] += 1
                assert all(k>=i for k in earlier)
                local = all(q-2*(j-k) not in A[k] for k in range(i,j))
                assert local == (not earlier)
                if not local:
                    counts["overlaps"] += 1
        if j<2 or A[j-1]!={1}:
            continue
        for q in S:
            if q%2 or q in E[j] or q-4 in A[j-2]:
                continue
            if any(power(p+q-4) for p in A[j-2]):
                counts["new at units"] += 1
                z = j-q//2
                assert z not in used and z < j-1
                used.add(z)
    C = max(1,max(max(S)-2*i for i,S in enumerate(A)))
    assert len(used)<=n+(C+1)//2
    return E


def controls():
    h = Counter()
    left = {4,7,9,10}
    for r,expect in [(left,1),({4,9,31,34},0)]:
        assert any(power(x+y-4) for x in left for y in r)
        h.clear()
        assert check([left,{1},r],h)==[{4},set(),{4}]
        assert h["new at units"]==expect
        print("Three-position control",sorted(r),"new",expect)
    # The naive rule using only (3) can collide with a genuine earlier image.
    h.clear()
    A = [{8},{1},{12}]
    assert check(A,h) == [{8},set(),set()]
    assert power(8+12-4) and 0-8//2==2-12//2 and h['overlaps']
    print("Collision by reuse of the left region verified")


def exhaustive():
    c = Counter()
    menus = [{1},{4},{8},{16},{3,4,6},{4,7,9,10},{6,8,10},{9,15,16},{4,9,31,34}]
    for A in product(menus,repeat=5):
        if physical(A):
            check(A,c)
    print("Five-position controls",sorted(c.items()))
    assert c['overlaps'] and c['new at units']


if __name__ == '__main__':
    controls()
    exhaustive()
