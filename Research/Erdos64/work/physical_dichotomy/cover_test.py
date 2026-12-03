"""Can a binary lift of the genuine hard cut kill every two-hit dyadic?
Each base simple circuit must have odd monodromy or a same-length circuit
with exactly its original number of matching edges survives in the lift.
Extract a directly checkable odd XOR dependency if the linear system fails.
"""
import json
from pathlib import Path
from blocks import HERE,dyadic
from review.verify_completion import cycles,ordered_witness


def eliminate(rows):
    pivots={}
    for i,x in enumerate(rows):
        v=x
        selected=1<<i
        while v:
            j=v.bit_length()-1
            if j not in pivots:
                pivots[j]=(v,selected)
                break
            p,s=pivots[j]
            v^=p
            selected^=s
        if not v and selected.bit_count()%2:
            return None,[k for k in range(i+1) if selected>>k&1]
    voltage=0
    for j,(v,q) in sorted(pivots.items()):
        if ((v&voltage).bit_count()+q.bit_count())%2:
            voltage|=1<<j
    assert all((x&voltage).bit_count()%2 for x in rows)
    return voltage,[]


def main():
    data=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    es=data['T']+data['M']
    monomask=((1<<len(data['M']))-1)<<len(data['T'])
    adj=[[] for _ in range(data['n'])]
    for j,(u,v) in enumerate(es):
        adj[u].append((v,1<<j))
        adj[v].append((u,1<<j))
    circles=sorted((m for m in cycles(adj) if dyadic(m.bit_count()) and (m&monomask).bit_count()==2),
                   key=lambda x:(x.bit_count(),x))
    out=[]
    for k in (8,16,32):
        rows=[c for c in circles if c.bit_count()<=k]
        voltage,rel=eliminate(rows)
        # Look for the simplest possible odd certificate, a triple with empty XOR.
        lookup={c:i for i,c in enumerate(rows)}
        triple=next(([i,j,lookup[a^b]] for i,a in enumerate(rows[:256])
                     for j,b in enumerate(rows[:i]) if a^b in lookup),[])
        if triple:rel=triple
        example=[ordered_witness(rows[i],es) for i in rel]
        out.append(dict(through=k,qualifying=len(rows),voltage=voltage,odd_dependency=example))
        print(k,len(rows),'voltage',voltage,'relation lengths',[len(x) for x in example],flush=True)
    (HERE/'cover_obstruction.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    main()
