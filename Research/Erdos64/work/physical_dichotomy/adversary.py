"""Can ALL minimum-jump unions around one fixed pair be locally dyadic-free
at once in a genuine optimum completion of the hard crossing substrate?
The T-only linkages for the fixed two mates do not change when the other
monochromatic pairs change. Compute all forbidden co-selections in the
induced vertex sets and enforce them during global completion.
"""
from itertools import combinations
import json
from complete import run
from strip import crossing_witness
from prisms import physical,HERE


def main():
    base=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    row=next(x for x in json.loads((HERE/'jump_obstruction.json').read_text()) if x['mates']==[0,4])
    sets=sorted({x['union_vertices'] for x in row['metrics']})
    T,adj,c,routes=physical(base['shape']['seed']*2)
    forbidden=set()
    groups=[]
    for z in sets:
        V={i for i in range(len(adj)) if z>>i&1}
        H={i:adj[i]&V for i in V}
        sites=sorted(v for v in V if len(adj[v])==2)
        cand=[(a,b) for a,b in combinations(sites,2) if c[a]==c[b] and not adj[a]&adj[b]]
        only=set()
        for e,f in combinations(cand,2):
            if set(e)&set(f):continue
            if crossing_witness(H,e,f):only.add((e,f))
        groups.append(only)
        forbidden.update(only)
    required=[base['M'][0],base['M'][4]]
    result=run(base['shape'],cap=250,required=required,forbidden_together=sorted(forbidden))
    smallest=[]
    for size in range(1,len(sets)+1):
        for choice in combinations(range(len(sets)),size):
            ban=set().union(*(groups[i] for i in choice))
            test=run(base['shape'],seek_global=False,required=required,forbidden_together=sorted(ban))
            if test['status'] in ('local_unsat','local_empty'):smallest.append(choice)
        if smallest:break
    out=dict(required=required,union_vertex_masks=sets,forbidden_pair_selections=len(forbidden),
             smallest_groups=smallest,
             result=result)
    print(len(sets),'distinct unions',len(forbidden),'forbidden simultaneous pairs',
          result['status'],result.get('tested'),'smallest groups',smallest,flush=True)
    (HERE/'jump_adversary.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':main()
