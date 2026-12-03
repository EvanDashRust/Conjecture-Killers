"""Cross-check physical encounter reconnections against principal nullity."""

from itertools import product


def pairings(sites):
    if not sites:
        yield ()
        return
    first, *rest = sites
    for i, site in enumerate(rest):
        for matching in pairings(rest[:i] + rest[i + 1 :]):
            yield ((first, site),) + matching


def circuit_count(pairs, transitions):
    size = 2 * len(pairs)
    parent = list(range(size))

    def root(x):
        while x != parent[x]:
            x = parent[x]
        return x

    for (a, b), transition in zip(pairs, transitions):
        ia, ib = (a - 1) % size, (b - 1) % size
        if transition == 0:
            joins = ((ia, a), (ib, b))
        elif transition == 1:
            joins = ((ia, b), (a, ib))
        else:
            joins = ((ia, ib), (a, b))
        for first, second in joins:
            parent[root(first)] = root(second)
    return len({root(i) for i in range(size)})


def principal_nullity(pairs, transitions):
    active = [i for i, t in enumerate(transitions) if t]
    basis = {}
    for row in active:
        a, b = pairs[row]
        bits = 0
        for col in active:
            c, d = pairs[col]
            crosses = a < c < b < d or c < a < d < b
            if crosses or (row == col and transitions[row] == 2):
                bits |= 1 << col
        while bits:
            top = bits.bit_length() - 1
            if top not in basis:
                basis[top] = bits
                break
            bits ^= basis[top]
    return len(active) - len(basis)


def check(limit):
    total = 0
    for size in range(1, limit + 1):
        checked = 0
        for pairs in pairings(list(range(2 * size))):
            for transitions in product(range(3), repeat=size):
                count = circuit_count(pairs, transitions)
                assert count == 1 + principal_nullity(pairs, transitions), (pairs, transitions)
                checked += 1
        total += checked
        print(f'{size} encounters-pairs: {checked} states')
    print(f'Total checked: {total}')


if __name__ == '__main__':
    check(5)
