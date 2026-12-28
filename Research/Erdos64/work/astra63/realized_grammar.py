"""Exact price grammar and literal gluing for realized_grammar.md.

This is a finite reference implementation. B is a supplied logical cutoff.
It is NEVER certified by running this file. A positive coverage result with
an unproved B is only a bounded test. No comparison oracle is called.
Use Python 3.10+ with assertions enabled. No third-party packages.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import ceil
from typing import Iterator


Menu = frozenset[int]
Edge = tuple[int, int]


def power(x: int) -> bool:
    return x >= 4 and x & (x - 1) == 0


def plus(values: Menu, offset: int) -> Menu:
    return frozenset(x + offset for x in values)


def combine(terms, offset=0) -> Menu:
    values = frozenset([offset])
    for term in terms:
        values = frozenset(x + y for x in values for y in term)
    return values


def passes(A: Menu, J, delta) -> bool:
    p = max(A)
    if p <= J:
        return True
    last = -1
    for y in sorted(A):
        if y != last + 1:
            start = y
        if y - 2 * start >= delta * p:
            return True
        last = y
    return False


@dataclass(frozen=True)
class Slot:
    # The bare type has no children. Otherwise a lead bit 1 is a real edge.
    A: Menu
    open_order: int
    contacts: tuple[int, int]
    children: tuple[Body, ...]
    joins: tuple[int, ...]


BARE = Slot(frozenset([1]), 0, (1, 1), (), ())


@dataclass(frozen=True)
class Body:
    L: Menu
    order: int
    anchors: int
    edges: tuple[Edge, ...]
    slots: tuple[Slot, ...]


def based(terms: tuple[Body, ...], joins: tuple[int, ...]) -> Slot:
    assert terms and len(joins) == len(terms) + 1
    assert set(joins) <= {0, 1}
    A = combine((v.L for v in terms), sum(joins))
    n = sum(v.order for v in terms) - joins.count(0)
    return Slot(A, n, (2 - joins[0], 2 - joins[-1]), terms, joins)


def words(bodies: list[Body], cap: int, max_terms=None) -> Iterator[Slot]:
    """All serial records up to permutations and the internal join order.

    The true spectra, cost in vertices and two outside flags are invariant
    under these permutations. Include every nonempty admissible multiset.
    """
    ordered = sorted(bodies, key=lambda t: (max(t.L), sorted(t.L)))
    todo = [((), 0, 0)]
    while todo:
        prefix, price, first = todo.pop()
        if max_terms is not None and len(prefix) >= max_terms:
            continue
        for i in range(first, len(ordered)):
            term = ordered[i]
            p = price + max(term.L)
            if p > cap:
                break
            terms = prefix + (term,)
            todo.append((terms, p, i))
            k = len(terms)
            for u, v in product(range(2), repeat=2):
                for w in range(min(k - 1, cap - p - u - v) + 1):
                    joins = (u,) + (1,) * w + (0,) * (k - 1 - w) + (v,)
                    yield based(terms, joins)


def slot_table(bodies: list[Body], cap, J, delta) -> list[Slot]:
    best = {(BARE.A, BARE.contacts): BARE}
    for s in words(bodies, cap):
        if passes(s.A, J, delta):
            key = s.A, s.contacts
            if key not in best or s.open_order < best[key].open_order:
                best[key] = s
    return list(best.values())


def covers(old: Slot, replacement: Slot) -> bool:
    return (replacement.A <= old.A
            and replacement.open_order <= old.open_order)


def connected(n, edges, deleted=()):
    unseen = set(range(n)) - set(deleted)
    if not unseen:
        return False
    todo = [unseen.pop()]
    while todo:
        u = todo.pop()
        for a, b in edges:
            if a == u or b == u:
                v = a + b - u
                if v in unseen:
                    unseen.remove(v)
                    todo.append(v)
    return not unseen


def rigid(n: int, edges: tuple[Edge, ...]) -> bool:
    if n < 4 or (0, 1) in edges or len(set(edges)) != len(edges):
        return False
    assert all(0 <= a < b < n for a, b in edges)
    deg = [0] * n
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
    if deg[:2] != [2, 2] or min(deg[2:]) < 3:
        return False
    marked = edges + ((0, 1),)
    return all(connected(n, marked, D) for D in combinations(range(n), 2))


def skeletons(B: int):
    yield 2, ((0, 1), (0, 1))
    for n in range(4, B + 1):
        # Up to relabeling, first neighbors are 2,3. The other pair
        # has intersection size zero, one or two, modulo symmetry.
        pairs = list(combinations(range(2, n), 2))
        for c, d in ((2, 3), (2, 4), (4, 5)):
            if d >= n:
                continue
            base = ((0, 2), (0, 3), (1, c), (1, d))
            for r in range(max(0, (3 * n - 9) // 2), len(pairs) + 1):
                for tail in combinations(pairs, r):
                    trial = base + tail
                    if rigid(n, trial):
                        yield n, trial


def routes(n, edges):
    """Lists of edge indices for simple terminal routes and circuits."""
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        adj[a].append((b, i))
        adj[b].append((a, i))
    paths, circuits = [], []
    for root in range(n):
        todo = [(root, {root}, ())]
        while todo:
            u, seen, used = todo.pop()
            if root == 0 and u == 1:
                paths.append(used)
            for v, i in adj[u]:
                if v == root and used and i > used[0] and i not in used:
                    circuits.append(used + (i,))
                elif v > root and v not in seen:
                    todo.append((v, seen | {v}, used + (i,)))
    return paths, circuits


def transition(n, edges, slots, paths, cycles, forbidden=power, *, excess_terminal=False):
    """Caller supplies generated templates and their correct route lists."""
    assert len(edges) == len(slots)
    deg = [0] * n
    unit = set()
    for (u, v), s in zip(edges, slots):
        deg[u] += s.contacts[0]
        deg[v] += s.contacts[1]
        if 1 in s.A:
            if (u, v) in unit:
                return None
            unit.add((u, v))
    if min(deg[:2]) < 2 or (max(deg[:2]) > 2) != excess_terminal:
        return None
    if any(d < 3 for d in deg[2:]):
        return None
    for cycle in cycles:
        prices = combine(slots[i].A for i in cycle)
        if any(map(forbidden, prices)):
            return None
    L = frozenset(x for route in paths for x in combine(slots[i].A for i in route))
    assert L and (excess_terminal or all(max(t.L) < max(L) for s in slots for t in s.children))
    return Body(L, n + sum(s.open_order for s in slots), n, edges, tuple(slots))


class Physical:
    """Expand the derivation into unit edges. Root anchor labels start at zero."""
    def __init__(self, n):
        self.n = n
        self.edges = set()
        self.todo = []

    def site(self):
        self.n += 1
        return self.n - 1

    def edge(self, x, y):
        e = tuple(sorted((x, y)))
        assert x != y and e not in self.edges
        self.edges.add(e)

    def attach(self, s, x, y):
        if not s.children:
            assert s == BARE
            self.edge(x, y)
            return
        previous = x
        for j, body in enumerate(s.children):
            a = self.site() if s.joins[j] else previous
            if a != previous:
                self.edge(previous, a)
            last = j + 1 == len(s.children)
            b = y if last and not s.joins[-1] else self.site()
            assert a != b
            self.todo.append((body, a, b))
            previous = b
        if s.joins[-1]:
            self.edge(previous, y)

    def build(self):
        while self.todo:
            body, a, b = self.todo.pop()
            names = [a, b] + [self.site() for _ in range(body.anchors - 2)]
            for (u, v), s in zip(body.edges, body.slots):
                self.attach(s, names[u], names[v])
        return self

    @classmethod
    def literal(cls, body):
        g = cls(2)
        g.todo.append((body, 0, 1))
        g.build()
        assert g.n == body.order
        return g

    @classmethod
    def close_chain(cls, slot):
        assert slot.joins[0] == slot.joins[-1] == 1
        g = cls(1)
        g.attach(slot, 0, 0)
        g.build()
        assert g.n == slot.open_order + 1
        return g


def witness(graph):
    """Check all simple cycles from the expanded edges, including after a wedge."""
    degrees = [0] * graph.n
    for u, v in graph.edges:
        degrees[u] += 1
        degrees[v] += 1
    assert graph.n and min(degrees) >= 2 and degrees.count(2) <= 1
    if 2 in degrees:
        q = degrees.index(2)
        earlier = list(graph.edges)
        extra = [q if i == q else graph.site() for i in range(graph.n)]
        for a, b in earlier:
            graph.edge(extra[a], extra[b])
    verify_candidate(graph)
    return graph


def verify_candidate(g):
    assert __debug__ and g.n > 0
    adj = [set() for _ in range(g.n)]
    for a, b in g.edges:
        assert 0 <= a < b < g.n and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    assert min(map(len, adj)) >= 3
    for r in range(g.n):
        todo = [(r, 1 << r)]
        while todo:
            u, bits = todo.pop()
            if r in adj[u] and power(bits.bit_count()):
                raise AssertionError("dyadic in reconstructed object")
            for v in adj[u]:
                if v > r and not bits & (1 << v):
                    todo.append((v, bits | (1 << v)))


def closing(body):
    if 1 not in body.L and not any(power(t + 1) for t in body.L):
        g = Physical.literal(body)
        g.edge(0, 1)
        return witness(g)
    if not any(power(t + 2) for t in body.L):
        return witness(Physical.close_chain(based((body,), (1, 1))))
    return None


def physical_core(g):
    """Return a nonempty minimum-degree-three subgraph, or None."""
    adj = [set() for _ in range(g.n)]
    for u, v in g.edges:
        adj[u].add(v)
        adj[v].add(u)
    todo = [v for v, N in enumerate(adj) if len(N) < 3]
    while todo:
        x = todo.pop()
        for y in adj[x]:
            adj[y].remove(x)
            if len(adj[y]) == 2:
                todo.append(y)
        adj[x].clear()
    ids = [x for x in range(g.n) if adj[x]]
    if not ids:
        return None
    names = {v: i for i, v in enumerate(ids)}
    sub = Physical(len(ids))
    for u, v in g.edges:
        if u in names and v in names:
            sub.edge(names[u], names[v])
    return sub


def oversaturated_output(B, options):
    # A one-defect output is possible even on a tied parent/child price.
    # Use only catalogued terms as inputs, with no parent price filter.
    for n, edges in skeletons(B):
        paths, cycles = routes(n, edges)
        for inputs in product(options, repeat=len(edges)):
            t = transition(n, edges, inputs, paths, cycles, excess_terminal=True)
            if t is not None:
                return witness(Physical.literal(t))
    return None


def word_cutoff(B, J, delta, D, gamma, partial):
    limits = []
    if gamma > delta:
        limits.append(ceil((1 + gamma) * (D + 1) / (gamma - delta)))
    if partial:
        # This rule needs the partial-region loss 3*n/B in the proof.
        limits.append(max(int(4 * J * B) + 1, D * D + 2 * D + 1))
    return min(limits, default=None)


def two_lead_coverage(alphabet, delta, order_free=False):
    """At J=1 normalize every letter by one actual passing chain or fail."""
    unresolved = [t for t in alphabet if not passes(plus(t.L, 2), 1, delta)]
    answers = {t.L: based((t,), (1, 1)) for t in alphabet if t not in unresolved}
    if unresolved:
        cap = max(max(t.L) for t in unresolved) + 1
        table = [s for s in slot_table(alphabet, cap, 1, delta)
                 if s.children and s.contacts == (1, 1)]
        for t in unresolved:
            for s in table:
                if s.A <= plus(t.L, 2) and (order_free or s.open_order <= t.order):
                    answers[t.L] = s
                    break
    return answers


def trial(B: int, J: Fraction, delta: Fraction, *, partial=False, order_free=False, two_leads=False):
    """Run the finite logic using a SUPPLIED, unverified regional B."""
    assert __debug__ and isinstance(B, int) and B >= 4
    assert isinstance(J, Fraction) and isinstance(delta, Fraction)
    assert J >= 1 and delta > 0
    assert partial or not order_free
    assert J == 1 or not two_leads
    scale = J * (1 + 1 / delta)
    cap, H = ceil(scale * B), ceil(1 + 2 * scale * B)
    catalog = {}
    tested = 0
    # Whole passes in place of individual price levels. Shorter derivations
    # propagate to children before a final unchanged pass.
    while True:
        changed = False
        options = slot_table(list(catalog.values()), cap, J, delta)
        for n, edges in skeletons(B):
            paths, cycles = routes(n, edges)
            pools = [[s for s in options
                      if (u >= 2 or s.contacts[0] == 1)
                      and (v >= 2 or s.contacts[1] == 1)] for u, v in edges]
            for inputs in product(*pools):
                tested += 1
                t = transition(n, edges, inputs, paths, cycles)
                if t is None or max(t.L) >= H:
                    continue
                out = closing(t)
                if out:
                    return "GRAPH", out
                if order_free:
                    core = physical_core(Physical.literal(t))
                    if core:
                        verify_candidate(core)
                        return "GRAPH", core
                L = t.L
                if max(L) - 2 * min(L) < 3 or not any(i + 1 in L for i in L):
                    if order_free:
                        return 'UNDECIDED_BODY_INPUT', t
                    continue
                if L not in catalog or t.order < catalog[L].order:
                    catalog[L] = t
                    changed = True
        if not changed:
            break
    alphabet = list(catalog.values())
    state = {"assumed_B": B, "assignments": tested, "body_menus": len(catalog)}
    if order_free:
        state["requires_raw_region"] = True
        out = oversaturated_output(B, options)
        if out:
            return "GRAPH", out
    if not alphabet:
        return "COVERED_AT_INPUT_BOUND_ONLY", state
    if two_leads:
        choices = two_lead_coverage(alphabet, delta, order_free)
        missed = [sorted(L) for L in catalog if L not in choices]
        if missed:
            state["unresolved"] = min(missed, key=lambda L: (max(L), L))
            return "UNDECIDED_TWO_LEADS", state
        state["chain_replacements"] = len(choices)
        return "COVERED_AT_INPUT_BOUND_ONLY", state
    D = max(1 + max(L) for L in catalog)
    gamma = min(Fraction(max(L) - 2 * min(L) - 1, 1 + max(L)) for L in catalog)
    count = word_cutoff(B, J, delta, D, gamma, partial)
    if count is None:
        return "UNDECIDED_MARGIN", state
    limit = 1 + D * (count - 1)
    # Keep the two checks independent. An unresolved open slot must not
    # suppress a later genuine closed-chain witness.
    table = slot_table(alphabet, limit, J, delta)
    misses = total = 0
    for slot in words(alphabet, limit, count - 1):
        total += 1
        if slot.joins[0] == slot.joins[-1] == 1 and not any(map(power, slot.A)):
            return "GRAPH", witness(Physical.close_chain(slot))
        if not passes(slot.A, J, delta) and not any(
                s.A <= slot.A if order_free else covers(slot, s) for s in table):
            misses += 1
    state.update(serial=total, missed=misses)
    return ("UNDECIDED_SUBSTITUTION" if misses else "COVERED_AT_INPUT_BOUND_ONLY"), state
