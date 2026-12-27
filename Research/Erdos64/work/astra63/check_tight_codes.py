"""Exhaust the two eight-dimensional spaces, and check the block construction."""
from collections import Counter
from itertools import product


def odd(x):
    return x.bit_count() & 1


def evaluate(word, rows):
    val = 0
    for i, row in enumerate(rows):
        if word >> i & 1:
            val ^= row
    return val


def own(block):
    return int(block.bit_count() in (1,2))


def other(block):
    n = block.bit_count()
    return int(n == 1) + max(0, n-2)


def dual():
    matrix = [17,34,68,136,247,251,253,254]
    a = [(r,evaluate(r,matrix)) for r in range(256)]
    b = [(sum(odd(v & x)<<j for j,v in enumerate(matrix)),x) for x in range(256)]
    assert len(set(a)) == len(set(b)) == 256
    assert all(odd(r&s) == odd(u&v) for (r,u),(s,v) in product(a,b))
    ha = Counter(r.bit_count()+own(u&15)+other(u>>4) for r,u in a[1:])
    hb = Counter(s.bit_count()+other(v&15)+own(v>>4) for s,v in b[1:])
    assert min(ha) >= 3 and min(hb) >= 3
    print("All 65536 inner products zero")
    print("C nonzero costs", sorted(ha.items()))
    print("D nonzero costs", sorted(hb.items()))


def outputs(x):
    a=b=0
    for t,i in enumerate(x,2):
        # Omit symbol zero. The three edges are 01,0t,1t.
        tri = (1,1<<(t-1),1+(1<<(t-1)))
        if i:
            a ^= tri[i-1]
            b ^= tri[i%3]
    return a,b


def family():
    for k in range(1,9):
        counts = Counter()
        for word in product(range(4),repeat=k):
            a,b = outputs(word)
            bad = sum(map(own,word)) + own(a) + own(b)
            counts[bad] += 1
        assert counts[0] == 1 and counts[1] == counts[2] == 0
        print("Blocks", k+2, "dimension", 2*k, "minimum 3 attained", counts[3])


if __name__ == "__main__":
    dual()
    family()
