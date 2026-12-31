"""Inner inequalities for polynomial_power_spacing.md, including missing sites."""
from random import Random

rng = Random(640597)
stats = [0]*6


def power(x):
    return x > 0 and not x & (x-1)


def valid(word, a):
    return not a or all(not b or not power(a+b+2*d)
                        for d, b in enumerate(reversed(word), 1))


def check(word, s):
    n = len(word)
    h = word.count(0)
    cap = 1 << s
    assert n*9 <= h*9+10*(cap+h)*10**s
    stats[0] += 1
    stats[1] += bool(h)
    stats[2] += {i % 2 for i, x in enumerate(word) if x == 1} == {0, 1}
    spent = 0
    lower = set()
    for j in range(s+1):
        scale = 1 << j
        same = {i for i, v in enumerate(word) if v == scale}
        later = {i for i, v in enumerate(word) if v > scale}
        here = same | later
        for sign in (-1, 1):
            sources = {i for i in here if any(i+sign*(1 << k) in lower
                       for k in range(j, n.bit_length()))}
            assert len(sources) <= spent
            stats[3] += len(sources)
        missed = max(sum(i+direction*scale not in same for i in later)
                     for direction in (-1, 1))
        assert missed <= 2*len(later)-len(here)+scale+h+spent
        assert 4*spent <= 3*(cap+h)*(5**j-1)
        if j < s:
            first = {i+word[i]//2 for i in later}
            middle = {i-word[i]//2 for i in later}
            last = {x+2*cap for x in middle}
            assert len(first | last) == 2*len(later)
            assert len(first & lower) <= spent
            assert len(middle & lower) <= spent
            assert sum(x+2*cap in lower for x in middle & here) <= spent
            assert len((first | last)-here) <= 5*cap//2+2*h+3*spent
            assert missed <= 3*(cap+h)+4*spent
            stats[4] += len(first | last)
            stats[5] += len(last & lower)
        spent += missed
        lower |= same


def full(word, s):
    check(word, s)
    for j in range(s+1):
        if valid(word, 1 << j):
            full(word+(1 << j,), s)


def holes(word, s):
    if len(word) == 8:
        check(word, s)
        return
    for a in (0, 1, 2, 4):
        if valid(word, a):
            holes(word+(a,), s)


for s in range(4):
    full((), s)
holes((), 2)
for _ in range(1500):
    s = rng.randrange(1, 9)
    word = []
    for j in range(rng.randint(4, 60)):
        opts = [1 << k for k in range(s+1) if valid(word, 1 << k)]
        word.append(rng.choice(opts) if opts and rng.randrange(10) else 0)
    check(tuple(word), s)
print("arrays, with holes, mixed unit parity", *stats[:3])
print("lower-level sources, images, negative arrivals below level", *stats[3:])
