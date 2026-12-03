"""Find small literal subcubic realizations of all prescribed terminal path lengths."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

from balanced40 import pack
from three_profiles import data,PROBES,PAIRS
BASE=Path(__file__).parent
sys.path.insert(0,str(BASE.parent/'structural'/'deps'))
import igraph


def key(g):
    graph=igraph.Graph(len(g),[(u,v) for v,a in enumerate(g) for u in range(v) if a>>u&1])
    graph.vs['port']=[1,2,3]+[0]*(len(g)-3)
    can=graph.permute_vertices(graph.canonical_permutation(color=graph.vs['port']))
    return tuple(can.vs['port']),tuple(sorted(can.get_edgelist()))


def existing(g,u,v,ell,used=0):
    if ell==0:return u==v
    if u==v:return False
    used|=1<<u
    options=g[u]&~used
    while options:
        bit=options&-options;options^=bit
        if existing(g,bit.bit_length()-1,v,ell-1,used):return True
    return False


def extend(g,u,v,ell,used=0):
    if not ell:
        if u==v:yield g
        return
    used|=1<<u
    size=len(g)
    for w in ([v] if ell==1 else [z for z in range(size+1) if z!=v]):
        if used>>w&1:continue
        if g[u]>>w&1:
            yield from extend(g,w,v,ell-1,used)
        else:
            if g[u].bit_count()>=(2 if u<3 else 3):continue
            if w<size and g[w].bit_count()>=(2 if w<3 else 3):continue
            if w<size and any(k<=size and existing(g,u,w,k-1) for k in (4,8,16,32)):continue
            nxt=list(g)+([0] if w==size else [])
            nxt[u]|=1<<w;nxt[w]|=1<<u
            yield from extend(tuple(nxt),w,v,ell-1,used)


def run(name,budget,raw=False,dump=None):
    _,spectra=data(PROBES[name])
    requirements=sorted((l,u,v) for (u,v),sp in zip(PAIRS,spectra) for l in sp)
    memo=set();full={};records=[];stats=Counter();truncated=False
    def visit(g):
        nonlocal truncated
        if truncated:return
        marker=g if raw else key(g)
        if marker in memo:return
        memo.add(marker)
        if len(memo)>budget:
            truncated=True;return
        missing=next((r for r in requirements if not existing(g,r[1],r[2],r[0])),None)
        if missing is None:
            misses=sum((2 if i<3 else 3)-adj.bit_count() for i,adj in enumerate(g))
            stats[(len(g),misses)]+=1
            full.setdefault((len(g),misses),pack(g))
            records.append({'graph6':pack(g),'terminals':[0,1,2],'spare':[(i,(2 if i<3 else 3)-a.bit_count()) for i,a in enumerate(g) if a.bit_count()<(2 if i<3 else 3)]})
            print('realization',len(g),misses,stats[(len(g),misses)],flush=True)
            return
        for nxt in extend(g,missing[1],missing[2],missing[0]):
            if nxt!=g:visit(nxt)
    visit((0,0,0))
    print('result',name,len(memo),'complete',not truncated,dict(stats),full,flush=True)
    if dump:
        Path(dump).write_text(json.dumps({'probe':name,'complete':not truncated,'states':len(memo),'records':records},indent=2)+'\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('probe');ap.add_argument('--budget',type=int,default=100000)
    ap.add_argument('--raw',action='store_true');ap.add_argument('--dump')
    args=ap.parse_args();run(args.probe,args.budget,args.raw,args.dump)
