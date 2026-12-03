"""Unlabelled closure from isolated seeds by fresh vertices with exactly two neighbors."""
from argparse import ArgumentParser
from pathlib import Path
from time import perf_counter
import json

from live_boundary_joins import BASE,canonical,code_graph
from live_pole_growth import find_masks


def run(k,cap,max_n,cutoff,dump=False):
    layer={canonical([set() for _ in range(k)])};start=perf_counter();history=[]
    for n in range(k,max_n+1):
        if dump:(BASE/f'independent_seed_{k}_{n}.g6').write_text('\n'.join(sorted(layer))+'\n')
        after=set();transitions=0;blocked=False;witness=next(iter(layer))
        forbid=sum(1<<(p-2) for p in (4,8,16,32,64) if p<=n+1 and p<=cutoff)
        for token in layer:
            g=code_graph(token);masks=find_masks(g,max(0,forbid.bit_length()-1))
            for i in range(n):
                for j in range(i):
                    if masks[j][i]&forbid:continue
                    transitions+=1
                    g[i].add(n);g[j].add(n);g.append({i,j});after.add(canonical(g));g.pop();g[i].remove(n);g[j].remove(n)
                    if len(after)>cap:blocked=True;break
                if blocked:break
            if blocked:break
        history.append({'order':n,'states':len(layer),'extensions':transitions,'exhausted':not blocked,'witness':witness})
        print(k,n,len(layer),transitions,len(after),not blocked,round(perf_counter()-start,3),flush=True)
        if not after or blocked:break
        layer=after
    (BASE/f'independent_seed_{k}_summary.json').write_text(json.dumps(history,indent=2)+'\n')


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('k',type=int);ap.add_argument('--cap',type=int,default=100000);ap.add_argument('--order',type=int,default=62);ap.add_argument('--cutoff',type=int,default=64);ap.add_argument('--dump',action='store_true')
    args=ap.parse_args();run(args.k,args.cap,args.order,args.cutoff,args.dump)
