"""Refine surviving abelian relations by simplicity of actual 16-edge walks."""
from collections import Counter
from functools import cache
from pathlib import Path
import json
from abelian_relations import hnf, reduce_row
from heawood_rectangles import configurations
from punctured_heawood import base_cycles

HERE = Path(__file__).resolve().parent
ZERO = (0,)*8


def sign(v):
    return min(tuple(v),tuple(-x for x in v))


def walk_menus(length):
    E,_=base_cycles()
    chords=configurations()['chords']
    adj={v:[] for v in range(1,15)}
    for u,v in E:
        i=chords.index((u,v)) if (u,v) in chords else -1
        adj[u].append((v,i,1))
        adj[v].append((u,i,-1))
    walks={}
    for root in adj:
        path=[root]
        prefix=[ZERO]
        def visit():
            u=path[-1]
            for v,i,delta in adj[u]:
                if len(path)>1 and v==path[-2]:
                    continue
                values=list(prefix[-1])
                if i>=0:
                    values[i]+=delta
                total=tuple(values)
                if len(path)==length:
                    if v!=root or path[1]==u:
                        continue
                    # Record every repeated base-site difference before closure.
                    bad={sign(tuple(a-b for a,b in zip(prefix[j],prefix[k])))
                         for j in range(length) for k in range(j) if path[j]==path[k]}
                    if ZERO in bad:
                        continue
                    key=(sign(total),tuple(sorted(bad)))
                    walks.setdefault(key,tuple(path))
                elif v>=root:
                    path.append(v)
                    prefix.append(total)
                    visit()
                    prefix.pop()
                    path.pop()
        visit()
    return [(a,b,ring) for (a,b),ring in walks.items()]


def run():
    source=json.loads((HERE/'abelian_relations.json').read_text())
    roots=[tuple(tuple(a) for a in rows) for rows in source['examples']]
    assert len(roots)==source['counts']['surviving_quotients']
    data=configurations()
    eight=[tuple(v) for v,c in zip(data['vectors'],data['cycles']) if len(c)==8]
    walks=walk_menus(16)
    print('16-walk descriptors',len(walks),flush=True)
    certificates={}
    unresolved=[]
    stats=Counter()
    @cache
    def check(B):
        @cache
        def red(row):
            return reduce_row(row,B)
        if any(red(v)==ZERO for v in eight):
            stats['simple_base_C8']+=1
            return
        best=None
        for total,bad,ring in walks:
            if red(total)!=ZERO:
                continue
            deltas={red(v) for v in bad}
            if ZERO in deltas:
                continue
            descendants=tuple(sorted({hnf((*B,v)) for v in deltas}))
            # A collision forcing an original C8 is an immediately certified branch.
            hard=tuple(n for n in descendants if not any(reduce_row(v,n)==ZERO for v in eight))
            score=(len(hard),len(descendants))
            if best is None or score<best[0]:
                best=(score,ring,descendants,hard)
                if not hard:
                    break
        if best is None:
            stats['unresolved']+=1
            unresolved.append(B)
            return
        score,ring,descendants,hard=best
        stats['closed_walk']+=1
        certificates[B]=dict(basis=B,walk=ring,collision_bases=descendants)
        for n in hard:
            check(n)
    for r in roots:
        check(r)
    print(dict(stats), 'first unresolved',unresolved[:1],flush=True)
    (HERE/'abelian_refinement.json').write_text(json.dumps(dict(counts=stats,
        proofs=list(certificates.values()),unresolved=unresolved),separators=(',',':'))+'\n')


if __name__=='__main__':
    run()
