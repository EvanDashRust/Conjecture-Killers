"""Decide all clean and one-spare strict halvings, with either physical end a branch or a private one-edge tail."""
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def binary(adj):
    basis={}
    kernel=[]
    for i,row in enumerate(adj):
        x=1<<i
        while row:
            j=row.bit_length()-1
            if j not in basis:
                basis[j]=row,x
                break
            h,y=basis[j];row^=h;x^=y
        else:kernel.append(x)
    shifts=[0]
    for h in kernel:shifts.extend([x^h for x in shifts])
    def fiber(rhs):
        x=0
        while rhs:
            j=rhs.bit_length()-1
            if j not in basis:return []
            h,y=basis[j];rhs^=h;x^=y
        return [x^h for h in shifts]
    return fiber


def bits(m):
    while m:
        low=m&-m
        yield low.bit_length()-1
        m^=low


def rooted(edges,e):
    n=max(max(a) for a in edges)+1
    u,v=e
    adj=[0]*n
    for a,b in edges:
        if (a,b)==e:continue
        adj[a]|=1<<b;adj[b]|=1<<a
    fiber=binary(adj)
    result=defaultdict(list)
    for fu,fv in product(range(2),repeat=2):
        need=(fu<<u)|(fv<<v)
        for z in range(-1,n):
            for mask in fiber(need^(0 if z==-1 else 1<<z)):
                if mask>>u&1==fu or mask>>v&1==fv:continue
                if any(adj[i]&mask for i in bits(mask)):continue
                hits={i:tuple(bits(h&mask)) for i,h in enumerate(adj) if h&mask}
                tail=set(bits(need))
                if any(i not in hits for i in tail):continue
                for ends in product(hits[u] if fu else [u],hits[v] if fv else [v]):
                    if ends[0]==ends[1]:continue
                    for omitted in (hits[z] if z>=0 and z not in tail else [None]):
                        routes={}; lost=[]; valid=True
                        for i,ls in hits.items():
                            if i in tail:
                                lost.extend(x for x in ls if x!=ends[int(i==v)])
                            else:
                                if i==z:ls=tuple(x for x in ls if x!=omitted);lost.append(omitted)
                                if ls:
                                    if len(ls)!=2 or ls in routes:valid=False;break
                                    routes[ls]=i
                        if not valid:continue
                        assert len(lost)==int(z>=0)
                        deg=Counter(b for pair in routes for b in pair)
                        assert all(deg[s]==3-ends.count(s)-lost.count(s) for s in bits(mask))
                        result[fu+fv-1,z>=0].append((mask,ends,routes))
    return result


def main():
    cap=json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    edges=sorted(tuple(sorted(e)) for e in cap['T']+cap['M'])
    table={}
    for e in edges:
        d=rooted(edges,e)
        table[str(e)]={str(k):len(ls) for k,ls in d.items()}
    old=json.loads((HERE/'rooted_cap.json').read_text())
    for row in old['edges']:
        e=str(tuple(row['edge']))
        assert bool(row['exact'])==bool(table[e].get('(0, False)'))
        assert bool(row['one_spare'])==bool(table[e].get('(0, True)'))
    print('every rooted halving excluded',sum(not t for t in table.values()),'of',len(edges))
    print('prescribed root',table['(20, 23)'])
    print('maximum-cut mates',[(e,table[str(tuple(sorted(e)))]) for e in cap['M']])
    (HERE/'rooted_offsets.json').write_text(json.dumps(table,indent=1)+'\n')

if __name__=='__main__':main()
