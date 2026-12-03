"""Minimize degree-two vertices over the 2-isomorphism class of a
2-connected simple graph. Each nontrivial series class is a cyclic
arrangement of its own real edges and the blocks of its complement.
"""
from itertools import combinations
from pathlib import Path
import argparse
from parity_search import bits,graph6


def edgelist(adj):
    return [(u,v) for u,row in enumerate(adj) for v in bits(row) if u<v]


def blocks(n,edges,skip):
    """Tarjan edge blocks, singleton bridges included, isolates omitted."""
    adj=[[] for _ in range(n)]
    for j,(u,v) in enumerate(edges):
        if j not in skip:
            adj[u].append((v,j));adj[v].append((u,j))
    enter=[-1]*n;low=[-1]*n;stack=[];out=[];t=0
    def visit(v,prev):
        nonlocal t
        enter[v]=low[v]=t;t+=1
        for w,e in adj[v]:
            if e==prev:continue
            if enter[w]<0:
                stack.append(e)
                visit(w,e)
                low[v]=min(low[v],low[w])
                if low[w]>=enter[v]:
                    block=[]
                    while True:
                        top=stack.pop();block.append(top)
                        if top==e:break
                    out.append(block)
            elif enter[w]<enter[v]:
                low[v]=min(low[v],enter[w]);stack.append(e)
    for i in range(n):
        if enter[i]<0:visit(i,-1)
    return out


def minimum(adj):
    edges=edgelist(adj);m=len(edges);n=len(adj)
    if n<3 or any(x.bit_count()<2 for x in adj) or len(blocks(n,edges,set()))!=1:
        raise ValueError('input must be 2-connected and simple')
    seen=set();classes=[];avoidable=0;fixed=0
    for e in range(m):
        if e in seen:continue
        bridges={part[0] for part in blocks(n,edges,{e}) if len(part)==1}
        cls={e}|bridges
        seen.update(cls)
        if len(cls)<2:continue
        comp=blocks(n,edges,cls)
        assert all(len(part)>1 for part in comp)
        mandatory=max(0,len(cls)-len(comp))
        current=sum(1 for i,row in enumerate(adj) if row.bit_count()==2 and
                    all(j in cls for j,edge in enumerate(edges) if i in edge))
        assert mandatory<=current
        fixed+=mandatory;avoidable+=current-mandatory
        classes.append((len(cls),len(comp),current,mandatory))
    assert fixed+avoidable==sum(x.bit_count()==2 for x in adj)
    return fixed,avoidable,classes


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('file',type=Path)
    a=p.parse_args()
    for line in a.file.read_text().splitlines():
        g=graph6(line.split()[-1]);print(len(g),minimum(g))
