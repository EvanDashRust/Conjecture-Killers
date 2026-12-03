"""All monotone crossing extensions of the specified weighted prism within a two-mate shore."""
from collections import Counter,deque
from itertools import combinations
from pathlib import Path
import json
from prism_ports import build

HERE=Path(__file__).resolve().parent


def safe_edge(adj,u,v):
    # A new cycle must use this edge. A simple return path of length 2^k−1 is forbidden.
    targets={d-1 for d in (4,8,16,32) if d<=len(adj)}
    limit=max(targets)
    def walk(x,used,l):
        if x==v:
            return l not in targets
        if l==limit:
            return True
        nbr=adj[x]&~used
        while nbr:
            b=nbr&-nbr
            nbr^=b
            if not walk(b.bit_length()-1,used|b,l+1):
                return False
        return True
    return walk(u,1<<u,0)


def insert(adj,u,v):
    if not safe_edge(adj,u,v):
        return None
    adj[u]|=1<<v
    adj[v]|=1<<u
    return adj


def main():
    g,ports=build()
    initial=tuple(sum(1<<v for v in ns) for ns in g)
    oldcolor=(1<<6)-1
    queue=deque([(initial,oldcolor)])
    reached={(initial,oldcolor)}
    counts,dead=Counter(),Counter()
    smallest={}
    while queue:
        adj,color=queue.popleft()
        sites=[i for i,v in enumerate(adj) if v.bit_count()==2]
        counts[len(sites)]+=1
        smallest.setdefault(len(sites),(adj,color))
        new=[]
        for u,v in combinations(sites,2):
            if (color>>u^color>>v)&1 and not adj[u]>>v&1:
                graph=insert(list(adj),u,v)
                if graph is not None:
                    new.append((tuple(graph),color))
        for side in (0,1):
            usable=[v for v in sites if (color>>v&1)==side]
            for k in (2,3):
                for neighbors in combinations(usable,k):
                    graph=list(adj)+[0]
                    x=len(adj)
                    for v in neighbors:
                        graph=insert(graph,x,v)
                        if graph is None:
                            break
                    if graph is not None:
                        new.append((tuple(graph),color|((1-side)<<x)))
        if not new:
            dead[len(sites)]+=1
        for child in new:
            if child not in reached:
                reached.add(child)
                queue.append(child)
    key=min(counts)
    out=dict(initial_order=len(initial),labeled_state_counts=counts,maximal_state_counts=dead,
             minimum_deficiency=key,example_at_minimum=dict(adjacency=smallest[key][0],X_mask=smallest[key][1]))
    print(out)
    (HERE/'prism_growth.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    main()
