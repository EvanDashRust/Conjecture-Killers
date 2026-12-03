"""Eliminate residue-class variables in the one-hub physical arm test.

Run directly with Python 3.11+. Characteristic zero runs record every prime
inverted by elimination, so only the listed characteristics need rechecking.
The output concerns residue menus, not physical graphs.
"""
from itertools import combinations_with_replacement, product
from functools import cache
from math import gcd


@cache
def factors(n):
    divs = set()
    d = 2
    while d*d <= n:
        if n % d == 0:
            divs.add(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        divs.add(n)
    return divs


def row(terms=(), c=0):
    # Variables 0..7 are the residues at occupied forced classes, 8 is the
    # nonzero endpoint parameter. Last column is the affine constant.
    v = [0]*9 + [c]
    for i, k in terms:
        v[i] += k
    return tuple(v)


class Eliminate:
    def __init__(self, p):
        self.p = p
        self.inverted = set()

    def reduce(self, basis, v):
        for j, b in basis:
            if not v[j]:
                continue
            v = tuple(b[j]*x-v[j]*y for x,y in zip(v,b))
            if self.p:
                v = tuple(x % self.p for x in v)
            else:
                g = gcd(*v)
                if g > 1:
                    self.inverted.update(factors(g))
                    v = tuple(x//g for x in v)
        return v

    def add(self, basis, v):
        v = self.reduce(basis, v)
        j = next((i for i,x in enumerate(v) if x % self.p), None) if self.p else next(
            (i for i,x in enumerate(v) if x), None)
        if j is None:
            return basis
        if not self.p:
            self.inverted.update(factors(abs(v[j])))
        if j == 9:
            return None
        return sorted([*basis,(j,v)])

    def possible_ne(self, basis, v):
        reduced = self.reduce(basis, v)
        return any(x % self.p for x in reduced) if self.p else any(reduced)


def test_mask(elim, classes, shifts):
    # Each (t,h) is an available shift with mod-8 value t and mod-p value
    # h times the endpoint parameter. In a class touched by a unary/pair
    # avoidance equation every occupied field coordinate is forced equal.
    basis = []
    fixed = set()
    for t,h in shifts:
        conditions = []
        if (4+t)%8 == 0:
            conditions.append(((),4))
        for r in classes:
            if (r+5+t)%8 == 0:
                conditions.append((((r,1),),5))
                fixed.add(r)
        for r,s in combinations_with_replacement(classes,2):
            if (r+s+6+t)%8 == 0:
                conditions.append((((r,1),(s,1)),6))
                fixed.update((r,s))
        for terms,c in conditions:
            basis = elim.add(basis,row([*terms,(8,h)],c))
            if basis is None:
                return
    free = set(classes)-fixed
    par = row([(8,1)])
    if not elim.possible_ne(basis,par):
        return
    for r in classes:
        s = (r+1)%8
        if s not in classes:
            continue
        cb = basis if {r,s} & free else elim.add(basis,row([(s,1),(r,-1)],-1))
        if cb is None:
            continue
        # For pads k=0,1,2 choose transient exact 4 or a recurring value.
        for trans in product((False,True),repeat=3):
            eq = cb
            positives = [par]
            for k,exact in zip((0,1,2,4),(*trans,False)):
                i = ((4 if exact else 0)-k)%8
                if i not in classes:
                    eq = None
                    break
                if i in free:
                    continue
                if exact:
                    eq = elim.add(eq,row([(i,1)],k-4))
                    if eq is None:
                        break
                else:
                    positives.append(row([(i,1)],k))
            if eq is None or not all(elim.possible_ne(eq,v) for v in positives):
                continue
            for i,j in combinations_with_replacement(classes,2):
                if (i+j+1)%8 == 0 and ({i,j} & free or elim.possible_ne(
                        eq,row([(i,1),(j,1)],1))):
                    # Necessary survival only in finite characteristic: a
                    # union of nonzero tests can cover a small affine space.
                    return (classes,r,trans,i,j,eq)


def check(p):
    elim = Eliminate(p)
    survivors = {}
    for kind in ('reference','alternative'):
        for a,b in product(range(8),repeat=2):
            for d in ([0] if kind=='reference' else range(0,8,2)):
                if kind=='reference':
                    shifts = [(0,0),(2*a,2),(2*b,-2)]
                else:
                    # Reference tails already vanish in the odd field.
                    shifts = [(0,0),(2*a,0),(2*b,0),(d,1),
                              (2*a+d,1),(2*a+2*d,2)]
                for mask in range(1,256):
                    classes = tuple(i for i in range(8) if mask>>i & 1)
                    if 4 not in classes:
                        continue
                    result = test_mask(elim,classes,shifts)
                    if result:
                        survivors[kind,a,b,d] = result
                        break
    return survivors,elim.inverted


if __name__=='__main__':
    rational, bad = check(0)
    print('Characteristic zero candidates:', rational)
    print('Primes used in elimination:', sorted(bad))
    assert not rational
    for prime in sorted(bad-{2}):
        found,_ = check(prime)
        print('Characteristic',prime,'candidates:',found)
        assert not found
    menu = {4,7,8,9,14}
    arms = {2} | {s+3 for s in menu}
    sums = {x+y for x in arms for y in arms}
    target = {pow(2,k,56) for k in range(3,9)}
    assert target == {8,16,32}
    # For a=12, b=16 the reference phases defeat p-rigidity. Even when
    # a=0, b=28 the alternative gain 16 defeats the even-change conclusion.
    for shifts in ({0,24,32},{0,16,32}):
        assert not ({(z+h)%56 for z in sums for h in shifts} & target)
    print('Nonprimitive modulus 56: reference (12,16) and alternate 16 survive.')
