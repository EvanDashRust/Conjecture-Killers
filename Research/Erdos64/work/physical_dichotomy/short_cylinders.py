"""Exact closure check for fewer than 13 columns, where a 13-column tile
does not fit. For 3/4 columns only use certified strips strictly shorter
than the circumference. For >=5 use the recurrent fourth-order language.
"""
import json
from collections import Counter, defaultdict
from prisms import HERE, dyadic, winding, physical
from language import letters, follows


def check(source='strip_language.json', alphabet=None):
    data=json.loads((HERE/source).read_text())
    graph=defaultdict(list)
    for word in data['recurrent']:
        w=tuple(map(tuple,word))
        graph[w[:-1]].append((w[1:],w[-1]))
    forbidden={tuple(map(tuple,w)) for w in data['minimal_rejected']}
    rows=[]
    for k in range(3,13):
        totals=Counter()
        survivors=[]
        def finish(cols):
            totals['closed']+=1
            weights=Counter(y for c in cols for y in c)
            if weights[1]<=weights[3]:
                return
            # A cut in this paper has a bipartite T and a same-color perfect
            # matching on every degree-two site. Both colors need even size there.
            T=physical(cols)
            if T is None:
                return
            edges,adj,color,routes=T
            if any(sum(len(adj[v])==2 and color[v]==c for v in range(len(adj)))%2 for c in (0,1)):
                return
            totals['strict_even']+=1
            if not any(dyadic(x) for x in winding(cols)):
                survivors.append(cols)
        if k>=5:
            for start in graph:
                def dfs(current,path):
                    if len(path)==k:
                        if current==start:
                            finish(path)
                        return
                    for to,l in graph[current]:
                        dfs(to,path+[l])
                dfs(start,[])
        else:
            alphabet = alphabet or letters
            def brute(path):
                if len(path)==k:
                    if not follows(path[-1],path[0]):
                        return
                    doubled=path*2
                    if any(tuple(doubled[i:i+t]) in forbidden for i in range(k) for t in range(2,k+1)):
                        return
                    finish(path)
                    return
                for l in alphabet:
                    if not path or follows(path[-1],l):
                        brute(path+[l])
            brute([])
        rows.append(dict(k=k,counts=totals,survivors=survivors))
        print(k,dict(totals),len(survivors),flush=True)
    (HERE/'short_cylinders.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':
    check()
