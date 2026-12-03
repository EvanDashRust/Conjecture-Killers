"""Test unlimited parallel copies along three independent seed vertices."""
import json
from itertools import combinations

from bootstrap_witness import BASE,code_graph,find_masks,history
from fused import paths


def run(k,lo,hi):
    power=sum(1<<p for p in (4,8,16,32,64,128))
    output=[]
    for n in range(hi,lo-1,-1):
        for tok in (BASE/f'independent_seed_{k}_{n}.g6').read_text().splitlines():
            g=code_graph(tok);mat=find_masks(g,n-1)
            for a,b,c in combinations(range(n),3):
                if b in g[a] or c in g[a] or c in g[b]:continue
                pair_masks=(mat[a][b],mat[b][c],mat[a][c])
                # Since independent anchors with a two-edge path cannot repeat,
                # all anchors are at pairwise distance at least three. Paths
                # of at most five edges therefore avoid the third anchor.
                if any(q&((1<<2)|(1<<4)) or (q>>3&1 and q>>5&1) for q in pair_masks):continue
                # Cycles visiting all three common vertices split into three arcs,
                # each of which avoids the third common vertex. Distinct copies
                # realize all sums. Two-common-vertex cycles were checked above.
                x,y,z=[paths(g,*p)[0] for p in ((a,b,c),(b,c,a),(a,c,b))]
                if any(mask>>j&1 and (mat[i][u]<<j)&power for mask,i,u in ((x,a,b),(y,b,c),(z,a,c)) for j in range(1,n)):continue
                if any(x>>i&1 and y>>j&1 and (z<<(i+j))&power for i in range(1,n) for j in range(1,n)):continue
                h=history(g,k,(1<<a)|(1<<b)|(1<<c))
                if h is None:continue
                output.append(dict(tok=tok,roots=[a,b,c],seeds=h[0],steps=h[1]));break
        print(k,n,len(output),flush=True)
        if output:break
    (BASE/f'bootstrap_parallel3_{k}.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    import sys;run(*map(int,sys.argv[1:4]))
