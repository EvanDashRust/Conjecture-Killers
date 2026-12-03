"""Trace literal path/cycle components of simultaneous transfer selections.

No quotient edges are used for measurement. Every component witness is
checked for simplicity and adjacency in the original physical graph.
"""
from collections import Counter
import json
from pathlib import Path
from verify_realization import solve

HERE=Path(__file__).resolve().parent


def labels(rows):
    m=len(rows);d=m-6
    rr=[sum(1<<v for v in row) for row in rows]
    return solve([v&((1<<d)-1) for v in rr[:d]],[v>>d for v in rr[:d]])+[1<<i for i in range(6)]


def paired(data):
    rows=data['B_neighbors_in_A'];m=len(rows);d=m-6;cols=[[] for _ in rows]
    physical=[set() for _ in range(2*m+1)]
    for b,row in enumerate(rows):
        for a in row:
            cols[a].append(b);physical[a].add(m+b);physical[m+b].add(a)
    terminal={v for j in range(d,m) for v in (j,m+j)}
    for v in terminal:physical[v].add(2*m);physical[2*m].add(v)
    x,y=labels(rows),labels(cols)
    def sets(labs):
        return [[i for i,l in enumerate(labs) if (l&c).bit_count()%2] for c in range(64)]
    aa,bb=sets(x),sets(y)
    stats=Counter();examples={};successful=Counter()
    for i in range(1,64):
        active=set(aa[i])
        for j in range(1,64):
            adj={}
            for b in bb[j]:
                for a in rows[b]:
                    if a in active:
                        adj.setdefault(a,[]).append(m+b);adj.setdefault(m+b,[]).append(a)
            ends=[v for v in adj if len(adj[v])==1]
            assert all(len(ns)<=2 for ns in adj.values()) and set(ends)<=terminal
            # Every terminal boundary parity must agree with the actual adjacency.
            boundary=[(1<<(-k%5))|(1<<((1-k)%5)) for k in range(5)]+[32]
            predicted={d+k for k,l in enumerate(boundary) if (i>>k)&1 and (j&l).bit_count()%2}
            predicted.update(m+d+k for k,l in enumerate(boundary) if (j>>k)&1 and (i&l).bit_count()%2)
            assert set(ends)==predicted
            done=set();hit=set()
            for start in ends+list(adj):
                if start in done:continue
                path=[start];last=None;v=start
                while v not in done:
                    done.add(v);w=next((w for w in adj[v] if w!=last and w not in done),None)
                    if w is None:break
                    path.append(w);last,v=v,w
                if start in ends:
                    assert path[-1] in ends
                    path.append(2*m);kind='apex'
                else:
                    assert start in adj[path[-1]];kind='internal'
                length=len(path)
                if length>=4 and not length&(length-1):
                    assert len(path)==len(set(path)) and all(b in physical[a] for a,b in zip(path,path[1:]+path[:1]))
                    stats[kind,length]+=1;hit.add(kind)
                    examples.setdefault(f'{kind}_{length}',{'cuts':[i,j],'cycle':path})
            for k in hit:successful[k]+=1
            if hit:successful['any']+=1
    return {'pair_count':63**2,'successful_pairs':dict(successful),'occurrences':{f'{k}_{l}':v for (k,l),v in sorted(stats.items())},'examples':examples}


if __name__=='__main__':
    for src in ('apex_realization','apex_short_free'):
        ans=paired(json.loads((HERE/(src+'.json')).read_text()))
        print(src,ans['successful_pairs'],ans['occurrences'],flush=True)
        (HERE/(src+'_paired.json')).write_text(json.dumps(ans,indent=1)+'\n')
