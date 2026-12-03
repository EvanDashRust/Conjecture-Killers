"""Produce a positive, locally checkable widening-chain certificate for all
45 pairs. Use the small affine cycle space of T instead of scanning G.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from blocks import HERE
import json


def main():
    g=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    nt=len(g['T'])
    edges=g['T']+g['M']
    ids=[(1<<u)|(1<<v) for u,v in edges]
    @lru_cache(maxsize=100000)
    def boundary(mask):
        if not mask:return 0
        bit=mask & -mask
        return ids[bit.bit_length()-1]^boundary(mask^bit)
    adj=[[] for i in range(g['n'])]
    incidences=[0]*len(adj)
    for i,(a,b) in enumerate(edges):
        incidences[a]|=1<<i;incidences[b]|=1<<i
        if i<nt:
            adj[a].append((b,i));adj[b].append((a,i))
    path={0:0};tree=set();q=[0]
    for v in q:
        for u,i in adj[v]:
            if u not in path:
                path[u]=path[v]^(1<<i);tree.add(i);q.append(u)
    base=[0]
    for i,(a,b) in enumerate(g['T']):
        if i not in tree:
            v=path[a]^path[b]^(1<<i)
            base+= [v^b for b in base]
    out=[]
    for i,j in combinations(range(len(g['M'])),2):
        a,b=g['M'][i];u,v=g['M'][j]
        origin=path[a]^path[b]^path[u]^path[v]^(1<<(nt+i))^(1<<(nt+j))
        layers=defaultdict(list)
        for z in base:
            m=z^origin
            node=b;old=1<<(nt+i);length=1
            while node!=a:
                bit=(m&incidences[node])^old
                assert bit and not bit&(bit-1)
                x,y=edges[bit.bit_length()-1]
                node=x^y^node
                old=bit;length+=1
            if length==m.bit_count():layers[length].append(m)
        low={};before={}
        for size in sorted(layers):
            prev=sorted(layers.get(size-2,()),key=low.get)
            for c in layers[size]:
                p=next((p for p in prev if boundary(p&~c).bit_count()<=4),None)
                low[c]=size if p is None else low[p]
                if p is not None:before[c]=p
        end=max(low,key=lambda p:p.bit_count()-2*low[p])
        chain=[end]
        while chain[-1] in before:chain.append(before[chain[-1]])
        chain.reverse()
        assert chain[-1].bit_count()>=2*chain[0].bit_count()-4
        out.append(dict(mates=[i,j],chain=chain))
    (HERE/'linkage_chains.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(len(out),'certified pairs',sum(len(r['chain'])-1 for r in out),'steps')


if __name__=='__main__':main()
