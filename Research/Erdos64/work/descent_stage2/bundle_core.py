"""Reduce the genuine G78 maximum-cut links using private path alternatives.

Retain explicit physical paths and exact integer sumsets. Parallel links and
degree-two joins act inside one bundle. Removed local circuits are evaluated
before using a smaller ordinary simple graph.
"""
from collections import defaultdict, Counter
from itertools import combinations, product
from pathlib import Path
import json
from weighted_series import cycles, unpack_graph6, dyadic

HERE=Path(__file__).resolve().parent


def orient(path,start):
    return path if path[0]==start else path[::-1]


def reduce_bundles(paths,physical):
    D={};local={};log=[]
    def certify(p):
        assert len(set(p))==len(p) and all(v in physical[u] for u,v in zip(p,p[1:]+p[:1]))
        local.setdefault(len(p),list(p))
    def add(pathset):
        sample=next(iter(pathset.values()));a,b=sample[0],sample[-1]
        if a==b:
            for p in pathset.values():certify(p[:-1])
            return
        key=tuple(sorted((a,b)))
        bucket=D.setdefault(key,{})
        for p,q in product(pathset.values(),bucket.values()):
            p,q=orient(p,key[0]),orient(q,key[0]);certify(p[:-1]+q[:0:-1])
        for val,p in pathset.items():bucket.setdefault(val,orient(p,key[0]))
    for p in paths:add({len(p)-1:tuple(p)})
    while True:
        incidence=defaultdict(list)
        for e in D:
            for u in e:incidence[u].append(e)
        low=next((v for v in sorted(incidence) if len(incidence[v])<=2),None)
        if low is None:break
        edges=incidence[low];choices=[D.pop(e) for e in edges]
        if len(edges)==1:
            log.append(('prune',low));continue
        alts={}
        for p,q in product(*[c.values() for c in choices]):
            p=orient(p,low)[::-1];q=orient(q,low)
            joined=p+q[1:];assert len(set(joined))==len(joined)
            alts.setdefault(len(joined)-1,joined)
        log.append(('suppress',low));add(alts)
    return D,local,log


def test(data):
    physical=unpack_graph6(data['source_graph6'])
    d,local,history=reduce_bundles(data['routes'],physical)
    edges=sorted(d);vs=sorted(set(v for e in edges for v in e))
    deg=Counter(v for e in edges for v in e);assert all(x>=3 for x in deg.values())
    counts=Counter();examples={};bad=[]
    for cyc in cycles(edges):
        s=len(cyc);tot={0:()}
        for i,e in cyc:
            nxt={}
            for w,path in tot.items():
                for a,extension in d[edges[i]].items():
                    nxt.setdefault(w+a,path+orient(extension,e[0])[:-1])
            tot=nxt
        for w,p in tot.items():
            assert len(set(p))==len(p)==w and all(v in physical[u] for u,v in zip(p,p[1:]+p[:1]))
        hits=sorted(w for w in tot if dyadic(w));counts[s,bool(hits)]+=1
        if hits:
            examples.setdefault(s,(hits[0],tot[hits[0]]))
        elif dyadic(s):bad.append((s,sorted(tot)))
    out={'vertices':vs,'degrees':dict(deg),'bundles':{f'{u},{v}':sorted(d[u,v]) for u,v in edges},
         'local_lengths':sorted(local),'contractions':history,'counts':{str(k):v for k,v in counts.items()},
         'dyadic_quotient_misses':bad,'examples':examples}
    (HERE/'bundle_g78.json').write_text(json.dumps(out,indent=1)+'\n')
    print('core vertices/edges',len(vs),len(edges),'local physical lengths',sorted(local),'core cycles by size and dyadic lift',dict(counts),'dyadic quotient misses',bad)
    return out


if __name__=='__main__':test(json.loads((HERE/'weighted_g78.json').read_text()))
