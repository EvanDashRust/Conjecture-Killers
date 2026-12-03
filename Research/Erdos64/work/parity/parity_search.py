"""Exact independent-support tests in cubic graphs. Bit i represents vertex i."""
from collections import Counter
from pathlib import Path
import argparse
import json
import random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def graph6(encoded):
    data = [ord(c)-63 for c in encoded.strip().removeprefix(">>graph6<<")]
    n = data.pop(0)
    if n == 63:
        n = (data[0]<<12) + (data[1]<<6) + data[2]
        del data[:3]
    adj = [0] * n
    for j in range(n):
        for i in range(j):
            k = j*(j-1)//2+i
            if data[k//6] & (1 << (5-k%6)):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def generated(n, seed):
    """A uniform random pairing of labeled stubs conditioned on simplicity."""
    rng = random.Random(seed)
    stubs = list(range(n))*3
    while True:
        rng.shuffle(stubs)
        adj = [0]*n
        for x,y in zip(stubs[::2],stubs[1::2]):
            if x == y or adj[x] >> y & 1:
                break
            adj[x] |= 1 << y
            adj[y] |= 1 << x
        else:
            return adj


class System:
    """RREF with original row combinations; generate exact cosets of solutions."""
    def __init__(self, rows, cols):
        reduce = [[x,1<<i] for i,x in enumerate(rows)]
        pivots = []
        for c in range(cols):
            pos = next((i for i in range(len(pivots),len(rows)) if reduce[i][0] >> c & 1),None)
            if pos is None:
                continue
            p = len(pivots)
            reduce[p], reduce[pos] = reduce[pos], reduce[p]
            for i,(row,comb) in enumerate(reduce):
                if i != p and row >> c & 1:
                    reduce[i] = [row ^ reduce[p][0], comb ^ reduce[p][1]]
            pivots.append(c)
        self.pivots = pivots
        self.reduce = reduce
        self.kernel = [sum(1<<p for p,(r,_) in zip(pivots,reduce) if r>>c&1) | 1<<c
                       for c in range(cols) if c not in pivots]

    def particular(self, syndrome):
        if any((syndrome & mask).bit_count()%2 for _,mask in self.reduce[len(self.pivots):]):
            return None
        return sum(1<<p for p,(_,r) in zip(self.pivots,self.reduce) if (syndrome&r).bit_count()%2)

    def coset(self, one):
        yield one
        for i in range(1,1<<len(self.kernel)):
            one ^= self.kernel[(i&-i).bit_length()-1]
            yield one


def check_graph(adj):
    assert all(n.bit_count()==3 for n in adj)
    assert all(not (n>>i&1) and all(adj[j]>>i&1 for j in bits(n)) for i,n in enumerate(adj))


def syndrome(adj,x):
    return sum((1<<i) for i,row in enumerate(adj) if (row&x).bit_count()%2)


def analyze(adj, limit):
    check_graph(adj)
    n=len(adj)
    sys = System(adj,n)
    out = dict(order=n,nullity=len(sys.kernel))
    if len(sys.kernel)>limit:
        return dict(**out,status="skipped-nullity")
    histogram=Counter()
    closest=None
    for target in [0]+[1<<i for i in range(n)]:
        rep=sys.particular(target)
        if rep is None:
            continue
        for x in sys.coset(rep):
            if not x:
                continue
            assert syndrome(adj,x)==target
            edges=sum((adj[i]&x).bit_count() for i in bits(x))//2
            histogram[edges]+=1
            if closest is None or (edges,x.bit_count()) < (closest[0],closest[1].bit_count()):
                closest=(edges,x,target)
    return dict(**out,status="exhausted",zero_or_singleton_solutions=sum(histogram.values()),
                independent=histogram[0],min_internal_edges=closest[0] if closest else None,
                closest_support=list(bits(closest[1])) if closest else [],
                closest_syndrome=list(bits(closest[2])) if closest else [])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--g6',type=Path)
    p.add_argument('--order',type=int)
    p.add_argument('--seeds',type=int,default=1)
    p.add_argument('--limit',type=int,default=17)
    args=p.parse_args()
    if args.g6:
        print(json.dumps(analyze(graph6(args.g6.read_text()),args.limit)))
    else:
        for seed in range(args.seeds):
            print(json.dumps(dict(seed=seed,**analyze(generated(args.order,seed),args.limit))))
