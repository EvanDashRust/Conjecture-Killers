"""Enumerate perfect matchings and test their once-subdivided cubic graphs."""
import argparse
from pathlib import Path
import json
from parity_search import graph6,bits
from rung_paths import findcycle


def matchings(adj,left):
    if not left:
        yield []
        return
    bit=left&-left
    v=bit.bit_length()-1
    for w in bits(adj[v]&left):
        for m in matchings(adj,left^bit^(1<<w)):
            yield [(v,w)]+m


def subdivide(adj,matching):
    out=adj[:]
    for a,b in matching:
        j=len(out)
        out.append((1<<a)|(1<<b))
        out[a]^=(1<<b)|(1<<j)
        out[b]^=(1<<a)|(1<<j)
    return out


def test(gfile):
    tested=graphs=0
    for g in gfile.read_text().splitlines():
        if not g:continue
        adj=graph6(g)
        graphs+=1
        for m in matchings(adj,(1<<len(adj))-1):
            tested+=1
            out=subdivide(adj,m)
            d=4
            while d<=len(out) and findcycle(out,d) is None:
                d*=2
            if d>len(out):
                return dict(status='witness',graph6=g,matching=m,graphs=graphs,tested=tested,adj=[list(bits(a)) for a in out])
    return dict(status='exhausted',graphs=graphs,tested=tested)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('file',type=Path)
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    out=test(args.file)
    if args.save:args.save.write_text(json.dumps(out,indent=2))
    print(out)
