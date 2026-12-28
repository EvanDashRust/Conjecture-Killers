"""Compile two-role layout prices to a verifiable dyadic subchain witness.

Input is JSON with closers (n+1 integers) and modules (n quadruples).
Row (a,b,c,d) denotes actual layouts with a-b+c-d=2.  All geometric
licensing, slot choices and disjoint-support checks are external.
An output indexes the chosen layout for each traversed module, zero based.
No output witness does not certify avoidance.  No external dependencies.
"""
import json
import sys
from random import Random


def validate(data):
    rows, ends = data["modules"], data["closers"]
    assert len(rows) + 1 == len(ends)
    assert all(isinstance(p, int) and p >= 1 for p in ends)
    for a, b, c, d in rows:
        assert min(a, b, c, d) >= 2
        assert all(isinstance(p, int) for p in (a, b, c, d))
        assert a-b+c-d == 2
    return rows, ends


def groups(rows):
    # Two equal first-role subset sums give a signed cancellation.
    # Stop each group at the first collision, choosing the last
    # module's second role to turn that cancellation into a step of two.
    start = 0
    sums = {0: 0}
    for i, (a, b, c, d) in enumerate(rows):
        diff = a - b
        hit = next(((sums[s+diff], mask) for s, mask in sums.items()
                    if s+diff in sums), None)
        if hit is None:
            bit = 1 << (i-start)
            sums.update({s+diff: mask | bit for s, mask in sums.items()})
            continue
        pos, neg = hit
        high = [0 if pos >> j & 1 else 1 for j in range(i-start)] + [2]
        low = [0 if neg >> j & 1 else 1 for j in range(i-start)] + [3]
        base = sum(row[k] for row, k in zip(rows[start:i+1], low))
        assert sum(row[k] for row, k in zip(rows[start:i+1], high)) == base+2
        yield start, i+1, base, low, high
        start = i+1
        sums = {0: 0}


def find(data):
    rows, ends = validate(data)
    blocks = list(groups(rows))
    for i, (left, *_) in enumerate(blocks):
        cost = ends[left]
        for j in range(i, len(blocks)):
            _, right, base, _, _ = blocks[j]
            cost += base
            L = cost + ends[right]
            P = max(4, 1 << (L-1).bit_length())
            if L % 2 or P > L + 2*(j-i+1):
                continue
            switches = (P-L)//2
            choices = []
            for offset, block in enumerate(blocks[i:j+1]):
                choices.extend(block[4 if offset < switches else 3])
            return {"left": left, "right": right, "power": P,
                    "choices": choices}
    return None


def check(data, witness):
    rows, ends = validate(data)
    i, j = witness["left"], witness["right"]
    assert 0 <= i < j < len(ends)
    choices = witness["choices"]
    assert len(choices) == j - i and all(0 <= k < 4 for k in choices)
    price = ends[i] + ends[j] + sum(rows[i+r][k] for r, k in enumerate(choices))
    assert price == witness["power"] and price >= 4 and not price & (price-1)


def control():
    rng = Random(640403)
    total = positive = negative = multi = 0
    for n in (1, 2, 3, 5, 12, 25, 48, 100, 256):
        for _ in range(300):
            rows = []
            for j in range(n):
                b, d = rng.randrange(24, 140), rng.randrange(24, 140)
                h = rng.randrange(-20, 21)
                rows.append((b+h, b, d+2-h, d))
            ends = [rng.randrange(1, 12) for j in range(n+1)]
            data = {"modules": rows, "closers": ends}
            w = find(data)
            total += 1
            if w is not None:
                check(data, w)
                positive += 1
                multi += int(w["right"]-w["left"] > 1)
            else:
                negative += 1
            # Independently enumerate all actual two-price group sums
            # on small cases and compare to the returned existence bit.
            if n <= 12:
                blocks = list(groups(rows))
                found = False
                for i, (l, *_) in enumerate(blocks):
                    possible = {ends[l]}
                    for x, r, _, low, high in blocks[i:]:
                        prices = {sum(rows[x+j][k] for j, k in enumerate(bits))
                                  for bits in (low, high)}
                        possible = {a+b for a in possible for b in prices}
                        found |= any(bin(a+ends[r]).count("1") == 1 for a in possible)
                assert found == (w is not None)
    assert positive and negative and multi
    print("instances", total, "witnesses", positive, "multi-module", multi,
          "inconclusive", negative)
    print("Small independent group-sum controls", 5*300)
    print("Synthetic prices only. Every reported hit reconstructed from original layouts.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        control()
    else:
        with open(sys.argv[1], encoding="utf-8") as f:
            data = json.load(f)
        witness = find(data)
        if witness is not None:
            check(data, witness)
        print(json.dumps(witness, sort_keys=True))
