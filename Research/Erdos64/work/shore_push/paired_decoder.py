"""Test cancellation of one short and one long link in archived incidence donors."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from syndrome_poles import reduce_vector
from marked_parity import of_length

HERE=Path(__file__).resolve().parent


def run(cols):
    n=len(cols)
    bad_x=[i for i,col in enumerate(cols) if len(col)==2]
    bad_y=[i for i in range(n) if sum(i in c for c in cols)==2]
    basis={}
    to_bits=lambda col:sum(1<<i for i in col)
    for j,col in enumerate(cols):
        if j in bad_x:
            continue
        v,u=reduce_vector(to_bits(col),basis)
        assert v
        basis[v.bit_length()-1]=(v,u^(1<<j))
    stats=Counter()
    outcomes=[]
    for xs in combinations(bad_x,2):
        for ys in combinations(bad_y,2):
            v,support=reduce_vector(to_bits(cols[xs[0]])^to_bits(cols[xs[1]])^to_bits(ys),basis)
            if v:
                stats['incompatible_boundary_syndrome']+=1
                continue
            selected=[i for i in range(n) if support>>i&1 or i in xs]
            mid=[]
            edges=[]
            ends={}
            for y in range(n):
                uses=[j for j,i in enumerate(selected) if y in cols[i]]
                if y in ys:
                    assert len(uses)==1
                    ends[y]=uses[0]
                elif uses:
                    a,b=uses
                    mid.append(y)
                    edges.append((a,b))
            marks=[tuple(sorted(selected.index(i) for i in xs)),
                   tuple(sorted(ends.values()))]
            if len(set(sum((list(x) for x in marks),[])))!=4:
                stats['coincident_ports']+=1
                continue
            completed=edges+marks
            if len({tuple(sorted(e)) for e in completed})!=len(completed):
                stats['parallel_completion']+=1
                continue
            nsel=len(selected)
            deg=[sum(i in edge for edge in completed) for i in range(nsel)]
            assert set(deg)=={3}
            cycs={}
            length=4
            while length<=nsel and (0 not in cycs or 2 not in cycs):
                for mask in of_length(nsel,completed,length):
                    mark_count=(mask>>len(edges)).bit_count()
                    if mark_count not in cycs:
                        route=[edge for j,edge in enumerate(completed) if mask>>j&1]
                        cycs[mark_count]=dict(length=length,unweighted_edges=route,mask=mask)
                    if 0 in cycs and 2 in cycs:
                        break
                length*=2
            key=''.join(str(k) for k in (0,2) if k in cycs) or 'parity_obstruction'
            stats[key]+=1
            outcomes.append(dict(xs=xs,ys=ys,selected=selected,edges=edges,mids=mid,
                                 marks=marks,single_neighbors=ends,found=cycs))
    return dict(counts=stats,decoded=outcomes)


def main():
    arch=HERE.parent/'terminal_spectra'
    src=json.loads((arch/'coherence_test.json').read_text())
    n=7*src['sheets']
    data={'incoherent_X':[[p for p,q in src['edges'] if q==i] for i in range(n)],
          'incoherent_Y':[[q for p,q in src['edges'] if p==i] for i in range(n)]}
    fano=json.loads((arch/'fano_palette_barrier.json').read_text())
    data['fano_9_sheet_X']=fano['actual_column_neighbors']
    out={name:run(cols) for name,cols in data.items()}
    for key,v in out.items():
        print(key,dict(v['counts']))
    (HERE/'paired_decoder.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    main()
