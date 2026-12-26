"""Finite part of direct_unary.md. All graph edges here have true costs.

The input to the calculation is the written list of rigid shapes.
We build all words of four nonseries steps, ignoring the price or
structure of any unexposed innermost child except through congruence.
"""
from itertools import product
from sys import version_info

# Names include both choices for which pole meets the two stretches.
NAMES = ('P1', 'P2', 'RL', 'RR', 'TL', 'TR')
OUT = dict(zip(NAMES, (1, 2, 3, 3, 3, 3)))
IN = dict(zip(NAMES, (1, 2, 0, 0, 0, 0)))


def real_graph(word):
    # A vertex name is an index. Each stretch creates one private W site.
    vertices = [set(), set()]
    w_sites = set()

    def new():
        vertices.append(set())
        return len(vertices)-1

    def edge(x, y):
        assert x != y
        assert y not in vertices[x]
        vertices[x].add(y)
        vertices[y].add(x)

    def link(x, y, length):
        assert length in (1, 2)
        if length == 1:
            edge(x, y)
        else:
            z = new()
            w_sites.add(z)
            edge(x, z)
            edge(z, y)

    def move(x, length):
        if length == 0:
            return x
        y = new()
        link(x, y, length)
        return y

    x, y = 0, 1
    for a, b, tag in word:
        x, y = move(x, a), move(y, b)
        if tag.startswith('P'):
            link(x, y, OUT[tag])
            continue
        s, t = (x, y) if tag[1] == 'L' else (y, x)
        x, y = new(), new()
        if tag.startswith('R'):
            for v in (x, y):
                link(s, v, 2)
                link(t, v, 1)
        else:
            for i,j in ((s,x), (s,y), (x,y)):
                u = new()
                edge(t, u)
                link(i, u, 2)
                link(j, u, 2)
    return vertices, w_sites


def admissible(word):
    g, w = real_graph(word)
    for adj in g:
        ws = adj & w
        if len(ws) >= 3:
            return False
        if len(ws) == 2 and any((g[v] & w) - ws for v in adj-w):
            return False

    def cycle(path):
        if len(path) in (4, 8) and path[-1] in g[path[0]]:
            return True
        return (len(path) < 8 and
                any(cycle(path+[w]) for w in g[path[-1]]
                    if w > path[0] and w not in path))
    return not any(cycle([v]) for v in range(len(g)))


def successors(g, word):
    prev = word[-1][2]
    for a, b, tag in product(range(3), range(3), NAMES):
        if tag.startswith('T') and g != 4:
            continue
        if a+b == 0 and tag.startswith('P') and prev.startswith('P'):
            continue
        delta = a+b+OUT[tag]-IN[prev]
        assert -7 <= delta <= 7
        if delta % g:
            continue
        # Deliberately do not impose that T* has to be last.
        yield word+((a, b, tag),)


def test():
    for g in range(3, 9):
        words = [((0, 0, tag),) for tag in NAMES if tag[0] != 'T' or g == 4]
        assert all(admissible(word) for word in words)
        counts = [len(words)]
        for length in range(2, 5):
            candidates = [w for word in words for w in successors(g, word)]
            words = [w for w in candidates if admissible(w)]
            assert not any(tag[0] == 'T' for word in words for _,_,tag in word[:-1])
            counts.append((len(candidates), len(words)))
        print('modulus', g, 'initial, (tested, retained)', *counts)
        assert not words


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    test()
    print('PASS. No direct-free four-entry word under the stated reduction.')
