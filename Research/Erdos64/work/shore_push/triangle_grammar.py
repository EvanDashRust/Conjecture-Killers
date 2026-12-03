"""Physical terminal spectra of recursive triangle substitutions with three sockets."""
from itertools import combinations_with_replacement, permutations, product
from functools import cache


def plus(*spectra, joins):
    return frozenset(joins + sum(row) for row in product(*spectra))


def dyadic(values):
    return any(x >= 4 and x & (x - 1) == 0 for x in values)


def canon(menus):
    return tuple(sorted(tuple(sorted(p)) for p in menus))


BARE = canon([[0]] * 3)


@cache
def parents(keys):
    """In child i use turn menus (left-right, outer-left, outer-right)."""
    result = set()
    for row in product(*(set(permutations(k)) for k in keys)):
        if dyadic(plus(*(k[0] for k in row), joins=3)):
            continue
        outer = []
        for i in range(3):
            j, k = (i+1)%3, (i+2)%3
            direct = plus(row[i][2], row[j][1], joins=1)
            indirect = plus(row[i][1], row[k][0], row[j][2], joins=2)
            outer.append(direct | indirect)
        result.add(canon(outer))
    return result


def closure(seeds):
    size = dict(seeds)
    while True:
        fresh = {}
        for ks in combinations_with_replacement(size, 3):
            n = sum(size[k] for k in ks)
            for key in parents(ks):
                if key in size and size[key] != n:
                    raise ValueError(('distinct orders for profile', size[key], n, key))
                fresh[key] = n
        if fresh.keys() <= size.keys():
            return size
        size.update(fresh)


def interval(a, b):
    return tuple(range(a,b+1))


if __name__ == '__main__':
    seven_b = canon([interval(2,6)]*3)
    for seeds in ({BARE:1}, {BARE:1, seven_b:7}):
        size = closure(seeds)
        print('seeds',list(seeds.values()))
        for key,n in sorted(size.items(), key=lambda p:p[1]):
            print(n, [(p[0],p[-1]) if len(p)==p[-1]-p[0]+1 else p for p in key])
