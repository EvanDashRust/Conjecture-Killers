"""Exact independent zero/unit support decision for every root of a cubic cap."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def decode(edges):
    n=max(max(e) for e in edges)+1
    adj=[0]*n
    for i,j in edges:
        adj[i]|=1<<j
        adj[j]|=1<<i
    assert all(a.bit_count()==3 for a in adj)
    piv={}
    kernel=[]
    for i,mask in enumerate(adj):
        route=1<<i
        while mask:
            j=mask.bit_length()-1
            if j not in piv:
                piv[j]=(mask,route)
                break
            a,b=piv[j]
            mask^=a
            route^=b
        else:kernel.append(route)
    shifts=[0]
    for a in kernel:shifts += [s^a for s in shifts]
    census=Counter()
    accepted={e:[] for e in edges}
    for z in range(-1,n):
        mask=0 if z<0 else 1<<z
        route=0
        while mask:
            j=mask.bit_length()-1
            if j not in piv:break
            a,b=piv[j]
            mask^=a
            route^=b
        if mask:continue
        for s in shifts:
            branches=route^s
            if not branches:continue
            if any(branches>>i&1 and a&branches for i,a in enumerate(adj)):continue
            hits=[a & branches for a in adj]
            assert [i for i,h in enumerate(hits) if h.bit_count()%2]==([] if z<0 else [z])
            census[z<0]+=1
            omitted=[None] if z<0 else [i for i in range(n) if hits[z]>>i&1]
            for omit in omitted:
                used=[h if i!=z else h^(1<<omit) for i,h in enumerate(hits)]
                for u,v in edges:
                    if used[u]>>v&1 or used[v]>>u&1:
                        # The cap route of length two containing uv is singled out.
                        mid=u if used[u]>>v&1 else v
                        ends=[i for i in range(n) if used[mid]>>i&1]
                        assert len(ends)==2
                        other_pairs=[h for j,h in enumerate(used) if j!=mid and h]
                        if len(set(other_pairs))<len(other_pairs):
                            continue # remaining parallel rows form literal squares
                        accepted[u,v].append((z,branches,omit))
    return dict(n=n,rank=len(piv),kernel=kernel,independent=dict(census)),accepted


def main():
    cap=json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    edges=sorted(tuple(sorted(e)) for e in cap['T']+cap['M'])
    data,table=decode(edges)
    data['edges']=[dict(edge=e,exact=sum(z<0 for z,b,h in ls),one_spare=sum(z>=0 for z,b,h in ls),
                        witness=ls[:1]) for e,ls in table.items()]
    print(data['n'],data['rank'],data['independent'])
    print('distinguished roots',[(e,len(table[e])) for e in sorted(tuple(sorted(e)) for e in cap['M'])])
    print('all-root histogram',Counter((bool(r['exact']),bool(r['one_spare'])) for r in data['edges']))
    (HERE/'rooted_cap.json').write_text(json.dumps(data,indent=1)+'\n')


if __name__=='__main__':
    main()
