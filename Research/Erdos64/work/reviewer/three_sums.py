"""Look for 3-connected balanced-K4 obstructions by joining two cubic three-poles."""
import argparse
from itertools import permutations
from pathlib import Path
import random
import sys
import time

from balanced40 import pack
from two_defects import graph6,has_cycle
BASE=Path(__file__).parent
sys.path.insert(0,str(BASE.parent/'structural'/'deps'))
sys.path.insert(0,str(BASE.parent/'parity'))
import igraph
from balanced_k4 import check


def run(seeds,limit):
    fragments=[]
    for n in seeds:
        for s in (BASE/f'three_poles_{n}.g6').read_bytes().splitlines():
            adj=graph6(s)
            ports=[u for u in range(n) if adj[u].bit_count()==2]
            edges=[(a,b) for b in range(n) for a in range(b) if adj[b]>>a&1]+[(n,u) for u in ports]
            if igraph.Graph(n+1,edges).vertex_connectivity()>=3:
                fragments.append((adj,ports))
    print('eligible fragments',len(fragments),flush=True)
    steps=[(i,j,k) for i in range(len(fragments)) for j in range(i,len(fragments)) for k in range(6)]
    random.Random(708).shuffle(steps)
    tested=0
    connected=0
    clean=0
    start=time.perf_counter()
    for i,j,k in steps:
        a,pa=fragments[i];b,pb=fragments[j]
        n=len(a);g=a.copy()+[v<<n for v in b]
        assign=list(permutations(pb))[k]
        for u,v in zip(pa,assign):
            g[u]|=1<<(n+v);g[n+v]|=1<<u
        tested+=1
        if has_cycle(g,4) or has_cycle(g,8):continue
        clean+=1
        edges=[(u,v) for v in range(len(g)) for u in range(v) if g[v]>>u&1]
        if igraph.Graph(len(g),edges).vertex_connectivity()<3:continue
        connected+=1
        out=check(g,8,30)
        if out['result']=='exhausted':
            assert len(g)<46
            (BASE/'balanced_three_connected.g6').write_text(pack(g)+'\n')
            print('negative',len(g),i,j,k,out,'triads',pa,pb,flush=True)
            print('edges',edges,flush=True)
            return
        if connected%100==0:print('tested',tested,'clean',clean,'connected',connected,round(time.perf_counter()-start,1),flush=True)
        if connected==limit:break
    print('complete',tested,clean,connected,flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('orders',type=int,nargs='+');ap.add_argument('--limit',type=int,default=3000)
    ar=ap.parse_args();run(ar.orders,ar.limit)
