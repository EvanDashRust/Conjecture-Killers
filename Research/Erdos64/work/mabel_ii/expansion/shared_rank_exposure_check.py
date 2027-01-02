"""Run python -B shared_rank_exposure_check.py with NetworkX."""
from fractions import Fraction
from random import Random
from math import ceil
import networkx as nx

rng = Random(8031)


def circuit_trials():
    tests = 0
    for _ in range(100):
        h = rng.randint(3,7)
        K = nx.cycle_graph(h)
        y = 1
        marker = (0,h-1)
        rail = list(range(h,h+rng.randint(3,9)))
        # Attach a genuine short connector at one start.
        X = K.copy()
        nx.add_path(X,rail)
        v = rng.choice(rail)
        c = rng.choice(sorted(set(K)-{y}))
        X.add_edge(v,c)
        for target in rail:
            J = X.copy()
            arm = [y,100,101,target]
            nx.add_path(J,arm)
            block = max(nx.biconnected_components(J),key=len)
            assert set(K)<=block and set(arm)<=block
            F = nx.Graph(J.subgraph(block))
            F.remove_edge(*marker)
            paths = list(nx.all_simple_paths(F,*marker))
            for a,b in zip(arm,arm[1:]):
                assert any((a,b) in zip(p,p[1:]) or (b,a) in zip(p,p[1:]) for p in paths)
                tests += 1
    return tests


def budgets():
    tested = 0
    for i in range(1,50):
        a = Fraction(i,50)
        t = ceil(6/a)+1
        for j in range(1,25):
            eps = Fraction(j,100)
            zeta = eps/(4*(t+1))
            assert (1-zeta)**(t+1)>=1-eps
            assert (1-zeta)**t>=Fraction(1,2)
            assert t*a/4>1
            for rho in (Fraction(1,4),Fraction(1,2),Fraction(3,4)):
                t2 = ceil(6/(a*rho))+1
                z2 = eps/(4*(t2+1))
                assert 1-z2+z2/4<1
                assert (t2+1)*z2<eps and t2*a*rho/2>1
            tested += 1
    return tested


if __name__=="__main__":
    print("Designated-link circuits",circuit_trials())
    print("Finite depth budgets",budgets())
