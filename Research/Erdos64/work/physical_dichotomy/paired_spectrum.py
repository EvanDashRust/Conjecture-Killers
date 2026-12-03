"""Every matching-edge-pair spectrum in the genuine hard cut, by affine
binary cycle spaces. Connectivity and degree two are both checked before a
physical edge count is accepted as a simple circuit length.
"""
from collections import Counter
from itertools import combinations
import json
from blocks import HERE,dyadic


def main():
    g=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    T=[tuple(e) for e in g['T']]
    M=[tuple(e) for e in g['M']]
    adj=[[] for i in range(g['n'])]
    for i,(u,v) in enumerate(T):
        adj[u].append((v,i));adj[v].append((u,i))
    tree=set()
    path={0:0};q=[0]
    for v in q:
        for u,i in adj[v]:
            if u not in path:
                tree.add(i);path[u]=path[v]^(1<<i);q.append(u)
    space=[0]
    for i,(u,v) in enumerate(T):
        if i not in tree:
            z=(1<<i)^path[u]^path[v]
            space+= [t^z for t in space]
    rows=[]
    for (i,e),(j,f) in combinations(enumerate(M),2):
        a,b=e;c,d=f;origin=path[a]^path[b]^path[c]^path[d]
        examples={}
        for t in space:
            mask=origin^t
            length=mask.bit_count()+2
            if length in examples:continue
            ne={}
            def link(x,y):
                ne.setdefault(x,[]).append(y)
                ne.setdefault(y,[]).append(x)
            link(a,b);link(c,d)
            while mask:
                h=mask & -mask;link(*T[h.bit_length()-1]);mask-=h
            if any(len(ls)!=2 for ls in ne.values()):continue
            seq=[a,b]
            while seq[-1]!=a:
                u,v=seq[-2:]
                seq.append(next(x for x in ne[v] if x!=u))
            if len(seq)==length+1:examples[length]=seq[:-1]
        ls=sorted(examples)
        blocks=[]
        for val in ls:
            if not blocks or blocks[-1][1]+2!=val:blocks.append([val,val])
            else:blocks[-1][1]=val
        rows.append(dict(matching_indices=[i,j],shore_pair=[g['color'][a],g['color'][c]],intervals=blocks,
                    dyadics={n:v for n,v in examples.items() if dyadic(n)}))
    print('dyadic target sets',dict(Counter(tuple(sorted(r['dyadics'])) for r in rows)),
          'single even interval',sum(len(r['intervals'])==1 for r in rows),'of',len(rows))
    print('interval doubling',sum(any(b>=2*a-2 for a,b in r['intervals']) for r in rows))
    (HERE/'paired_spectrum.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')


if __name__=='__main__':main()
