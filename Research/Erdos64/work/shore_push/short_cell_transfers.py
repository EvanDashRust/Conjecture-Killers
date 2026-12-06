"""Physical private path and seam transfer tables for the finite completed-corner cells."""
from itertools import combinations, product
from pathlib import Path
import json
import networkx as nx
from hex_overlap_atoms import ring_edges_theta
from short_ring_cells import native


def tiles():
    path=Path(__file__).with_name('short_corner_local_frontier.jsonl')
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        for word in json.loads(line)['cells']:
            g=nx.from_graph6_bytes(word.encode())
            ports={v for v,d in g.degree() if d==2}
            edges=sorted(e for e in ring_edges_theta(g) if set(e)<=ports)
            matchings=[m for m in combinations(edges,len(ports)//2)
                       if set().union(*map(set,m))==ports]
            for m in matchings:
                yield word,g,m


def transit(g,left,right):
    f=g.copy()
    f.remove_edges_from((left,right))
    table={}
    for i,j in product(range(2),repeat=2):
        private=f.copy()
        private.remove_nodes_from([left[1-i],right[1-j]])
        table[i,j]={len(p)-1 for p in nx.all_simple_paths(private,left[i],right[j])}
    return table


def join(a,b,twist):
    return {(p,q):{x+y+(i^j^twist) for i,j in product(range(2),repeat=2)
                   for x in a[p,i] for y in b[j,q]} for p,q in product(range(2),repeat=2)}


def capped(a):
    return {(p,q):{x+(p^i)+(q^j) for i,j in product(range(2),repeat=2) for x in a[i,j]}
            for p,q in product(range(2),repeat=2)}


def options(tables, step):
    opts=[]
    for a in range(2,20):
        for c in range(2):
            end=step*((a+step-1)//step)
            if all(set(range(a+(p^q^c),a+(p^q^c)+end+1,step))<=s
                   for (p,q),s in tables.items()):
                opts.append((a,c))
    return opts


def report():
    h={(0,0):{1},(1,1):{3},(1,0):set(),(0,1):set()}
    t={(0,0):{2},(1,1):{2},(1,0):{5},(0,1):{5}}
    for word,g,m in tiles():
        if len(g)<=8:
            continue
        failures=[0,0]
        total=0
        for a,b in combinations(m,2):
            r=transit(g,a,b)
            for z in (r,{(v,u):s for (u,v),s in r.items()}):
                for simple,twist in product((h,t),range(2)):
                    table=capped(join(z,simple,twist))
                    for i in (1,2):
                        failures[i-1]+=not options(table,i)
                    total+=1
        print(word,total,failures)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--export-tiles',action='store_true')
    if p.parse_args().export_tiles:
        seen=set()
        records=[]
        for word,g,m in tiles():
            if word not in seen:
                seen.add(word)
                records.append(dict(word=word,n=len(g),edges=sorted(ring_edges_theta(g)),seams=m))
        print(json.dumps(records,indent=1))
    else:
        report()
