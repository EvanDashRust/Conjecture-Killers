"""Try every C6 and three-arm theta termination of every six-rail peeling trace."""
from functools import lru_cache
from itertools import permutations
from collections import Counter
from dimer_walk import seed,edges,choices,flip,step,edge_id,index,canonical

@lru_cache(maxsize=None)
def core_forms(colors):
    X = [i for i in range(6) if (colors>>i)&1]
    Y = [i for i in range(6) if i not in X]
    forms = []
    for target in permutations(Y):
        pairing = list(zip(X,target))
        for kind in ("C6","theta"):
            links = [(x,y) for x in X for y in Y if (x,y) not in pairing] if kind=="C6" else (
                pairing+[(x,6) for x in X]+[(y,7) for y in Y])
            table = {}
            for mask in range(1,1<<len(links)):
                graph = [[] for _ in range(8)]
                for j,(a,b) in enumerate(links):
                    if (mask>>j)&1:
                        graph[a].append(b)
                        graph[b].append(a)
                if max(map(len,graph))>2 or any(len(graph[v])==1 for v in (6,7)):
                    continue
                ends = [v for v in range(6) if len(graph[v])==1]
                if not ends:
                    continue
                seen = set()
                route = []
                for v in ends:
                    if v in seen:
                        continue
                    u = v
                    while u not in seen:
                        seen.add(u)
                        nxt = [w for w in graph[u] if w not in seen]
                        if not nxt:
                            break
                        u, = nxt
                    route.append((u,v))
                if any(graph[i] and i not in seen for i in range(8)):
                    continue
                def pair_endpoints(free, formed):
                    if not free:
                        # All terminal linkages form one cycle iff their union is connected.
                        walk = {ends[0]}
                        for _ in ends:
                            for a,b in route+formed:
                                if a in walk or b in walk:
                                    walk.update((a,b))
                        if len(walk)!=len(ends):
                            return
                        mi = index[canonical(formed)]
                        size = mask.bit_count()
                        for power in (4,8,16,32):
                            if power>size:
                                table[mi] = table.get(mi,0) | (1<<(power-size))
                        return
                    root,*remaining = free
                    for j,w in enumerate(remaining):
                        pair_endpoints(remaining[:j]+remaining[j+1:],formed+[(root,w)])
                pair_endpoints(ends,[])
            forms.append((kind,tuple(table.items())))
    return tuple(forms)


def run():
    counts=Counter()
    hits=Counter()
    overlap = [sum(1<<i for i,f in enumerate(edges) if set(e)&set(f)) for e in edges]
    def visit(word,state,colors,taboo):
        counts[len(word)]+=1
        for kind,rule in core_forms(colors):
            if not any(state[row]&bits for row,bits in rule):
                hits[kind,len(word)]+=1
                if sum(hits.values())<4:
                    print("survives",kind,[edges[e] for e in word],flush=True)
        for e in choices(colors):
            if (taboo>>e)&1:
                continue
            nxt = step(state,e,32)
            if nxt is not None:
                visit(word+(e,),nxt,flip(colors,e),(taboo|((1<<e)-1))&~overlap[e])
    visit((),seed(((1,2),(4,5))),7,0)
    print("states",sorted(counts.items()),"total checks",12*sum(counts.values()))
    print("surviving core attachments",dict(hits))

if __name__=="__main__":
    run()
