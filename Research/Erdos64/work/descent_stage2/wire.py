"""Wire feasible type counts and repair physical squares by type-preserving swaps.

Heuristic generation; only verify_realization.py certifies a produced graph.
CLI: python wire.py --padding 48 --tries 80 --seed 64051
"""
import argparse
from collections import defaultdict
import json
from random import Random
from joint_counts import HERE, edges, faces, p, r, h


def vertices(padding, rng):
    entries = [tuple(pair) for pair in json.loads((HERE / 'joint_counts.json').read_text())]
    for _ in range(padding):
        u, v = rng.choice(faces), rng.choice(faces)
        for s, t in ((u,v),(v,u)):
            entries.extend((edges.index(e), faces.index(t)) for e in s)
    terminals = []
    for i in range(6):
        own, miss = (p(i),r(-i)) if i < 5 else (h,h)
        pos = next(k for k,(e,t) in enumerate(entries) if edges[e] == own and miss in faces[t])
        terminals.append((*entries.pop(pos), edges.index(miss)))
    return [(e,t,-1) for e,t in entries] + terminals


def random_wiring(types, rng):
    left = defaultdict(list)
    right = defaultdict(list)
    for i,(e,t,k) in enumerate(types):
        for f in map(edges.index, faces[t]):
            if f != k:
                left[e,f].append(i)
                right[f,e].append(i)
    n = len(types)
    adj = [set() for _ in range(2*n+1)]
    groups = {}
    for key, aa in left.items():
        bb = right[key]
        assert len(aa) == len(bb)
        rng.shuffle(bb)
        group = []
        for a, j in zip(aa, bb):
            b = n+j
            adj[a].add(b)
            adj[b].add(a)
            group.append((a,b))
        groups[key] = group
    for i in range(n-6,n):
        for u in (i,n+i):
            adj[u].add(2*n)
            adj[2*n].add(u)
    return adj, groups


def squares_on(adj, a, b):
    return sum(len((adj[x] & adj[b]) - {a}) for x in adj[a] - {b})


def switch(adj, old, new):
    for a,b in old:
        adj[a].remove(b)
        adj[b].remove(a)
    for a,b in new:
        adj[a].add(b)
        adj[b].add(a)


def scrub(adj, groups, rng):
    for epoch in range(32):
        bad = [(group,i) for group in groups.values() for i,(a,b) in enumerate(group) if squares_on(adj,a,b)]
        if not bad:
            return True
        rng.shuffle(bad)
        for group,i in bad:
            a,b = group[i]
            if not squares_on(adj,a,b) or len(group) < 2:
                continue
            candidates = list(range(len(group)))
            rng.shuffle(candidates)
            for j in candidates:
                if j == i:
                    continue
                c,d = group[j]
                old, new = ((a,b),(c,d)), ((a,d),(c,b))
                switch(adj,old,new)
                if not any(squares_on(adj,x,y) for x,y in new):
                    group[i],group[j] = new
                    break
                switch(adj,new,old)
    return False


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            i = v.bit_length()-1
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    return len(piv)


def nullity(adj, n):
    d = n-6
    return d-rank(sum(1<<a for a in adj[n+b] if a < d) for b in range(d))


def improve_rank(adj, groups, rng):
    n = (len(adj)-1)//2
    size = nullity(adj,n)
    eligible = [g for g in groups.values() if len(g)>=2]
    for i in range(4000):
        if size == 0:
            return size
        group = rng.choice(eligible)
        x,y = rng.sample(range(len(group)),2)
        (a,b),(c,d) = old = group[x],group[y]
        new = (a,d),(c,b)
        switch(adj,old,new)
        if not any(squares_on(adj,j,k) for j,k in new):
            fresh = nullity(adj,n)
            if fresh < size or (fresh == size and rng.randrange(5)==0):
                group[x],group[y] = new
                size = fresh
                continue
        switch(adj,new,old)
    return size


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--padding',type=int,default=32)
    ap.add_argument('--tries',type=int,default=8)
    ap.add_argument('--seed',type=int,default=64051)
    args = ap.parse_args()
    rng = Random(args.seed)
    for it in range(args.tries):
        types = vertices(args.padding,rng)
        n = len(types)
        adj,groups = random_wiring(types,rng)
        if not scrub(adj,groups,rng):
            print(it,'square repair incomplete',flush=True)
            continue
        corank = improve_rank(adj,groups,rng)
        print(it,'per side',n,'square-free, nonterminal nullity',corank,flush=True)
        if corank == 0:
            obj = {'per_side':n,'terminals_per_side':6,'seed':args.seed,'padding':args.padding,'trial':it,
                   'B_neighbors_in_A':[sorted(a for a in adj[n+j] if a<n) for j in range(n)]}
            (HERE / 'apex_realization.json').write_text(json.dumps(obj,indent=1)+'\n')
            break
