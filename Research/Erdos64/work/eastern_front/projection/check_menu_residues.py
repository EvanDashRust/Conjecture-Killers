"""Check local diagrams and bounded residue arithmetic in MenuResidues.md."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product

with redirect_stdout(StringIO()):
    from check_menu_forest import R, interval, long_word, paired, prices, shortcut
    from check_menu_quotient import routes, check_path


def compatible(word, left, right):
    assert R <= prices(word, *left)
    assert R <= prices(word, *right)
    for i, j in product(left, right):
        menu = prices(word, i, j)
        assert interval(6, 8) <= menu or shortcut <= menu
    total = set()
    for path in routes(word, *left):
        for other in routes(word, *right):
            check_path(word, path, left)
            check_path(word, other, right)
            if set(path).isdisjoint(other):
                total.add(len(path) + len(other) + 2)
    assert {6, 9, 10} <= total
    print(word, left, right, sorted(total))


for w, (options, right) in paired.items():
    for left in options:
        compatible(w, left, right)
assert 8 in prices(long_word, 7, 8)
assert 4 in prices(long_word, 15, 17)
for far in [(15, 16), (16, 17)]:
    compatible(long_word, (7, 8), far)
for w, i in [("VAAVV", 2), ("DAXVV", 1)]:
    assert {3, 6, 7} <= prices(w, i, i+1)
for i in range(1, 4):
    assert {3, 6} <= prices("DAAD", i, i+1)
for i, j in [(1, 3), (1, 4), (2, 4)]:
    assert {4, 5} <= prices("DAAD", i, j)
assert {3, 6} <= prices("AVXAD", 4, 5)
print("Additional A, B and E offers checked")

for exponent in range(2, 16):
    k = 1 << exponent
    for a in range(1, k+1):
        b = k-a
        assert b % 3 <= a and b // 3 <= (b+1) // 2
    j = k % 3
    assert 0 <= (k-4*j) // 3 and (k-4*j) % 3 == 0
    assert j + (k-4*j) // 3 <= k // 2
    if j == 2:
        assert (3*k+4).bit_count() == 3
print("Increment counts checked through length 32768")

for word, pair in [
        ("AAAVD", (3, 5)), ("AVAAD", (3, 5)), ("DAAVV", (1, 3)),
        ("DAXVD", (1, 5)), ("DVAAV", (1, 3))]:
    assert {4, 5} <= prices(word, *pair)
for i in [1, 2]:
    assert {3, 6, 7} <= prices("DAAVV", i, i+1)
print("Cost-one A and E options checked")
