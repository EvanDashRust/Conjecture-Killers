"""Enumerate all production shapes and attainable interior orders of clean stems."""
from collections import defaultdict
from itertools import product
from graphlib import TopologicalSorter
from three_tree_fragments import fixedpoint, expand, sym


def grammar(states):
    productions = defaultdict(set)
    def add(parent,bare,children):
        productions[parent].add(tuple(sorted(sym(child) for face,child in children)))
    expand(states,add)
    return productions


def orders(productions):
    dependencies = {p:{child for body in bodies for child in body}
                    for p,bodies in productions.items()}
    sizes = {}
    for p in TopologicalSorter(dependencies).static_order():
        sizes[p] = {1+sum(values) for body in productions[p]
                    for values in product(*(sizes[c] for c in body))}
    return sizes


if __name__=='__main__':
    states,_ = fixedpoint()
    productions = grammar(states)
    sizes = orders(productions)
    for p in sorted(sizes,key=lambda k:(max(sizes[k]),k)):
        print('contacts',p[0],'interior orders',sorted(sizes[p]),'productions',len(productions[p]))
