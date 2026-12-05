"""Enumerate rooted three-path linkages and look for a physical cross edge."""
from itertools import combinations
from collections import Counter
import sys

from check_primitive_torso import BASE, sites, unpack
from two_monitor_cycle_lattice import three_connected, proper_small_cuts


def theta(g,s,t,tripods=False):
    groups = [[] for _ in range(3)]
    def walk(v, mask, record):
        for w in sites(g[v] & ~mask):
            if w == t:
                record.append(mask ^ (1 << s))
            else:
                walk(w,mask | 1 << w,record)
    for j, u in enumerate(sites(g[s])):
        walk(u,(1<<s) | (1<<u),groups[j])
    def neighbors(m):
        union = 0
        for v in sites(m):
            union |= g[v]
        return union
    for a in groups[0]:
        na = neighbors(a)
        for b in groups[1]:
            if a & b:
                continue
            used = a | b
            nb = neighbors(b)
            for c in groups[2]:
                if used & c:
                    continue
                if na & b or (na | nb) & c:
                    return True
                if tripods:
                    forbidden = used | c | (1<<s) | (1<<t)
                    for root in sites(((1<<len(g))-1) & ~forbidden):
                        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
                            if not (g[root] & x):
                                continue
                            def visit(v, taken):
                                if g[v] & y:
                                    reached = 1 << root
                                    while True:
                                        frontier = neighbors(reached)
                                        if frontier & z:
                                            return True
                                        after = reached | (frontier & ~(taken | forbidden))
                                        if after == reached:
                                            break
                                        reached = after
                                return any(visit(u,taken | (1<<u)) for u in
                                           sites(g[v] & ~(taken | forbidden)))
                            if visit(root,1<<root):
                                return True
    return False


def run(bound,tripods=False):
    for n in range(6,bound+1,2):
        stats = Counter()
        first = {}
        for raw in (BASE / f'cub{n:02}.g6').read_bytes().splitlines():
            g=unpack(raw)
            if not three_connected(g):
                continue
            cuts=proper_small_cuts(g)
            for s,t in combinations(range(n),2):
                if g[s] >> t & 1:
                    continue
                sep=any(((x >> s) ^ (x >> t)) & 1 for x in cuts)
                bare=theta(g,s,t,tripods)
                stats[sep,bare]+=1
                if not bare:
                    first.setdefault(sep,(raw.decode(),s,t))
        print(n, sorted(stats.items()),first,flush=True)


if __name__=='__main__':
    run(int(sys.argv[1]) if len(sys.argv)>1 else 10,'--tripods' in sys.argv)
