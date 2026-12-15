"""Adversarial one-path attachments; exact checks on returned physical graphs."""
from itertools import combinations
from random import Random
from collections import Counter
from weighted_circumference_replay import edge, make_graph, components
from path_phase_experiment import quotient, power


def at_most(graph, limit):
    for root in graph:
        def walk(path):
            for nxt in graph[path[-1]]:
                if nxt == root and len(path)>=3 and path[1]<path[-1]:
                    yield tuple(path)
                if nxt > root and nxt not in path and len(path)<limit:
                    yield from walk(path+[nxt])
        yield from walk([root])


def analyze(groups):
    u = max(x for block in groups for x in block)+1
    marked = set(range(u,u+len(groups)))
    pairs = [(i,i+1) for i in range(u-1)]
    pairs += [(x,u+i) for i,block in enumerate(groups) for x in block]
    g = make_graph(u+len(groups),pairs)
    if any(len(a)!=3 for a in g.values()):
        return
    for c in at_most(g,8):
        m=len(set(c)&marked)
        if any(len(c)+m <= d <= len(c)+2*m for d in (4,8)):
            return
    if not all(len(list(components(set(g)-{a,b},g)))==1 for a,b in combinations(g,2)):
        return
    outcomes = []
    for p in (0,1):
        cells,q,end=quotient(g,marked,[list(range(u))],[p])
        negative,positive = [],[]
        for c in at_most(q,8):
            if not power(len(c)): continue
            m=sum(cells[x][0] in marked for x in c)
            r=sum(end[x,c[i-1]]!=end[x,c[(i+1)%len(c)]] for i,x in enumerate(c)
                  if cells[x][0] not in marked)
            if len(c) <= r+2*m:
                positive.append((len(c),m,r,c))
            else:
                negative.append((len(c),m,r,c))
        outcomes.append((negative,positive))
    return outcomes


def random_partition(u,rng):
    stubs = [0]+list(range(u))+[u-1]
    rng.shuffle(stubs)
    return [tuple(sorted(stubs[i:i+3])) for i in range(0,len(stubs),3)]


def experiment():
    rng=Random(641217)
    counts=Counter()
    for u in (7,10,13,16,19,22,25,28,31):
        for instance in range(60000):
            blocks=random_partition(u,rng)
            if any(y-x in (0,1,4,5) for b in blocks for x,y in combinations(b,2)):
                continue
            # Request an opposite-parity pair of inward donor squares,
            # so both phases have a concrete failed doubling.
            par={x%2 for b in blocks for x,y in combinations(b,2) if y-x==3}
            if len(par)<2: continue
            counts["preselected"]+=1
            hits=analyze(blocks)
            if hits is None: continue
            counts["hard_hosts"]+=1
            if all(no for no,yes in hits):
                print("u",u,"instance",instance,"three_port_attachments",blocks)
                for p,(no,yes) in enumerate(hits):
                    print("phase",p,"bad",no[0],"good_example",yes[0] if yes else None,
                          "counts_bad_good_through_8",len(no),len(yes))
                print("counts",dict(counts))
                return
    print("none in scheduled sample",dict(counts))


if __name__=="__main__": experiment()
