"""Can the observed intervals be traversed by one simple ear change at a time?
A move removes one connected nonempty path from a two-mate circle and inserts
a different path with the same endpoints, increasing physical length by two.
Both initial and terminal circles are simple and use the prescribed two mates.
"""
from itertools import combinations
from collections import defaultdict,Counter
import json
from blocks import HERE
from review.verify_completion import cycles


def main():
    g=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    es=g['T']+g['M'];nt=len(g['T'])
    adj=[[] for _ in range(g['n'])]
    for i,(a,b) in enumerate(es):
        adj[a].append((b,1<<i));adj[b].append((a,1<<i))
    by=defaultdict(lambda:defaultdict(list))
    for m in cycles(adj):
        if (m>>nt).bit_count()==2:by[m>>nt][m.bit_count()].append(m)
    cover={}
    for mate,sizes in by.items():
        starts={}
        pred={}
        best=(-1000,0,0)
        for ell,cs in sorted(sizes.items()):
            for c in cs:
                low=ell
                before=None
                for p in sizes.get(ell-2,()):
                    if starts[p]>=low:continue
                    changed=p&~c
                    # On a simple circle, a nonempty proper edge subset is
                    # one contiguous arc iff it has exactly two odd endpoints.
                    endpoints=0
                    while changed:
                        bit=changed&-changed
                        x,y=es[bit.bit_length()-1]
                        endpoints^=(1<<x)|(1<<y)
                        changed-=bit
                    if endpoints.bit_count()==2:
                        low=starts[p];before=p
                starts[c]=low
                if before is not None:pred[c]=before
                best=max(best,(ell-2*low,ell,c))
        score,ell,c=best
        chain=[c]
        while chain[-1] in pred:chain.append(pred[chain[-1]])
        cover[', '.join(str(i) for i in range(len(g['M'])) if mate>>i&1)]=dict(
             score=score,lower=chain[-1].bit_count(),upper=ell,chain=list(reversed(chain)))
    print('best scores',dict(sorted(Counter(z['score'] for z in cover.values()).items())),
          'factor-two intervals',sum(z['score']>=-2 for z in cover.values()),'of',len(cover))
    (HERE/'ear_changes.json').write_text(json.dumps(cover,indent=1)+'\n')


if __name__=='__main__':main()
