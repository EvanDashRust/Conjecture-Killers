"""Arithmetic and turning paths in the directed graph of conflicts."""
from itertools import combinations_with_replacement

menus = [{3,4,7}, {2,5,6,9}, set(range(5,11)), {4,7,8,9,10}]
assert all(max(m) >= 2*min(m) for m in menus)
assert all(max(b-a for a, b in zip(sorted(m), sorted(m)[1:])) <= 3 for m in menus)
for k in range(1,7):
    failed = []
    checked = 0
    for spec in combinations_with_replacement(range(4),k):
        checked += 1
        sums = {0}
        for u in spec:
            sums = {a+b for a in sums for b in menus[u]}
        if not any((x & (x-1)) == 0 for x in sums):
            failed.append(spec)
        if k == 6:
            assert any(set(range(x, 2*x+1)) <= sums for x in sums)
    assert failed == ([(0,0,0)] if k == 3 else [])
    print('menus', k, 'tested', checked, 'misses', failed)

O = (1,4,5,8)
for i, menu in [(3,0),(1,1),(8,1)]:
    lengths = {2+abs(i-a) for a in O}
    print('ordinary', i, sorted(lengths))
    assert menus[menu] <= lengths
for i, j, menu in [(3,8,2), (1,8,3)]:
    lengths = {2+j-i}
    lengths.update(4+abs(i-a)+abs(j-b) for a in O for b in O
                   if max(i,a)<min(j,b))
    print('paired', i, j, sorted(lengths))
    assert menus[menu] <= lengths
