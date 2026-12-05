"""Test insertion into a prescribed spanning circuit with one old omission change."""

import argparse
from itertools import combinations_with_replacement, product
from random import Random
from three_display_omissions import connected, omissions, pairing_table, trees


def counters(t, samples):
    rng = Random(260512 + t)
    forest = trees(t)
    tables = [pairing_table(t, e) for e in forest] if not samples else {}
    if samples:
        triples = (tuple(rng.randrange(len(forest)) for _ in range(3)) for _ in range(samples))
    else:
        triples = combinations_with_replacement(range(len(forest)), 3)
    old = list(omissions(t-1))
    tried = 0
    bounds = [2*t, 2*t]
    for triple in triples:
        if samples:
            for i in triple:
                if i not in tables:
                    tables[i] = pairing_table(t, forest[i])
        tab = [tables[i] for i in triple]
        def one(mask, n):
            return connected(tuple(table[m] for table, m in zip(tab, mask)), n)
        for mask in old:
            if not one(mask,t-1):
                continue
            tried += 1
            ways = []
            for label in range(t-1):
                a = next(k for k in range(3) if (mask[k] >> label) % 2 == 0)
                for b in range(3):
                    if a == b:
                        continue
                    new = mask.copy()
                    for k in (a, b):
                        new[k] ^= (1 << label) | (1 << (t-1))
                    if one(new, t):
                        ways.append((label, b))
            bounds[0] = min(bounds[0], len(ways))
            bounds[1] = min(bounds[1], len({a for a, _ in ways}))
            if not ways:
                print("no one-change extension", t, triple, mask, [forest[i] for i in triple], flush=True)
                return
    print("labels",t,"old circuits tested",tried,"min extensions / distinct sites",bounds,
          "sample" if samples else "complete", flush=True)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("t",type=int,nargs="+")
    parser.add_argument("--sample",type=int,default=0)
    args=parser.parse_args()
    for t in args.t:
        counters(t,args.sample)
