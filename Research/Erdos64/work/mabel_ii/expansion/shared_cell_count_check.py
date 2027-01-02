"""Run python -B shared_cell_count_check.py with NetworkX."""
from itertools import combinations, product
from functools import lru_cache
from math import log,sqrt,ceil
import networkx as nx


def exacts():
    comparisons = exact = one = two = 0
    for W in nx.graph_atlas_g():
        n = len(W)
        if not 1<=n<=4 or not nx.is_connected(W):
            continue
        sets = [frozenset(v for v in W if (a>>v)&1) for a in range(1,1<<n)]
        @lru_cache(None)
        def links(a,b):
            result = set()
            for x,y in product(a,b):
                result.update(tuple(p) for p in nx.all_simple_paths(W,x,y))
            return result
        @lru_cache(None)
        def lengths(a,b):
            return {len(path)+1 for path in links(a,b)}
        for root,left,right in product(sets,sets,sets+[frozenset()]):
            L = lengths(root,left)
            if not L:
                raise AssertionError("coincident feet should give a path")
            R = lengths(root,right)
            if right:
                comparisons += 1
                if max(L)!=max(R):
                    # A longer same-side terminal must use the gap
                    # left by the first. No two maxima fit this test.
                    assert max(lengths(left,right))>abs(max(L)-max(R))
            if len(L)!=1 or len(R)>1:
                continue
            all_paths = links(root,left)|links(root,right)
            covered = {v for path in all_paths for v in path}
            if len(covered)<n:
                continue
            exact += 1
            # Give each bivalent an incidence to a fresh forbidden label.
            true_degree = {v: W.degree(v) + sum(v in a for a in (root,left,right))
                           for v in W}
            if min(true_degree.values())<2:
                continue
            two_sites = {v for v in W if true_degree[v]==2}
            # Exclude squares through a folded site and through the
            # active labels. Direct incidence to a label is unique.
            if any(set(W[u]) & set(W[v]) for u,v in combinations(two_sites,2)):
                continue
            if any(len(a&b)>=2 for a,b in combinations((root,left,right),2)):
                continue
            assert nx.is_tree(W) and len(root)==1
            if not right:
                assert len(left)==1 and n<=2
                assert max(L)<=3
                one += 1
            else:
                assert max(L|R)<=10*(1+len(two_sites))
                assert min(lengths(left,right))<max(L)+max(R)
                two += 1
    print("Same-side tests, exact classes, retained 1 and 2 targets",comparisons,exact,one,two)


def clocks():
    for arms in product((1,2),repeat=5):
        assert any(j-i+arms[j]+arms[i] in (4,8)
                   for i,j in combinations(range(5),2))
    for v in range(1,2001):
        M = 1+v
        u = ceil(sqrt(M/log(2*M)))+2
        assert u*u*log(2*M)>v
    print("Arm blocks and descent budgets",32,2000)


if __name__=="__main__":
    exacts()
    clocks()
