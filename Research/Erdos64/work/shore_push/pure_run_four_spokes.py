"""Exact 2/4-spoke constraints while assigning a leaf permutation in hub order."""

from itertools import combinations
import argparse
import json


def four_lengths(n, indices, feet):
    a, b, c, d = indices
    base = b-a+d-c+4
    pairs = {frozenset(feet[:2]), frozenset(feet[2:])}
    x = sorted(feet)
    for shift in (0, 1):
        y = x[shift:] + x[:shift]
        if {frozenset(y[:2]), frozenset(y[2:])} != pairs:
            yield base + (y[1]-y[0]) % n + (y[3]-y[2]) % n


def search(n, cap):
    powers = {1 << j for j in range(2, (2*n).bit_length())}
    prefix = [0]
    nodes = 0
    def go(available):
        nonlocal nodes
        nodes += 1
        if nodes > cap:
            raise TimeoutError
        i = len(prefix)
        if i == n:
            return list(prefix)
        for x in sorted(available):
            if i == 1 and x > n//2:
                continue
            if any(i-j+s+2 in powers for j,y in enumerate(prefix)
                   for s in ((x-y)%n,(y-x)%n)):
                continue
            if any(k in powers for a,b,c in combinations(range(i),3)
                   for k in four_lengths(n,(a,b,c,i),(prefix[a],prefix[b],prefix[c],x))):
                continue
            prefix.append(x)
            answer = go(available-{x})
            prefix.pop()
            if answer is not None:
                return answer
        return None
    try:
        perm = go(set(range(1,n)))
    except TimeoutError:
        return dict(n=n,status="node cap",nodes=nodes)
    return dict(n=n,status="witness" if perm else "exhausted",permutation=perm,nodes=nodes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cap", type=int, default=2000)
    parser.add_argument("orders", nargs="+", type=int)
    args = parser.parse_args()
    for n in args.orders:
        print(json.dumps(search(n,args.cap)),flush=True)
