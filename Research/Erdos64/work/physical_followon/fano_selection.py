"""Verify the four-port selection and all interval seed inequalities."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json
from heawood_matching import physical, feasible
from signed_ports import audit
from fano_transits import intervals
HERE=Path(__file__).resolve().parent

def run():
    patch=json.loads((HERE/'heawood_patch.json').read_text())['[0, 1]']
    rows=json.loads((HERE/'fano_fringe.json').read_text())
    seeds=json.loads((HERE/'fano_transits.json').read_text())['initial_pairs']
    need_low={tuple(r['a']) for r in seeds if r['slack']<2}
    assert all(r['slack']>=2 or (r['a']==r['b'] and r['slack']==0) for r in seeds)
    cases=[];turns=set();hub_choices=[]
    for r in rows:
        c,h=r['color'],r['heavy']
        graph,colors,_=physical(patch,c,h)
        caps={int(k):v for k,v in r['caps'].items()}
        # Direct external unit joins and two unit spokes via a separate hub.
        hub_ok={}
        for a,b in combinations(caps,2):
            def walk(v,used):
                if v==b:
                    yield len(used)-1
                    return
                for w in graph[v]-used:yield from walk(w,used|{w})
            L=set(walk(a,{a}))
            hub_ok[a,b]=all(any(not((x+t)&(x+t-1)) for x in L)
                            for t in (1,2) if (min(L)+t)%2==0)
        choice=next(P for P in combinations(caps,4) if all(hub_ok[e] for e in combinations(P,2)))
        hub_choices.append(dict(color=c,heavy=h,selected=choice))
        variants=[caps]
        if (c,h)==(4064,1153):
            assert colors[10]==colors[11]
            assert feasible(patch,c,h,exact=audit,fringes=[(10,2),(11,2)]) is None
            variants=[{**caps,v:2} for v in (10,11)]
        for bounds in variants:
            table={}
            for a,b in combinations(bounds,2):
                def visit(v,seen):
                    if v==b:
                        yield seen.bit_count()-1
                        return
                    for w in graph[v]:
                        if not seen>>w&1:
                            yield from visit(w,seen|(1<<w))
                lengths=tuple(sorted(set(visit(a,1<<a))))
                q=bounds[a]+bounds[b]
                loop_ok=all(any(not((x+t)&(x+t-1)) for x in lengths)
                            for t in range(1,min(bounds[a],bounds[b])+1)
                            if (lengths[0]+t)%2==0)
                if (2*(max(lengths)-2*min(lengths))>=q
                    and (lengths not in need_low or q<=4) and loop_ok):
                    table[(a,b)]=(lengths,q)
            good=[P for k in (5,4) for P in combinations(bounds,k)
                  if all(e in table for e in combinations(P,2))]
            assert good
            chosen=good[0]
            turns.update(table[e] for e in combinations(chosen,2))
            cases.append(dict(color=c,heavy=h,caps=bounds,selected=chosen))
    for (a,p),(b,q) in combinations_with_replacement(sorted(turns),2):
        sums={x+y for x in a for y in b}
        assert any(h-l>=4 and 2*(h-2*l)+8>=p+q for l,h in intervals(sums))
    for a,p in turns:
        assert 2*(max(a)-2*min(a))>=p and max(y-x for x,y in zip(a,a[1:]))<=6
    print('cap cases',len(cases),'selected counts',[len(r['selected']) for r in cases],
          'turn types',len(turns),'seed pairs',len(turns)*(len(turns)+1)//2)
    (HERE/'fano_selection.json').write_text(json.dumps(cases,indent=1)+'\n')
    (HERE/'fano_hub_selection.json').write_text(json.dumps(hub_choices,indent=1)+'\n')
if __name__=='__main__':run()
