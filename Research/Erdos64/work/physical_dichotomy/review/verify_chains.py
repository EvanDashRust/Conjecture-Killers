"""Verify each positive two-arc chain directly from the physical edge list."""
from itertools import combinations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent


def main():
    g=json.loads((ROOT/'completion_results.json').read_text())[-1]['result']
    rows=json.loads((ROOT/'linkage_chains.json').read_text())
    assert {tuple(r['mates']) for r in rows}==set(combinations(range(10),2)) and len(rows)==45
    edges=g['T']+g['M']
    total=0
    for r in rows:
        lengths=[];last=None
        for m in r['chain']:
            selected=[tuple(e) for i,e in enumerate(edges) if m>>i&1]
            assert m.bit_length()<=len(edges) and m>>len(g['T'])==sum(1<<i for i in r['mates'])
            graph={}
            for a,b in selected:
                graph.setdefault(a,[]).append(b);graph.setdefault(b,[]).append(a)
            assert all(len(v)==2 for v in graph.values())
            todo=[next(iter(graph))];seen=set(todo)
            for v in todo:
                for w in graph[v]:
                    if w not in seen:todo.append(w);seen.add(w)
            assert len(seen)==len(graph)
            lengths.append(len(selected))
            if last is not None:
                cut=set(last)-set(selected)
                ends=set()
                for a,b in cut:ends.symmetric_difference_update((a,b))
                assert len(ends) in (2,4)
                assert lengths[-1]==lengths[-2]+2
                total+=1
            last=selected
        assert lengths[-1]>=2*lengths[0]-4
        assert any(x>=4 and x&(x-1)==0 for x in lengths)
    print('verified',len(rows),'matching pairs and',total,'physical two-step changes')


if __name__=='__main__':
    assert __debug__
    main()
