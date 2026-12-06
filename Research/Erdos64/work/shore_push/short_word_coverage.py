"""Test closed cell words by exact length transfer, proving stable completions by extrema."""
from collections import deque
from itertools import product
import argparse
import json
import networkx as nx
from short_transfer_drift import alphabet, graph


def bounds(bits):
    return (bits & -bits).bit_length()-1, bits.bit_length()-1


def largest(bits):
    best=(0,-1)
    while bits:
        a=(bits & -bits).bit_length()-1
        tail=bits>>a
        width=(tail^(tail+1)).bit_length()-1
        if width>best[1]-best[0]+1:
            best=(a,a+width-1)
        bits^=((1<<width)-1)<<a
    return best


def shifts(raw):
    return tuple(tuple(sorted(set(v+(t^j) for t in (0,1) for v in raw[2*i+t])))
                 for i,j in product(range(2),repeat=2))


def advance(a,trans):
    out=[]
    for p,j in product(range(2),repeat=2):
        support=0
        for i in (0,1):
            for d in trans[2*i+j]:
                support|=a[2*p+i]<<d
        out.append(support)
    return tuple(out)


def potentials():
    q=graph()
    assert not nx.negative_edge_cycle(q)
    out={}
    for s in q:
        ds=nx.single_source_bellman_ford_path_length(q,s)
        for p in (0,1):
            out[s,p]=min(w+p*(v[1]-2*v[0]) for v,w in ds.items() if not v[2])
    return out


def certificate(a,rich,dist,min_width):
    for p in (0,1):
        v=[largest(a[2*p+i]) for i in (0,1)]
        # Shrink to endpoint differences at most one, preserving an interval in each bit state.
        lo=[max(v[i][0],v[1-i][0]-1) for i in (0,1)]
        hi=[min(v[i][1],v[1-i][1]+1) for i in (0,1)]
        if min(hi[i]-lo[i] for i in (0,1)) < min_width:
            continue
        s=(lo[1]-lo[0],hi[1]-hi[0],rich)
        if hi[0]-2*lo[0]+dist[s,p]>=-2:
            return True
    return False


def search(stop):
    letters=alphabet()
    opts={k:[] for k in (True,False)}
    layer=set()
    identity=(1,0,0,1)
    for (r,raw),name in letters.items():
        t=shifts(raw)
        opts[r].append(t)
        if r:
            layer.add((True,advance(identity,t)))
    dist=potentials()
    width=max(max(d for row in t for d in row)-min(d for row in t for d in row)+2
              for ts in opts.values() for t in ts)
    for n in range(1,stop+1):
        counts=dict(n=n,frontier=len(layer),stable=0,bad=0,width=width)
        nxt=set()
        for rich,a in layer:
            if n>=3 and not rich:
                diag=a[0]|a[3]
                if not any((diag>>k)&1 for k in (1<<t for t in range(2,diag.bit_length().bit_length()))):
                    counts['bad']+=1
                    if 'example' not in counts:
                        counts['example']=str(diag)
            if certificate(a,rich,dist,width):
                counts['stable']+=1
                continue
            if n==stop:
                continue
            for extra in (False,True):
                if rich and extra:
                    continue
                for trans in opts[extra]:
                    nxt.add((extra,advance(a,trans)))
        print(json.dumps(counts),flush=True)
        if not nxt:
            break
        layer=nxt


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('depth',type=int)
    search(p.parse_args().depth)
