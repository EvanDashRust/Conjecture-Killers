"""Deterministic strand checks for true_slot_contacts.md. Run with python -B."""
from itertools import product
from collections import Counter

def basic(w):
    if "WW" in w:
        return False
    if any(w[i] == w[i + d] == "D" for d in (2, 6, 14)
           for i in range(len(w) - d)):
        return False
    return all("D" in w[i:i+3] or "W" not in (w[i], w[i+2])
               for i in range(len(w)-2))

def grow(w=""):
    yield w
    if len(w) == 15:
        return
    for a in "WDV":
        u = w + a
        if a == "D" and any(len(w)>=d and w[-d]=="D" for d in (2, 6, 14)):
            continue
        if a == "W" and w.endswith("W"):
            continue
        if len(u)>=3 and "D" not in u[-3:] and "W" in (u[-3], u[-1]):
            continue
        yield from grow(u)

def strand_checks():
    counts = Counter()
    excess = {}
    samples = {}
    for w in grow():
        n = len(w)
        counts[n] += 1
        e = n-1 - 2*w.count("W")
        if e < excess.get(n,100):
            excess[n] = e
            samples[n] = w
    print("length, #words, least excess, example")
    for n in range(16):
        if n <= 8:
            direct = ["".join(t) for t in product("WDV",repeat=n)
                      if basic("".join(t))]
            assert counts[n] == len(direct)
            assert excess[n] == n-1 - 2*max(w.count("W") for w in direct)
        print(n+1, counts[n], excess[n], samples[n] or "-")
    assert min(excess.values()) == -2
    assert min(excess[n] for n in range(8,16)) == 1
    assert excess[15] == 4
    assert min(excess[n]+1 for n in range(1,16)) >= -1
    assert all(w.count("W") <= 2 for w in map("".join,product("WDV",repeat=5))
               if basic(w))
    # Partition a word into 15-letter chunks and a remainder.
    # Concatenation adds the two length-based excesses plus 1.
    assert min(excess[15] + excess[n] + 1 for n in range(1,16)) >= 3
    print("The 15-letter gain and each remainder were checked.")

def is_power(x):
    return x>0 and x & (x-1) == 0

def sixteens():
    counts = Counter()
    # A zero represents an omitted W, 1 a direct edge.
    # We even allow 2 at a V. A true paid V has only 4 as option here.
    for charges in product((0,1,2,4),repeat=7):
        letters = "".join("W" if not p else "D" if p==1 else "V" for p in charges)
        if not basic(letters):
            continue
        counts[0] += 1
        positions = [(i,p) for i,p in enumerate(charges,1) if p]
        if any(is_power(p+r+j-i) for i,p in positions for j,r in positions if i<j):
            continue
        counts[1] += 1
        if any((p+i)%8==0 or (p-i)%8==0 for i,p in positions):
            continue
        counts[2] += 1
        if any((p+r+a*(i+j))%16 == 0 for i,p in positions for j,r in positions
               for a in (-1,1)):
            continue
        counts[3] += 1
    print("g=16 survivors after local words, physical powers, repeated equal arms,"
          " repeated arbitrary arms:", [counts[i] for i in range(4)])
    assert counts[2] and not counts[3]

if __name__ == "__main__":
    assert __debug__
    strand_checks()
    sixteens()
