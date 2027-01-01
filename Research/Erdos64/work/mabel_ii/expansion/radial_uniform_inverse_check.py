"""Finite geometry of block persistence under contact deletions.

Run with assertions and NetworkX. These tests impose no dyadic or uniform
comparison assumptions on the fixtures.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from random import Random
import re
import networkx as nx

HERE = Path(__file__).resolve().parent
R = Random(822062)
C = Counter()


def refs():
    for url in re.findall(r"\]\(([^)]+)\)", (HERE/"radial_uniform_inverse.md").read_text(encoding="utf8")):
        if "://" in url or url.endswith("_check.txt"):
            continue
        name, _, anchor = url.partition("#")
        p = HERE/name
        assert p.is_file(), url
        if anchor:
            hs = (x.lstrip("# ").lower() for x in p.read_text(encoding="utf8").splitlines()
                  if x.startswith("#"))
            assert anchor in {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in hs}, url
        C["local references"] += 1


def grids():
    for _ in range(175):
        r, s = R.randrange(4, 10), R.randrange(4, 10)
        rows = [set() for i in range(r)]
        cols = [set() for j in range(s)]
        G = nx.Graph()
        for i in range(r):
            for j in range(s):
                # Several actual common vertices can be pendant through
                # one articulation. Only distinct incident pairs are charged.
                shared = list(range(len(G), len(G)+R.randrange(1, 5)))
                rows[i].update(shared)
                cols[j].update(shared)
                G.add_nodes_from(shared)
                nx.add_path(G, shared)
        for bucket in rows+cols:
            group = sorted(bucket)
            R.shuffle(group)
            shape = R.randrange(3)
            if shape == 0:
                nx.add_path(G, group)
            if shape == 1:
                G.add_edges_from((group[0],x) for x in group[1:])
            if shape == 2:
                G.add_edges_from((x, R.choice(group[:i])) for i,x in enumerate(group) if i)
        for _ in range(8):
            disabled = set(R.sample(sorted(G),R.randint(0, min(r,s)-3)))
            rs = [row for row in rows if not row & disabled]
            cs = [col for col in cols if not col & disabled]
            S = set().union(*rs,*cs)
            H = G.subgraph(S)
            marks = {max(X & Y) for X in rs for Y in cs}
            assert len(marks) == len(rs)*len(cs)
            blocks = list(nx.biconnected_components(H))
            assert max(map(len,blocks)) >= len(marks)
            for x in list(nx.articulation_points(H)):
                assert max(len(Q & marks) for Q in nx.connected_components(
                    nx.restricted_view(H,[x],[]))) >= len(marks)-1
                C["centroid at a block tests"] += 1
            C["deletion families"] += 1
            C["surviving distinct pairs"] += len(marks)

    # A deterministic sharp case. Attach one pendant site to every
    # intersection and use only that site for each mark.
    for r in range(3, 14):
        G = nx.grid_2d_graph(r,r)
        marks = set()
        for i,j in list(G):
            y = (i,j,1)
            G.add_edge((i,j),y)
            marks.add(y)
        big = max(nx.biconnected_components(G), key=len)
        assert len(big) == len(marks) and not (big & marks)
        for x in big:
            assert max(len(Q & marks) for Q in nx.connected_components(
                nx.restricted_view(G,[x],[]))) == len(marks)-1
            C["sharp displaced marks"] += 1


def splits():
    # Abstract sharp near-half sides and cuts with duplicate tokens.
    for _ in range(500):
        n = R.randrange(10**5, 10**7)
        h = R.randrange(1,n)
        scale = R.randint(2,65)
        J = 2
        denom = F(1,scale)
        a = F(1)
        while a > denom:
            a *= F(3,4)
            J += 1
        order = [n]
        total = paid = 0
        while order:
            v = order.pop()
            if v*scale < n or R.randrange(10) == 0:
                continue
            x = R.randrange(max(1,v//7), v//2+1)
            y = R.randrange((h*x)//(64*J*n)+1)
            assert x+y <= 3*v/4
            paid += x
            total += y
            order.extend((v-x,x+y))
            C["recursive split budgets"] += 1
        assert paid <= J*(n+total)
        assert 8*total < h
        C["terminal charges"] += 1


if __name__ == "__main__":
    refs()
    grids()
    splits()
    for name, value in sorted(C.items()):
        print(name, "=", value)
    print("PASS finite cut accounting and physical contact geometry, no asymptotic verification.")
