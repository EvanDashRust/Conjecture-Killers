"""Finite routing controls. Run python -B check_three_contact_marks.py."""

from collections import Counter
from itertools import combinations, permutations
from random import Random

EXTERIOR = ('x', 'y', 'z')
TERMS = set(EXTERIOR)


class Graph:
    def __init__(self):
        self.N = {}
        for a, b in combinations(EXTERIOR, 2):
            self.edge(a, b)

    def edge(self, a, b):
        assert a != b and b not in self.N.get(a, set())
        self.N.setdefault(a, set()).add(b)
        self.N.setdefault(b, set()).add(a)

    def inside(self):
        return set(self.N) - TERMS

    def components(self, target):
        remaining = set(target)
        result = []
        while remaining:
            v = remaining.pop()
            found = {v}
            todo = [v]
            while todo:
                for w in self.N[todo.pop()] & remaining:
                    remaining.remove(w)
                    found.add(w)
                    todo.append(w)
            result.append(found)
        return result

    def three_connected(self):
        V = set(self.N)
        return len(V) >= 4 and min(map(len, self.N.values())) >= 3 and all(
            len(self.components(V-{a,b})) == 1 for a,b in combinations(V,2))

    def conditions(self):
        U = self.inside()
        assert self.three_connected()
        assert len(self.components(U)) == 1
        ports = [self.N[t]&U for t in EXTERIOR]
        assert all(ports) and sum(map(len,ports)) <= 4
        unary = all(len(self.N[next(iter(L))]) <= 3 for L in ports if len(L)==1)
        cuts = [(v,self.components(U-{v})) for v in U]
        sides = all(len(self.N[v]&piece) <= 2
                    for v,parts in cuts if len(parts)>1 for piece in parts)
        return unary, sides

    def interior_edges(self):
        U = self.inside()
        return [(a,b) for a in sorted(U) for b in sorted(self.N[a]&U) if a < b]

    def masks(self):
        E = self.interior_edges()
        bit = {tuple(sorted(e)): 1<<j for j,e in enumerate(E)}
        U = self.inside()
        all_masks = {}
        for a,b in combinations(EXTERIOR,2):
            current = set()
            def walk(v, used, mask):
                if b in self.N[v]:
                    current.add(mask)
                for w in self.N[v]&U-used:
                    walk(w, used|{w}, mask|bit[tuple(sorted((v,w)))])
            for v in self.N[a]&U:
                walk(v, {v}, 0)
            assert current
            all_masks[a+b] = current
        return all_masks

    def check(self, marks, expected, masks=None):
        E = self.interior_edges()
        index = {tuple(sorted(edge)): j for j,edge in enumerate(E)}
        chosen = sum(1<<index[tuple(sorted(e))] for e in marks)
        assert chosen.bit_count() == len(marks) >= 16
        if masks is None:
            masks = self.masks()
        good = set()
        for pair, family in masks.items():
            if any((p & chosen).bit_count() >= 2 for p in family):
                good.add(pair)
        if expected:
            assert len(good) >= 2
            assert set("".join(good))==TERMS
        return sorted(good)


def fan(G, stem, h, mode, n=19):
    # Remove one rim vertex of a wheel. The remaining two terminal
    # leaves on its rim path each need one outside incidence.
    center = stem+"hub" if mode != "heavy_h" else h
    row = [stem+str(j) for j in range(n)]
    if mode != "heavy_h":
        row[-1] = h
    for j, v in enumerate(row):
        G.edge(v, center)
        if j:
            G.edge(row[j-1], v)
    G.edge(stem, row[0])
    G.edge('x', center if mode != "heavy_h" else row[-1])
    return [(v,center) for v in row]


def sample_prism():
    # Prism on 14 sites with one vertex removed.
    count = Counter()
    for repeat in (False,True):
        for roles in permutations(('L1','L6','R0')):
            F=Graph()
            for j in range(7):
                F.edge('R'+str(j),'R'+str((j+1)%7))
                if j:
                    F.edge('L'+str(j),'R'+str(j))
                if 1<=j<=5:
                    F.edge('L'+str(j),'L'+str(j+1))
            for t,v in zip(EXTERIOR,roles):
                F.edge(t,v)
            if repeat:
                F.edge('x','R3')
            assert F.conditions()==(True, True)
            masks=F.masks()
            for chosen in combinations(F.interior_edges(),16):
                good=F.check(chosen,True,masks)
                count[(repeat,len(good))]+=1
    print("prism mark tests by repeated contact and good pair count",sorted(count.items()))


def cut_examples():
    rng=Random(301216)
    tests = Counter()
    for method in ('joined','bridge','leaf'):
        F=Graph()
        heavy=fan(F,'y','h','heavy_a')
        if method=='leaf':
            F.edge('h','p')
            F.edge('p','x')
            F.edge('p','z')
        else:
            h2='h' if method=='joined' else 'k'
            if method=='bridge':
                F.edge('h','k')
            fan(F,'z',h2,'heavy_a',n=8)
        assert F.conditions()==(True,True)
        masks=F.masks()
        for marks in [heavy[:16]]+[rng.sample(F.interior_edges(),16) for _ in range(100)]:
            good=F.check(marks,True,masks)
            tests[(method,len(good))]+=1
    print("marked systems with high repeated entry", sorted(tests.items()))


def counterexamples():
    F=Graph()
    for j in range(34):
        F.edge('r'+str(j),'u')
        F.edge('r'+str(j),'r'+str((j+1)%34))
    for a,b in zip(EXTERIOR,('u','r1','r3')):
        F.edge(a,b)
    marks=[('u','r'+str(j)) for j in range(2,34,2)]
    assert F.conditions()==(False,True)
    pairs=F.check(marks,False)
    assert pairs==['yz']
    print("wheel good pairs",pairs)

    G=Graph()
    stars=fan(G,'y','h','heavy_h',n=34)
    G.edge('h','p')
    G.edge('p','x')
    G.edge('p','z')
    assert G.conditions()==(True,False)
    pairs=G.check(stars[1:33:2],False)
    assert pairs==['xy']
    print("cut-side counterexample good pairs",pairs)


if __name__=='__main__':
    sample_prism()
    cut_examples()
    counterexamples()
