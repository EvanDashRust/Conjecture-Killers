"""Certify forbidden external ear lengths and safe matchings for H15 templates."""
import itertools
import json
from pathlib import Path

from two_defects import graph6,has_cycle

BASE=Path(__file__).parent
SAFE={5:((15,16),(17,19)),6:((8,10),(12,16)),7:((9,11),(13,16)),9:((11,14),),10:((10,14),)}


def paths(g,start,end):
    all_paths=[]
    def visit(path,seen):
        if path[-1]==end:
            all_paths.append(tuple(path))
            return
        nxt=g[path[-1]]&~seen
        while nxt:
            b=nxt&-nxt;nxt^=b
            visit(path+[b.bit_length()-1],seen|b)
    visit([start],1<<start)
    return all_paths


def power(x):return x>=4 and x&(x-1)==0


def match():
    templates=json.loads((BASE/'H15_realizations.json').read_text())['records']
    proofs=[]
    for index,rec in enumerate(templates):
        g=graph6(rec['graph6'].encode())
        assert all(not has_cycle(g,x) for x in (4,8,16,32))
        sockets=[v for v,c in rec['spare']]
        assert all(d==1 and v>2 for v,d in rec['spare'])
        route={p:paths(g,*p) for p in itertools.combinations(sockets,2)}
        external_min={p:next(s for s in range(1,60) if not (s==1 and g[p[0]]>>p[1]&1) and all(not power(s+len(P)-1) for P in pp)) for p,pp in route.items()}
        assert all(s>=3 for s in external_min.values())
        far_root=next((r for r in sockets if all(v>=11 for p,v in external_min.items() if r in p)),None)
        assert not sockets or far_root is not None
        proof={'template':index,'order':len(g),'sockets':sockets,'external_min':[(*p,l) for p,l in external_min.items()],'far_root':far_root}
        if index in SAFE:
            matching=SAFE[index]
            proof['single']=[(p,original,next(P for P in route[p] if power(original+1+len(P)-1))) for p in matching for original in (4,8,16)]
            if len(matching)==2:
                e,f=matching
                for a,b in ((f[0],f[1]),(f[1],f[0])):
                    assert external_min[tuple(sorted((e[0],a)))]+external_min[tuple(sorted((e[1],b)))]-2>8
                proof['double16']=next((P,Q) for P in route[e] for Q in route[f] if set(P).isdisjoint(Q) and len(P)+len(Q)-2==14)
        proofs.append(proof)
        print(index,len(g),sockets,sorted(external_min.values()),far_root,flush=True)
    (BASE/'H15_socket_certificates.json').write_text(json.dumps(proofs,indent=2)+'\n')


if __name__=='__main__':match()
