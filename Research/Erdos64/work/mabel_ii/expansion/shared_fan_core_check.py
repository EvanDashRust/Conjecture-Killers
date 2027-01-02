"""Independent finite checks for shared_fan_core.md. Run python -B."""
from itertools import combinations
from random import Random
import networkx as nx


def bits(a):
    while a:
        b = a & -a
        yield b
        a ^= b


def masks(g):
    return [sum(1 << v for v in g[u]) for u in range(len(g))]


def component(ad, start, omitted):
    seen = todo = start
    while todo:
        v = todo & -todo
        todo ^= v
        new = ad[v.bit_length()-1] & ~(seen | omitted)
        todo |= new
        seen |= new
    return seen


def losses(vertices):
    yield 0
    for u in bits(vertices):
        yield u
    for a, b in combinations(bits(vertices), 2):
        yield a | b


def possible_ends(ad, v, z, vs):
    ans = 0
    # Removing v first lists the potential final neighbors of v.
    for d in losses(vs & ~(v | z)):
        reach = component(ad, z, d | v)
        last = ad[v.bit_length()-1] & reach
        if last.bit_count() == 1:
            ans |= last
    return ans


def ok(ad, target, ds):
    for d in ds:
        rem = target & ~d
        start = rem & -rem
        if rem & ~component(ad, start, d):
            return False
    return True


def trim(ad, target, ds):
    cur = ad[:]
    for i in range(len(cur)):
        for v in bits(cur[i] >> (i+1)):
            j = v.bit_length() + i
            cur[i] ^= 1 << j
            cur[j] ^= 1 << i
            if not ok(cur, target, ds):
                cur[i] ^= 1 << j
                cur[j] ^= 1 << i
    return cur


def min_blocker(ad, target, v, vs):
    for k in range(len(ad)):
        for rem in combinations(bits(vs & ~v), k):
            if not (component(ad, v, sum(rem)) & (target & ~v)):
                return sum(rem)
    raise AssertionError("blocker missing")


def verify_terminal(g, ad, target, ds, direct):
    vs = (1 << len(g))-1
    sub = trim(ad, target, ds)
    assert ok(sub, target, ds)
    for i, nbrs in enumerate(sub):
        v = 1 << i
        if len(g) < 11:
            zset = min_blocker(ad, target, v, vs)
        else:
            aux = g.copy()
            aux.add_edges_from((len(g), j) for j in range(len(g)) if j != i and target >> j & 1)
            zset = sum(1 << j for j in nx.minimum_node_cut(aux, i, len(g)))
            assert not component(ad, v, zset) & (target & ~v)
        cover = 0
        for z in bits(zset):
            ends = possible_ends(sub, v, z, vs)
            assert ends.bit_count() <= 6
            cover |= ends
        assert nbrs == cover and nbrs.bit_count() <= 6*zset.bit_count()
        if direct:
            sink = len(g)
            h = g.copy()
            h.add_edges_from((sink, j) for j in range(sink) if j != i and target >> j & 1)
            got = sum(1 for _ in nx.node_disjoint_paths(h, i, sink)) if nx.has_path(h, i, sink) else 0
            assert got == zset.bit_count()


def atlas():
    fc = ac = samples = peak = 0
    for i, g in enumerate(nx.graph_atlas_g()):
        n = len(g)
        if n < 2:
            continue
        ad = masks(g)
        vs = (1 << n)-1
        ds = list(losses(vs))
        for v in bits(vs):
            for z in bits(vs & ~v):
                arity = possible_ends(ad, v, z, vs).bit_count()
                assert arity <= 6
                peak = max(peak, arity)
                ac += 1
        for y in range(1, vs+1):
            if y.bit_count() < 4 or not ok(ad, y, ds):
                continue
            direct = (i + y) % 61 == 0
            verify_terminal(g, ad, y, ds, direct)
            samples += n * direct
            fc += 1
    print(f"Atlas ordered end pairs {ac}, largest exposed count {peak}")
    print(f"Atlas qualifying target sets {fc}, independent disjoint-flow counts {samples}")


def tree_example():
    # Four last edges, by retaining one of two halves, then one of two leaves.
    g = nx.balanced_tree(2, 2)
    g.add_edges_from((7, v) for v in range(3, 7))
    count = possible_ends(masks(g), 1 << 7, 1, 255).bit_count()
    assert count == 4
    print("Binary witness, four exposed last edges")


def random_tests():
    rng = Random(20270102)
    count = fans = 0
    for n in range(8, 17):
        for j in range(6):
            g = nx.wheel_graph(n)
            for _ in range(n):
                g.add_edge(*rng.sample(range(n), 2))
            for _ in range(4):
                a, b = rng.sample(range(n), 2)
                g.add_edges_from([(a, len(g)), (len(g), b)])
            # All original wheel sites retain their three-way connectivity.
            # The added degree-two sites need not be targets.
            y = sum(1 << v for v in rng.sample(range(n), 4+j % 4))
            ad = masks(g)
            ds = list(losses((1 << len(g))-1))
            assert ok(ad, y, ds)
            verify_terminal(g, ad, y, ds, j == 0)
            count += 1
            fans += len(g) * (j == 0)
    print(f"Damaged-wheel target sets {count}, independent disjoint-flow counts {fans}")


if __name__ == "__main__":
    atlas()
    tree_example()
    random_tests()
