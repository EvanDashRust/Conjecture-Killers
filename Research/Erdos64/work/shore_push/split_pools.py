"""Two disjoint binary branch supports with one optional unused incidence."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
from syndrome_poles import reduce_vector

HERE=Path(__file__).resolve().parent


def audit(cols):
    n=len(cols)
    dx=[i for i,c in enumerate(cols) if len(c)==2]
    dy=[i for i in range(n) if sum(i in c for c in cols)==2]
    basis={}
    mask=lambda c:sum(1<<i for i in c)
    for j,col in enumerate(cols):
        if j in dx:
            continue
        v,b=reduce_vector(mask(col),basis)
        assert v
        basis[v.bit_length()-1]=(v,b^(1<<j))
    def choices(x,y,x0,ys):
        # The spare row is kept distinct from BOTH designated row terminals.
        # This avoids an endpoint collision and gives an injective physical lift.
        for extra,mod,forced in [('none',0,0),('extra_port',mask(cols[x0]),1<<x0)]+[
            ('row_'+str(z),1<<z,0) for z in range(n) if z not in ys]:
            rem,sel=reduce_vector(mask(cols[x])^(1<<y)^mod,basis)
            if rem==0:
                yield extra,sel|forced|(1<<x)
    summary=Counter()
    witnesses=[]
    for xs in combinations(dx,2):
        x0,=set(dx)-set(xs)
        for ys in combinations(dy,2):
            if any(y in cols[x] for x in xs for y in ys):
                summary['ports_adjacent_skipped']+=1
                continue
            candidates=[]
            for sy in permutations(ys):
                a,b=[list(choices(x,y,x0,ys)) for x,y in zip(xs,sy)]
                for (ea,sa) in a:
                    for (eb,sb) in b:
                        if ea!='none' and eb!='none':
                            continue
                        # A row used once by one pool and twice by the other
                        # would conflict at a designated terminal or spare.
                        if sa & sb:
                            continue
                        occ=lambda s,z:sum(s>>u&1 for u,c in enumerate(cols) if z in c)
                        if occ(sa,sy[1]) or occ(sb,sy[0]):
                            continue
                        if ea.startswith('row_') and occ(sb,int(ea[4:])):
                            continue
                        if eb.startswith('row_') and occ(sa,int(eb[4:])):
                            continue
                        candidates.append((int(ea!='none')+int(eb!='none'),ea,eb,sa,sb,sy))
            if not candidates:
                summary['no_split']+=1
                continue
            cost,ea,eb,sa,sb,sy=min(candidates)
            summary['split_with_'+str(cost)+'_extra']+=1
            witnesses.append(dict(xs=xs,ys=sy,extra=[ea,eb],selected=[
                [i for i in range(n) if s>>i&1] for s in (sa,sb)]))
    return dict(summary=summary,split=witnesses)


def main():
    arch=HERE.parent/'terminal_spectra'
    src=json.loads((arch/'coherence_test.json').read_text())
    n=7*src['sheets']
    cols=[[p for p,q in src['edges'] if q==i] for i in range(n)]
    rows=[[q for p,q in src['edges'] if p==i] for i in range(n)]
    fano=json.loads((arch/'fano_palette_barrier.json').read_text())['actual_column_neighbors']
    data={k:audit(cs) for k,cs in [('incoherent_X',cols),('incoherent_Y',rows),('fano_9_X',fano)]}
    for k,stats in data.items():
        print(k,dict(stats['summary']))
    (HERE/'split_pools.json').write_text(json.dumps(data,indent=1)+'\n')


if __name__=='__main__':
    main()
