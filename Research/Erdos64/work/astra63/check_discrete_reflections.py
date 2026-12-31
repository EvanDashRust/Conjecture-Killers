"""Integer controls for word signatures and periodic progression estimates."""
from math import factorial
from itertools import product
from random import Random


def check(w, k):
    d = factorial(k)
    h, n = 2*d, len(w)
    words, irregular, last = {}, set(), {}
    for i in range(h, n-h):
        t = w[i-h:i+h+1]
        words[i] = t
        if all(t[:-l] != t[l:] for l in range(1, k+1)):
            irregular.add(i)
            if t in last:
                assert i-last[t] > k
            last[t] = i
    tests = coverage = 0
    for x in range(d, n-d):
        r = min(x, n-1-x)
        m = r//d
        positions = set(range(x-r, x+r+1))
        changes = sum(w[u] != w[u+d] for u in range(x-m*d, x+m*d, d))
        for u in range(x-m*d, x+m*d, d):
            if w[u] != w[u+d]:
                assert all((i not in words) or (i in irregular)
                           for i in range(u, u+d))
        assert changes*d <= len(positions & irregular)+4*d
        errors = {i for i in positions if w[i] == w[2*x-i]}
        miss = 0
        for i in (positions & irregular):
            if i-h < x-r or i+h > x+r:
                continue
            j = 2*x-i
            if words[j] != tuple(1-c for c in reversed(words[i])):
                miss += 1
                assert errors.intersection(range(i-h, i+h+1))
            else:
                assert j in irregular
                coverage += 1
        assert miss <= (2*h+1)*len(errors)
        tests += 1
    return tests, coverage


def main():
    rng = Random(47139)
    total = ok = 0
    for w in product((0,1), repeat=12):
        i, j = check(w, 2)
        total += i
        ok += j
    for k in range(1, 5):
        for _ in range(40):
            a = tuple(rng.randrange(2) for _ in range(3*factorial(k)+2))
            w = a+(rng.randrange(2),)+tuple(1-b for b in a[::-1])
            i, j = check(w, k)
            total += i
            ok += j
    print('center and spacing checks', total)
    print('exact reflected irregular pairs', ok)


if __name__ == '__main__':
    main()
