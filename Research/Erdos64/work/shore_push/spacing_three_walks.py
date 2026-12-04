"""Enumerate ordered walks on bridge edges with optional stays for spacing-three contacts."""
import argparse
from collections import Counter

def extensions(walk, tree):
    v = walk[-1]
    yield v, tree
    for u in tree[v]:
        yield u, tree
    u = len(tree)
    copy = [row[:] for row in tree] + [[v]]
    copy[v].append(u)
    yield u, copy

def graph(walk, tree):
    n = len(walk)
    adj = [[] for _ in range(n+len(tree))]
    def edge(u,v,d):
        adj[u].append((v,d))
        adj[v].append((u,d))
    for i,v in enumerate(walk):
        edge(i,n+v,1)
        if i:
            edge(i-1,i,3)
    for i,row in enumerate(tree):
        for j in row:
            if i<j:
                edge(n+i,n+j,1)
    return adj

def probe(walk, tree, full=False):
    n = len(walk)
    adj = graph(walk, tree)
    paths = set()
    def trace(u, seen, dist):
        if u==n-1:
            paths.add(dist)
            return dist>3*(n-1)
        return any(trace(v, seen|(1<<v), dist+w) for v,w in adj[u] if not (seen>>v)&1)
    if trace(0,1,0):
        return 'longer'
    def cycle(s,u,seen,dist):
        for v,w in adj[u]:
            if v==s and seen.bit_count()>=3 and (dist+w)&(dist+w-1)==0:
                return True
            if v>s and not (seen>>v)&1 and cycle(s,v,seen|(1<<v),dist+w):
                return True
        return False
    if any(cycle(i,i,1<<i,0) for i in range(n)):
        return 'dyadic'
    return tuple(sorted(3*(n-1)-d for d in paths)) if full else 'survives'

def main(n):
    level = [((0,),[[]])]
    for size in range(2,n+1):
        next_level = []
        counts = Counter()
        misses = Counter()
        bad = []
        for w,t in level:
            for v,tt in extensions(w,t):
                if len(w)>=2 and w[-2]==v:
                    continue
                ww = w+(v,)
                result = probe(ww,tt,True)
                if isinstance(result,str):
                    counts[result]+=1
                else:
                    next_level.append((ww,tt))
                    counts['survives']+=1
                    missing = tuple(x for x in range(0,2*size-3,2) if x not in result)
                    if missing:
                        misses[missing]+=1
                        if len(bad)<2:
                            bad.append((ww,missing))
        print(size, dict(counts), 'miss_even',sum(misses.values()),'examples',bad,flush=True)
        level = next_level

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('sites', type=int, nargs='?', default=10)
    main(parser.parse_args().sites)

