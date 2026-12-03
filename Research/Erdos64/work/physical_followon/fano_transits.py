"""Crossing path menus and interval certificates on rings of surviving Fano patches."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json
from heawood_matching import physical
HERE=Path(__file__).resolve().parent

def menus(patch,rows):
    result=Counter()
    for r in rows:
        if r['realization'] is None:continue
        g,_,_=physical(patch,r['color'],r['heavy'])
        ports=[v for v in range(len(patch['vertices'])) if len(g[v])<3]
        for a,b in combinations(ports,2):
            def visit(v,used):
                if v==b:
                    yield used.bit_count()-1
                    return
                for w in g[v]:
                    if not used>>w&1:
                        yield from visit(w, used|(1<<w))
            result[tuple(sorted(set(visit(a,1<<a))))]+=1
    return result

def intervals(values):
    for l in sorted(values):
        if l-2 in values:continue
        h=l
        while h+2 in values:h+=2
        yield l,h

def run():
    patch=json.loads((HERE/'heawood_patch.json').read_text())['[0, 1]']
    rows=json.loads((HERE/'signed_ports.json').read_text())
    paths=menus(patch,rows)
    assert all(max(b-a for a,b in zip(p,p[1:]))<=6 for p in paths)
    # A pair gives a starter interval of width >=4, thereafter translations
    # by any port menu overlap or abut on their common step-two lattice.
    # The comparison with length-doubling budgets one connector per piece.
    records=[]
    for a,b in combinations_with_replacement(sorted(paths),2):
        sums={x+y for x in a for y in b}
        choices=[(h-2*l,l,h) for l,h in intervals(sums) if h-l>=4]
        slack,l,h=max(choices)
        records.append(dict(a=a,b=b,lo=l,hi=h,slack=slack))
    slacks=Counter(r['slack'] for r in records)
    print('menus',len(paths),'single slack',min(max(p)-2*min(p) for p in paths),
          'pair slack',min(slacks),'distribution',sorted(slacks.items()))
    report=dict(menus=[dict(lengths=p,multiplicity=n) for p,n in sorted(paths.items())],
                initial_pairs=records)
    (HERE/'fano_transits.json').write_text(json.dumps(report,separators=(',',':'))+'\n')
if __name__=='__main__':run()
