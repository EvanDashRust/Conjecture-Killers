"""Look for two-independent-seed parallel limbs repeatable arbitrarily many times."""
import json
from itertools import combinations

from bootstrap_witness import BASE,code_graph,find_masks,history


def scan(k,lo,hi,prefix):
    results=[]
    for n in range(hi,lo-1,-1):
        good=[]
        for token in (BASE/f'{prefix}_{k}_{n}.g6').read_text().splitlines():
            graph=code_graph(token);mat=find_masks(graph,n-1)
            for u,v in combinations(range(n),2):
                if v in graph[u] or not mat[u][v]:continue
                lengths=[j for j in range(1,n) if mat[u][v]>>j&1]
                if any((a+b)&(a+b-1)==0 for a in lengths for b in lengths):continue
                label=history(graph,k,(1<<u)|(1<<v))
                if label:good.append(dict(token=token,root=[u,v],lengths=lengths,seeds=label[0],steps=label[1]));break
        print(k,n,'repeatable',len(good),flush=True)
        if good:
            results=good;break
    (BASE/f'bootstrap_parallel_{k}.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    import sys
    scan(*map(int,sys.argv[1:4]),sys.argv[4] if len(sys.argv)>4 else 'independent_seed')
