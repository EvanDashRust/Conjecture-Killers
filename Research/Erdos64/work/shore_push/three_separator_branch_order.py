"""Exact finite-order bound and physical witness for the three-port grammar."""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import json
import sys

from three_separator_profiles import Grammar

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reviewer"))
from width3_physical_audit import add_edges, dirty, identify, profile, sites
from width3_physical_audit import step as physical_step


def exact_rules():
    grammar = Grammar(16)
    rules = defaultdict(dict)
    states = set()
    history = []
    while True:
        found = states.copy()
        for degrees, children, direct in grammar.branch(sorted(states)):
            masks = grammar.compose(children, direct)
            if masks is None:
                continue
            key = degrees, masks
            found.add(key)
            child_states = tuple(s for _, s in children)
            rules[key].setdefault(child_states, (children, direct))
        history.append(len(found))
        if found == states:
            return rules, history
        states = found


def largest_orders(rules):
    active = set()
    choice = {}

    @cache
    def largest(key):
        assert key not in active, "productive recursive dependency"
        active.add(key)
        size, best = max(
            (1 + sum(largest(k) for k in children), children)
            for children in rules[key]
        )
        choice[key] = best
        active.remove(key)
        return size

    orders = {k: largest(k) for k in rules}
    return orders, choice


def physical_rules():
    representatives = {}
    while True:
        new = physical_step(representatives)
        if new.keys() == representatives.keys():
            break
        representatives = new
    productions = defaultdict(set)
    physical_step(
        representatives,
        record=lambda q, cost, children, rep: productions[q].add(tuple(children)),
    )
    return productions


def witness(key, rules, choice):
    children, direct = rules[key][choice[key]]
    graph = (0, 0, 0, 0)
    for labels, child in children:
        graph = identify(graph, witness(child, rules, choice), labels)
    return add_edges(graph, direct)


def main():
    rules, history = exact_rules()
    orders, choice = largest_orders(rules)
    physical_orders, _ = largest_orders(physical_rules())
    assert history == [1, 4, 14, 29, 44, 57, 60, 60]
    assert max(orders.values()) == max(physical_orders.values()) == 15

    @cache
    def attained_sizes(key):
        return frozenset(
            1 + sum(sizes)
            for children in rules[key]
            for sizes in product(*(attained_sizes(q) for q in children))
        )

    by_contacts = defaultdict(set)
    for state in rules:
        assert attained_sizes(state) == {orders[state]}
        by_contacts["".join(map(str, sorted(state[0])))].update(attained_sizes(state))
    key = min(k for k in orders if orders[k] == 15)
    graph = witness(key, rules, choice)
    assert len(graph) == 18 and not dirty(graph, anchors=len(graph))
    assert min(v.bit_count() for v in graph[3:]) >= 3
    physical = profile(graph)
    assert key[0] == tuple(q[0] for q in physical)
    assert key[1] == tuple(mask for q in reversed(physical) for mask in q[1:])
    data = {
        "boundary": [0, 1, 2], "interior_count": 15,
        "forbidden_cycle_lengths": [4, 8, 16],
        "signature": key,
        "edges": [[i, j] for i, mask in enumerate(graph) for j in sites(mask) if i < j],
    }
    print(json.dumps({
        "exact_labeled_state_counts": history,
        "labeled_maxima": sorted(Counter(orders.values()).items()),
        "physical_unlabeled_maxima": sorted(Counter(physical_orders.values()).items()),
        "all_interior_orders_by_contacts": {k: sorted(v) for k, v in sorted(by_contacts.items())},
        "maximizing_witness": data,
    }, indent=2))


if __name__ == "__main__":
    main()
