"""Find a pair of edges met oddly by every dyadic in a connected simple cubic graph."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import graph6


def of_length(n,edges,length):
    adj=[[] for _ in range(n)]
    for j,(u,v) in enumerate(edges):
        adj[u].append((v,j))
        adj[v].append((u,j))
    for root in range(n-length+1):
        def visit(v,first,seen,used,left):
            for w,j in adj[v]:
                if left==1:
                    if w==root and first<v:
                        yield used|1<<j
                elif w>root and not (seen>>w&1):
                    yield from visit(w,first,seen|1<<w,used|1<<j,left-1)
        for first,j in adj[root]:
            if first>root:
                yield from visit(first,first,(1<<root)|(1<<first),1<<j,length-1)


def test(line,stats):
    n,edges=graph6(line)
    pairs=[(1<<i)|(1<<j) for i,j in combinations(range(len(edges)),2)
           if set(edges[i]).isdisjoint(edges[j])]
    length=4
    hist=Counter()
    while length<=n:
        for c in of_length(n,edges,length):
            pairs=[p for p in pairs if (p&c).bit_count()==1]
            hist[length]+=1
            if not pairs:
                stats['excluded_at_'+str(length)]+=1
                return None
        length*=2
    return dict(order=n,graph6=line,marked=[es for i,es in enumerate(edges) if pairs[0]>>i&1],
                dyadic_counts=hist, qualifying_pairs=len(pairs))


def main():
    out={}
    for order in map(int,sys.argv[1:]):
        stats=Counter()
        for line in (HERE.parent/'reviewer'/f'cub{order:02}.g6').read_text().splitlines():
            stats['tested']+=1
            hit=test(line,stats)
            if hit is not None:
                out['witness']=hit
                break
        out[str(order)]=stats
        print(order,dict(stats),out.get('witness',''),flush=True)
        if 'witness' in out:
            break
    (HERE/'marked_parity.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    main()
