"""Can a connected double cover bypass the odd matching parity of the 12 prism states?
Use all nonzero cotree voltage vectors. Inspect every simple circuit of each
resulting 12-vertex core, with the actual inherited physical weights.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json
from weighted_series import cycles,dyadic

HERE=Path(__file__).resolve().parent
E=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
tree={0,1,3,4,6};chords=sorted(set(range(9))-tree)


def main():
    rings=[tuple(j for j,p in c) for c in cycles(E)];states=[]
    for w in product((1,2,3),repeat=9):
        lengths=[sum(w[i] for i in ring) for ring in rings]
        if any(n%2 or dyadic(n) for n in lengths):continue
        mixed=sum(sum(w[i]==1 for i,e in enumerate(E) if v in e) in (1,2) for v in range(6))
        if w.count(3)<=mixed:states.append(w)
    assert len(states)==12
    surv=[];freq=Counter();seen=0
    for mask in range(1,16):
        F=[(2*u+s,2*v+(s^int(j in chords and (mask>>chords.index(j))&1))) for j,(u,v) in enumerate(E) for s in range(2)]
        circs=[tuple(j//2 for j,p in c) for c in cycles(F)]
        for w in states:
            seen+=1;L={sum(w[i] for i in r) for r in circs};hit=tuple(sorted(n for n in L if dyadic(n)));freq[hit]+=1
            if not hit:surv.append({'voltage':mask,'weights':w,'lengths':sorted(L)})
    print('connected parity escapes',seen,'dyadic length sets',dict(freq),'undecided completions',len(surv))
    (HERE/'parity_escape_result.json').write_text(json.dumps({'tested':seen,'survivors':surv,'hits':{str(k):v for k,v in freq.items()}},indent=1)+'\n')


if __name__=='__main__':main()
