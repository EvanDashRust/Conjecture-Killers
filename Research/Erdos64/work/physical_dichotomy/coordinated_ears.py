"""Compare zero-length private ear changes and simultaneous two-ear changes
on hard two-mate linkages. Report exact reachability in the finite example.
Every edge set admitted as a state is a simple physical circuit.
"""
from collections import defaultdict,Counter
from functools import lru_cache
from itertools import combinations
import json
from blocks import HERE
from review.verify_completion import cycles


def main():
    g=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    es=g['T']+g['M'];nt=len(g['T'])
    adj=[[] for _ in range(g['n'])]
    for i,(u,v) in enumerate(es):
        adj[u].append((v,1<<i));adj[v].append((u,1<<i))
    classes=defaultdict(lambda:defaultdict(list))
    for m in cycles(adj):
        p=m>>nt
        if p.bit_count()==2:classes[p][m.bit_count()].append(m)
    incidence=[(1<<u)|(1<<v) for u,v in es]
    @lru_cache(maxsize=100000)
    def boundary(m):
        if not m:return 0
        t=m&-m
        return incidence[t.bit_length()-1]^boundary(m^t)
    out={}
    for modes in [(1,True),(2,False),(2,True)]:
        max_ears,plateau=modes
        rows=[]
        for mates,layers in classes.items():
            low={}
            best=(-1000,0,0)
            for n,states in sorted(layers.items()):
                for q in states:
                    low[q]=min([n]+[low[p] for p in layers.get(n-2,()) if boundary(p&~q).bit_count()<=2*max_ears])
                if plateau:
                    parent={v:v for v in states}
                    def root(v):
                        while parent[v]!=v:
                            parent[v]=parent[parent[v]]
                            v=parent[v]
                        return v
                    for a,b in combinations(states,2):
                        if boundary(a&~b).bit_count()<=2*max_ears:
                            x,y=root(a),root(b)
                            if x!=y:parent[x]=y
                    vmin={}
                    for v in states:
                        r=root(v)
                        vmin[r]=min(vmin.get(r,n),low[v])
                    for v in states:low[v]=vmin[root(v)]
                for v in states:
                    best=max(best,(n-2*low[v],low[v],n))
            rows.append(dict(mates=mates,score=best[0],low=best[1],high=best[2]))
        print(modes,'factor-two',sum(r['score']>=-2 for r in rows),'scores',
              dict(sorted(Counter(r['score'] for r in rows).items())),flush=True)
        out[str(modes)]=rows
    (HERE/'coordinated_ears.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':main()
