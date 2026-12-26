"""Exhaustive small-order controls for residue_block.md.

Generate by open ear addition, including chords. Identical canonical
adjacency lists need be tested just once. This check does not use the
band decomposition or the analytic proof.
"""
from itertools import combinations
from collections import Counter, defaultdict
import argparse


def canonical(g):
    # Refine, then try all choices at the first unresolved cell.
    n = len(g)
    def rec(part):
        while True:
            who = [0]*n
            for j, group in enumerate(part):
                for v in group:
                    who[v] = j
            out = []
            for group in part:
                count = defaultdict(list)
                for v in group:
                    count[tuple(sorted(who[i] for i in g[v]))].append(v)
                out += [count[s] for s in sorted(count)]
            if len(out)==len(part):
                break
            part = out
        for j,group in enumerate(part):
            if len(group)>1:
                return min(rec(part[:j]+[[v],[i for i in group if i!=v]]+part[j+1:])
                           for v in group)
        return tuple(tuple(sorted(who[u] for u in g[a[0]])) for a in part)
    return rec([list(range(n))])


def lengths(g):
    n = len(g)
    m = [[set() for _ in g] for _ in g]
    for root in range(n):
        def visit(v,mask):
            m[root][v].add(mask.bit_count()-1)
            for w in g[v]:
                if not (mask >> w)&1:
                    visit(w,mask|(1<<w))
        visit(root,1<<root)
    return m


def append_ear(g,i,j,d):
    h = [set(e) for e in g] + [set() for _ in range(d-1)]
    sites = [i]+list(range(len(g),len(h)))+[j]
    for v,w in zip(sites,sites[1:]):
        h[v].add(w)
        h[w].add(v)
    return canonical(h)


def powers(z):
    return z>=4 and z & (z-1)==0


def compatible(g,m,sets):
    D,W = sets
    if any(w in g[v] for v,w in combinations(W,2)):
        return False
    if any(m[v][w] & {2,6} for v,w in combinations(D,2)):
        return False
    return all(len(W.intersection(g[v])) <= 2-(v in D) for v in range(len(g)))


def test(g,m,f,counter):
    n = len(g)
    low = {i for i in range(n) if len(g[i])==2}
    for u in range(n):
        for t in range(n):
            if t==u:
                continue
            p = max(m[u][t])
            if any((d-p)%f for d in m[u][t]):
                continue
            counter[f,'congruent'] += 1
            remaining = low-{u,t}
            free = []
            for i in remaining:
                residues = {d%f for d in m[u][i] if d<=10*p}
                if len(residues)<=1:
                    free.append(i)
            for k in range(len(free)+1):
                for s in combinations(free,k):
                    d = set(s)|{t}
                    w = remaining-d
                    counter[f,'assignments'] += 1
                    assert not compatible(g,m,(d,w)),(g,u,t,f,d,w,m[u])


def run(nmax):
    work = [set() for _ in range(nmax+1)]
    for n in range(3,nmax+1):
        if not powers(n):
            work[n].add(canonical([[(i-1)%n,(i+1)%n] for i in range(n)]))
    total = Counter()
    for n in range(3,nmax+1):
        stats = Counter()
        visited = set()
        new = work[n]
        while new:
            g = new.pop()
            if g in visited:
                continue
            visited.add(g)
            stats['graphs'] += 1
            m = lengths(g)
            for f in (3,4):
                test(g,m,f,stats)
            for i,j in combinations(range(n),2):
                for d in range(1+(j in g[i]),nmax-n+2):
                    if any(powers(d+l) for l in m[i][j]):
                        continue
                    child = append_ear(g,i,j,d)
                    if len(child)>n or child not in visited:
                        work[len(child)].add(child)
        total.update(stats)
        print(n,stats['graphs'],*(stats[f,k] for f in (3,4)
                                  for k in ('congruent','assignments')),flush=True)
    print('orders through',nmax,'graphs',total['graphs'],'survivors 0')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    parser=argparse.ArgumentParser()
    parser.add_argument('--order',type=int,default=14)
    run(parser.parse_args().order)
