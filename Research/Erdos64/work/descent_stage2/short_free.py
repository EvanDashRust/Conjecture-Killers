"""Test whether excluding C4 AND C8 restores a physical bipartite symbol cut.

Reuse the prescribed joint type counts; keep every edge swap within one pair
of label types. Stop at the first short-free graph of full nonterminal rank,
or at the stated number of trials. The saved adjacency is checked separately.
"""
import argparse
import json
from random import Random
from wire import HERE, vertices, random_wiring, switch, nullity


def on_forbidden(adj, a, b):
    # A forbidden cycle on ab consists of two vertex-disjoint arms of length
    # 1 or 3 from a and b, plus the edge between their tips and ab itself.
    left = adj[a] - {b}
    right = adj[b] - {a}
    if any(adj[x] & right for x in left):
        return True
    by_tip = {}
    for x in left:
        for y in adj[x] - {a,b}:
            for z in adj[y] - {a,b,x}:
                for w in adj[z] - {a,b,x,y}:
                    by_tip.setdefault(w,[]).append((x,y,z))
    for x in right:
        for y in adj[x] - {a,b}:
            for z in adj[y] - {a,b,x}:
                if any(x not in p and y not in p and z not in p for p in by_tip.get(z,())):
                    return True
    return False


def cleanup(adj, groups, rng):
    for epoch in range(22):
        bad = [(g,i) for g in groups.values() for i,(a,b) in enumerate(g) if on_forbidden(adj,a,b)]
        if not bad:
            return True
        rng.shuffle(bad)
        for g,i in bad:
            a,b = g[i]
            if len(g)<2 or not on_forbidden(adj,a,b):
                continue
            inds = list(range(len(g)))
            rng.shuffle(inds)
            for j in inds:
                if i==j:
                    continue
                c,d = g[j]
                old,new=((a,b),(c,d)),((a,d),(c,b))
                switch(adj,old,new)
                if not any(on_forbidden(adj,x,y) for x,y in new):
                    g[i],g[j]=new
                    break
                switch(adj,new,old)
    return False


def full_rank(adj, groups, rng):
    n=(len(adj)-1)//2
    current=nullity(adj,n)
    eligible=[g for g in groups.values() if len(g)>1]
    for _ in range(3000):
        if not current:
            return True
        g=rng.choice(eligible)
        i,j=rng.sample(range(len(g)),2)
        (a,b),(c,d)=old=g[i],g[j]
        new=(a,d),(c,b)
        switch(adj,old,new)
        if not any(on_forbidden(adj,x,y) for x,y in new):
            fresh=nullity(adj,n)
            if fresh<current or (fresh==current and rng.randrange(5)==0):
                g[i],g[j]=new
                current=fresh
                continue
        switch(adj,new,old)
    return False


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--padding',type=int,default=100)
    ap.add_argument('--tries',type=int,default=4)
    ap.add_argument('--seed',type=int,default=64058)
    args=ap.parse_args()
    rng=Random(args.seed)
    for it in range(args.tries):
        types=vertices(args.padding,rng)
        n=len(types)
        adj,groups=random_wiring(types,rng)
        clean=cleanup(adj,groups,rng)
        full=clean and full_rank(adj,groups,rng)
        print(f'trial={it}, per_side={n}, short_free={clean}, full={full}',flush=True)
        if full:
            obj={'per_side':n,'terminals_per_side':6,'seed':args.seed,'padding':args.padding,'trial':it,
                 'B_neighbors_in_A':[sorted(a for a in adj[n+j] if a<n) for j in range(n)]}
            (HERE/'apex_short_free.json').write_text(json.dumps(obj,indent=1)+'\n')
            break
