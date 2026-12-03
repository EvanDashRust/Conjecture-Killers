"""Seek a cap violating all local one-shore menu simulations in the fixed 56-site donor."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

from reciprocal_check import inverse
from seam_menus import PAIRS,catalogue,menus,physical_menu,simulations

HERE=Path(__file__).resolve().parent


def check(source):
    graph=json.loads(source.read_text())
    es=sorted(map(tuple,graph['edges']+graph['removed']))
    m=28
    ys=[{a for a,b in es if b==j} for j in range(m)]
    labs=[1+i//4 for i in range(m)]
    options=catalogue()
    counts=Counter()
    for removed in combinations(es,3):
        xs,bs=zip(*removed)
        r=[labs[x] for x in xs]
        q=[labs[b] for b in bs]
        v=r[0]^r[1]^r[2]
        if not v or not q[0]^q[1]^q[2] or len(set(r))*len(set(q))!=9:
            continue
        contacts=[next((x for x in ys[b] if labs[x]==v),None) for b in bs]
        if None in contacts:
            continue
        counts['eligible']+=1
        inc=[ns-{x for x,b in removed if b==j} for j,ns in enumerate(ys)]
        inv=inverse(inc)
        spectra=[]
        raw=[]
        for k in range(3):
            w,=inc[bs[k]]-{contacts[k]}
            s={a for a,mask in enumerate(inv) if mask>>w&1}
            assert s & set(bs)==set(bs)-{bs[k]}
            pairs=[]
            for x in range(m):
                hit=sorted(a for a in s if x in inc[a])
                if x==w:
                    z,=hit
                elif hit:
                    a,b=hit
                    pairs.append((a,b))
            ports=list(bs)
            ports[k]=z
            spectra.append(menus(pairs,ports))
            raw.append(dict(ports=ports,links=pairs))
        union=physical_menu(spectra)
        basic=False
        for j,p in enumerate(PAIRS):
            b=next(k for k in range(3) if k not in p)
            basic|=any(spectra[i][j] <= union[j] for i in p)
            basic|={s+1 for s in spectra[b][j]} <= union[j]
        if basic:
            counts['direct']+=1
            continue
        # Any of the actual three-poles may serve as a reference ONLY if it is
        # internally dyadic-free, as minimality would require. Use the spectra
        # as a necessary simulation test even in this positive donor.
        reference={s:('actual',i) for i,s in enumerate(spectra)}
        if simulations(spectra,reference):
            counts['reference']+=1
            continue
        if simulations(spectra,options):
            counts['catalogue']+=1
            continue
        counts['barriers']+=1
        return dict(counts=counts,complete=False,removed=removed,contacts=contacts,raw=raw,
                    spectra=[[sorted(p) for p in ms] for ms in spectra])
    return dict(counts=counts,complete=True)


if __name__=='__main__':
    result=check(HERE.parent/'terminal_spectra/coherence_test.json')
    (HERE/'seam_separation.json').write_text(json.dumps(result,indent=1)+'\n')
    print(result['complete'],result['counts'],result.get('removed'))
