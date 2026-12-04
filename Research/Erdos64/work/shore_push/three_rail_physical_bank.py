"""Verify physical bank switches on unequal rails, including wide individual gaps."""
from itertools import product
from random import Random

def build(parts):
    graph = []
    def vertex():
        graph.append(set())
        return len(graph)-1
    def edge(u,v):
        graph[u].add(v)
        graph[v].add(u)
    rails=[]
    for pitches in parts:
        sites=[vertex()]
        arcs=[]
        for p in pitches:
            route=[sites[-1]]
            for _ in range(p):
                nxt=vertex()
                edge(route[-1],nxt)
                route.append(nxt)
            arcs.append(route)
            sites.append(route[-1])
        rails.append((sites,arcs))
    for u,v,w in zip(*(s for s,a in rails)):
        edge(u,v)
        edge(u,w)
    return graph,rails

def physical(rails,lo,hi,excursions):
    (c,ca),(u,ua),(v,va)=rails
    route=[c[lo]]
    i=lo
    while i<hi:
        end=excursions.get(i)
        if end is None:
            route+=ca[i][1:]
            i+=1
        else:
            route.append(v[i])
            for j in range(i,end):
                route+=va[j][1:]
            route.append(c[end])
            i=end
    route.append(u[hi])
    for j in reversed(range(lo,hi)):
        route+=ua[j][-2::-1]
    return route

def main():
    rng=Random(64)
    count=0
    dyadics=set()
    for sample in range(20):
        n=24
        parts=[[rng.randint(1,6) for _ in range(n)] for _ in range(3)]
        parts[1][rng.randrange(n)] += 36
        # Assign nonadjacent paired groups the same two lower and center pitches.
        for k in range(0,6,2):
            for rail in (0,2):
                i=4*k+1
                parts[rail][i+4:i+6]=parts[rail][i:i+2]
        graph,rails=build(parts)
        for start in range(3):
            for stop in range(start+1,4):
                base=None
                for bits in product((0,1),repeat=stop-start):
                    moves={}
                    for k,b in enumerate(bits,start):
                        p=8*k+1
                        if b:
                            moves[p]=p+1
                            moves[p+5]=p+6
                        else:
                            moves[p]=p+2
                    cycle=physical(rails,8*start,8*stop,moves)
                    assert len(cycle)==len(set(cycle))
                    assert all(v in graph[u] for u,v in zip(cycle,cycle[1:]+cycle[:1]))
                    if base is None:
                        base=len(cycle)
                    assert len(cycle)==base+2*sum(bits)
                    count+=1
                    if len(cycle)&(len(cycle)-1)==0:
                        dyadics.add(len(cycle))
    print(f"seeds=one deterministic series, trials=20 physical_cycles={count} verified_dyadics={sorted(dyadics)}")

if __name__=='__main__':
    main()

