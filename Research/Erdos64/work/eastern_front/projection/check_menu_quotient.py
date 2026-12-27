"""Local replay for MenuQuotient.md. The graph proof is in the note."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, combinations_with_replacement

with redirect_stdout(StringIO()):
    from check_menu_forest import add, interval, long_word, paired, prices, shortcut


def routes(word, i, j):
    """Inclusive lists of internal vertices, with 0 for the owner."""
    assert i < j
    yield tuple(range(i, j + 1))
    owner = [k for k, c in enumerate(word, 1) if c in "DV"]

    def arm(a, b):
        direction = 1 if a <= b else -1
        return tuple(range(a, b + direction, direction))

    for p, q in combinations(owner, 2):
        if max(i, p) < min(j, q):
            yield arm(i, p) + (0,) + arm(q, j)


def check_path(word, path, pair):
    assert (path[0], path[-1]) == pair
    assert len(set(path)) == len(path)
    for a, b in zip(path, path[1:]):
        if min(a, b) == 0:
            assert word[max(a, b)-1] in "DV"
        else:
            assert abs(a - b) == 1


for word, (left, right) in paired.items():
    for pair in left:
        sums = {}
        for a in routes(word, *pair):
            for b in routes(word, *right):
                check_path(word, a, pair)
                check_path(word, b, right)
                if set(a).isdisjoint(b):
                    sums[len(a) + len(b) + 2] = (a, b)
        for price in (6, 9, 10):
            print(word, pair, right, price, sums[price])
for i, j in combinations([2, 4, 7, 8, 15, 16, 17], 2):
    menu = sorted(prices(long_word, i, j))
    assert menu[0] <= 6 and menu[-1] >= 16
    assert max(b-a for a, b in zip(menu, menu[1:])) <= 4
print("All 21 long-row pairs checked")
for word, i, j in [
        ("VAAVVAAV", 3, 6), ("DAXVVAAV", 1, 6),
        ("AAVVAXVD", 2, 5), ("AAAAAVVAXVD", 5, 8)]:
    menu = prices(word, i, j)
    assert interval(5, 8) <= menu
    print("Additional link", word, i, j, sorted(menu))
for a, b in combinations_with_replacement([interval(6, 8), shortcut], 2):
    assert interval(12, 16) <= add(a, b)
print("All shortcut pairs checked")

from check_menu_forest import extra_paired
for word, (left, options) in extra_paired.items():
    for right in options:
        totals = {len(a)+len(b)+2 for a in routes(word, *left)
                  for b in routes(word, *right) if set(a).isdisjoint(b)}
        assert {6, 9, 10} <= totals
        print(word, left, right, sorted(totals))

for j in [6, 7]:
    assert interval(5, 8) <= prices("DAXVVAAV", 1, j)
for i, j in [(1, 7), (2, 8), (3, 8)]:
    assert interval(5, 8) <= prices("DAAVVXAD", i, j)
print("Shared additional links checked")
