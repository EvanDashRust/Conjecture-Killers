"""Exact same-scale repairs with up to six spokes in the modular graph."""
from collections import Counter
from itertools import combinations, product
from matched_rectangle_exchange import physical_cycle, reduced_components


def audit(m,c,num):
    inverse=pow(c,-1,m)
    starts=range(1,m)
    counts=Counter()
    first=None
    # In the symmetric difference, the omitted two vertices make the
    # sum of the positive gap lengths num+2. There are no two-spoke
    # components since the original two straight rails have no such
    # circuit of length <= 14 (checked explicitly for num=2 as well).
    for cuts in combinations(range(1,num+2),num-1):
        marks=(0,*cuts,num+2)
        lens=[b-a for a,b in zip(marks,marks[1:])]
        for signs in product((-1,1),repeat=num):
            steps=[a*b for a,b in zip(lens,signs)]
            if (c*sum(steps[::2])+sum(steps[1::2]))%m:
                continue
            counts['closed patterns']+=1
            for z in starts:
                u=z
                gaps=[[],[]]
                for i,step in enumerate(steps):
                    side=i%2
                    v=u+step
                    if not 1<=v<m:
                        break
                    lo,hi=sorted((u,v))
                    if any(lo<=y and x<=hi for x,y in gaps[side]):
                        break
                    gaps[side].append((lo,hi))
                    u=(v*(c if side==0 else inverse))%m
                else:
                    assert u==z
                    comps=reduced_components(m,c,[gaps])
                    counts[comps]+=1
                    if comps==1 and first is None:
                        first=(gaps,physical_cycle(m,c,[gaps]))
    return counts,first


if __name__=='__main__':
    import json
    from pathlib import Path
    for num in (2,4,6):
        counts,first=audit(1026,379,num)
        print(num,dict(counts),'example',first[0] if first else None)
        if first:
            gaps,cycle=first
            assert len(cycle)==2048
            Path(__file__).with_name('matched_exchange_'+str(num)+'.json').write_text(
                json.dumps(dict(modulus=1026,slope=379,gaps=gaps,cycle=cycle),
                           separators=(',',':'))+'\n')
