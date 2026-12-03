"""Exact frontier transfer for connected collections of disjoint open paths."""
from itertools import combinations, permutations, product
from functools import lru_cache
from random import Random
import argparse

rails = range(6)
edges = tuple(combinations(rails,2))
edge_id = {p:i for i,p in enumerate(edges)}
def canonical(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))

matchings = [()]
for k in (1,2,3):
    matchings.extend(M for M in combinations(edges,k) if len(set(x for p in M for x in p)) == 2*k)
index = {M:i for i,M in enumerate(matchings)}
base = [0] * len(matchings)
base[0] = 1

def seed(mates):
    result = base.copy()
    for i in range(1, len(mates)+1):
        for links in combinations(mates,i):
            result[index[canonical(links)]] = 1<<i
    return tuple(result)


def transitions(a,b,M):
    incid = {i:j for x,y in M for i,j in ((x,y),(y,x))}
    old = set(M)
    aa,bb = incid.get(a),incid.get(b)
    yield index[M], int(aa is not None)+int(bb is not None)
    if aa==b:
        return
    if aa is not None:
        old.remove(tuple(sorted((aa,a))))
    if bb is not None:
        old.remove(tuple(sorted((bb,b))))
    old.add(tuple(sorted((aa if aa is not None else a, bb if bb is not None else b))))
    yield index[canonical(old)], 3-int(aa is not None)-int(bb is not None)


maps = [[tuple(transitions(a,b,M)) for M in matchings] for a,b in edges]
one_match = [index[(e,)] for e in edges]
def step(state,edge,cap):
    forbidden = sum(1 << (p-1) for p in (4,8,16,32,64,128) if p <= cap)
    if state[one_match[edge]] & forbidden:
        return
    result = [0]*len(matchings)
    mask = (1<<cap)-1
    for bits, moves in zip(state,maps[edge]):
        if bits:
            for dest,h in moves:
                result[dest] |= (bits<<h)&mask
    return tuple(result)


def choices(colors):
    return [i for i,(a,b) in enumerate(edges) if ((colors>>a)^(colors>>b))&1]


def flip(colors,edge):
    a,b = edges[edge]
    return colors^(1<<a)^(1<<b)


def random_probe(cap,tries,limit,seed_number,mate):
    rng = Random(seed_number)
    longest = []
    cycle = None
    for i in range(tries):
        colors = 7
        state = seed(((1,2),(4,5)) if mate else ())
        history = []
        seen = set()
        while len(history)<limit:
            key = state, colors
            if key in seen:
                cycle = history[:]
                break
            seen.add(key)
            candidate = choices(colors)
            rng.shuffle(candidate)
            for e in candidate:
                new = step(state,e,cap)
                if new is not None:
                    break
            else:
                break
            colors = flip(colors,e)
            state = new
            history.append(edges[e])
        if len(history)>len(longest):
            longest=history[:]
        if cycle:
            break
    print("max",len(longest),"found state cycle",bool(cycle),"word",longest)


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--cap",type=int,default=16)
    ap.add_argument("--tries",type=int,default=100)
    ap.add_argument("--limit",type=int,default=100)
    ap.add_argument("--seed",type=int,default=1)
    ap.add_argument("--mates",action="store_true")
    args=ap.parse_args()
    random_probe(args.cap,args.tries,args.limit,args.seed,args.mates)
