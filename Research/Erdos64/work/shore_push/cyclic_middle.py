"""Enumerate fixed-interface two-strand length spectra on small cyclic middle torsos."""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import argparse
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'physical_dichotomy'))
from blocks import cycles_paths, cut_table, graph6


def analyze(line, stats, first):
    n,edges=graph6(line)
    if any((len(edges)-f.bit_count()<3 or (len(edges)-f.bit_count()==3 and 1<c.bit_count()<n-1)) for f,c in cut_table(n,edges) if c):
        return
    adj=[{} for v in range(n)]
    for i,(u,v) in enumerate(edges):
        adj[u][v]=adj[v][u]=i
    cycles=list(cycles_paths(n,edges))
    for u,v in combinations(range(n),2):
        if v in adj[u] or set(adj[u]) & set(adj[v]):
            continue
        colors={}
        valid=True
        for s in range(n):
            if s in (u,v) or s in colors:
                continue
            colors[s]=0
            stack=[s]
            while stack:
                z=stack.pop()
                for w in adj[z]:
                    if w in (u,v):
                        continue
                    if w not in colors:
                        colors[w]=1-colors[z]; stack.append(w)
                    if colors[w]==colors[z]:
                        valid=False
        if not valid or sum(colors.values())*2 != n-2:
            continue
        left=list(adj[u].values()); right=list(adj[v].values())
        table=[[set() for j in range(3)] for i in range(3)]
        dyadic=False
        for c in cycles:
            cl=[i for i,e in enumerate(left) if not c>>e&1]
            cr=[i for i,e in enumerate(right) if not c>>e&1]
            if len(cl)==1 and len(cr)==1:
                table[cl[0]][cr[0]].add(c.bit_count()-2)
            if len(cl)==len(cr)==3 and c.bit_count() & (c.bit_count()-1)==0:
                dyadic=True
        for name,pred in [('variable',lambda s:len(s)>1),('gap2',lambda s:any(x+2 in s for x in s))]:
            minima=min(min(sum(pred(s) for s in row) for row in matrix) for matrix in [table,list(zip(*table))])
            row2=any(all(not pred(table[i][j]) for i,j in product(L,R)) for L,R in product(combinations(range(3),2),repeat=2))
            key=('calibration' if dyadic else 'hard',name,minima,row2)
            stats[key]+=1
            if key not in first:
                first[key]=(line,(u,v),[[sorted(s) for s in row] for row in table])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('orders',type=int,nargs='+')
    args=p.parse_args(); first={}
    for n in args.orders:
        stats=Counter()
        for line in (HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines():
            analyze(line,stats,first)
        print(n,dict(stats),flush=True)
    for k,v in first.items():
        print(k, v)
