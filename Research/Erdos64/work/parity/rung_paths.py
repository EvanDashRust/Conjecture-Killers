"""Fold the union of an oriented path and its involutive image.

Interior positions of the simple path form a partial matching: paired
positions name involutive images, unmatched positions get a fresh image.
The two endpoints are paired. This exhausts the abstract intersection
patterns allowed by freeness, without any minimum degree assumption.
"""
import argparse
from itertools import count
import json
from pathlib import Path


def patterns(vertices):
    if not vertices:
        yield ()
        return
    a, *others = vertices
    yield from patterns(others)
    for i, b in enumerate(others):
        for rest in patterns(others[:i]+others[i+1:]):
            yield ((a,b),)+rest


def folded(p, pairs):
    mate = {0:p, p:0}
    for a,b in pairs:
        mate[a],mate[b] = b,a
    spare = count(p+1)
    for i in range(1,p):
        if i not in mate:
            j=next(spare)
            mate[i],mate[j]=j,i
    edges = {(0,p)}
    for i in range(p):
        edges.add((i,i+1))
        edges.add(tuple(sorted((mate[i],mate[i+1]))))
    adj = [0]*len(mate)
    for a,b in edges:
        adj[a] |= 1<<b
        adj[b] |= 1<<a
    return adj


def findcycle(adj, length):
    def visit(mask,path):
        if len(path)==length:
            if adj[path[-1]] & (1<<path[0]):
                return path
            return None
        avail=adj[path[-1]]&mask
        while avail:
            bit=avail&-avail
            avail-=bit
            result=visit(mask^bit,path+[bit.bit_length()-1])
            if result is not None:
                return result
        return None
    for i in range(len(adj)-length+1):
        out=visit((1<<len(adj))-(2<<i),[i])
        if out is not None:
            return out
    return None


def run(p,stop_first=True):
    layers={}
    tested=0
    failures=0
    first=None
    for pairs in patterns(list(range(1,p))):
        a=folded(p,pairs)
        d=4
        while d<=len(a) and findcycle(a,d) is None:
            d*=2
        tested+=1
        if d>len(a):
            failures+=1
            if first is None:
                first=dict(pairs=pairs,adjacency=[list(i for i in range(len(a)) if row>>i&1) for row in a])
            if stop_first:
                break
        else:
            layers[d]=layers.get(d,0)+1
    return dict(path_length=p,tested=tested,failures=failures,first=first,first_cycle_histogram=layers)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('length',type=int)
    ap.add_argument('--all',action='store_true')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    ans=run(args.length,not args.all)
    if args.save:
        args.save.write_text(json.dumps(ans,indent=2))
    print(ans)
