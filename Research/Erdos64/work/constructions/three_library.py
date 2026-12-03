from collections import Counter
from pathlib import Path
import json
import time
from fused import HERE,signature,bits,tag,seeds,dyadic,active_ports
from two_blocks import collect,run,profile

class Representatives:
    def __init__(self):
        self.library={}
        self.total=0
    def __len__(self): return self.total
    def append(self,rec):
        a,b,wires,ps,graph=rec
        self.total+=1
        if len(ps)!=3:
            print('potential gadget',rec,flush=True)
            return
        sig,ps=signature(graph)
        if sig in self.library:return
        self.library[sig]=(graph,ps,(a,b,wires))
        print('type',len(self.library),len(graph),max(map(len,graph)),
              [bits(x|y) for x,y in sig],flush=True)
        for i in range(3):
            x,y=ps[(i+1)%3],ps[(i+2)%3]
            if x in graph[y]:continue
            adj=[set(row) for row in graph];adj[x].add(y);adj[y].add(x)
            if not dyadic(adj): print('one-port',tag(adj),flush=True)
            # Also identify x with y; any doubled edges can be simplified.
            ren={j:(x if j==y else j) for j in range(len(graph))}
            ids={j:k for k,j in enumerate(sorted(set(ren.values())))}
            adj=[set() for _ in ids]
            for u, row in enumerate(graph):
                for v in row:adj[ids[ren[u]]].add(ids[ren[v]])
            if min(map(len,adj))>=2 and len(active_ports(adj))<=2 and not dyadic(adj):
                print('one-two fused',tag(adj),flush=True)

if __name__=='__main__':
    lib=collect()
    wins=Representatives()
    stats=Counter()
    start=time.perf_counter()
    for i,g in enumerate(lib):
        for h in lib[i:]:
            if (len(g[2])+len(h[2]))%2:run(g,h,stats,wins,3)
        if i%15==0: print('through',i,'types',len(wins.library),'models',len(wins),
            stats,round(time.perf_counter()-start,2),flush=True)
    json.dump(list(wins.library.values()),(HERE/'three_library.json').open('w'))
    print('done',stats,'types',len(wins.library),'models',len(wins))
