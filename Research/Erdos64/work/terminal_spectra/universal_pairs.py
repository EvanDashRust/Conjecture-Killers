"""Exact physical cycle spectra for every plausible mate pair of the hard substrate."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

def check():
    data=json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    crossing=data['T']; color=data['color']
    adj=[set() for _ in color]
    for a,b in crossing:adj[a].add(b);adj[b].add(a)
    marks=[i for i,A in enumerate(adj) if len(A)==2]
    candidates=[(a,b) for a,b in combinations(marks,2) if color[a]==color[b] and not adj[a]&adj[b]]
    # Length-labeled simple crossing paths. A path can be discarded only when an
    # identical set of vertices already supplies the same endpoints and length.
    paths={}
    for a in marks:
        def visit(v,mask):
            if v>a and v in marks:
                paths.setdefault((a,v),{}).setdefault(mask.bit_count(),set()).add(mask)
            for w in adj[v]:
                if not mask>>w&1:visit(w,mask|(1<<w))
        visit(a,1<<a)
    profiles=Counter(); no32=[];disjoint=0
    for (a,b),(c,d) in combinations(candidates,2):
        if len({a,b,c,d})<4: continue
        disjoint+=1
        found=set()
        for u,v in ((c,d),(d,c)):
            X=paths[tuple(sorted((a,u)))];Y=paths[tuple(sorted((b,v)))]
            for k in (4,8,16,32):
                if k in found:continue
                if any(k-i in Y and any(not x&y for x in masks for y in Y[k-i]) for i,masks in X.items()):
                    found.add(k)
        profiles[tuple(sorted(found))]+=1
        if 32 not in found:no32.append([a,b,c,d])
    result=dict(marks=marks,candidate_count=len(candidates),disjoint=disjoint,
                dyadic_spectra={str(k):v for k,v in sorted(profiles.items())},without32=no32)
    print(len(candidates),disjoint,dict(profiles),'without 32',len(no32))
    (HERE/'universal_pairs.json').write_text(json.dumps(result,indent=1)+'\n')
if __name__=='__main__':check()
