"""Prove the 12 no-completion claims by direct matching enumeration plus literal cut witnesses.
Uses Python stdlib and the recorded weights. No SAT solver or optimizer is loaded.
"""
from itertools import combinations
from pathlib import Path
import json
from conditioned_core import matchings
from parity_escape import E,chords

HERE=Path(__file__).resolve().parent


def main():
    cases=json.loads((HERE/'parity_escape_result.json').read_text())['survivors']
    cert=json.loads((HERE/'conditioned_match_result.json').read_text())['False'];counts=[]
    assert len(cases)==len(cert)==12
    for state,(status,k,w,cuts) in zip(cases,cert,strict=True):
        assert status=='exhausted' and not w and k==len(cuts)
        ne=12;E0=[]
        for i,(a,b) in enumerate(E):
            fl=int(i in chords and bool(state['voltage']&(1<<chords.index(i))))
            for s in (0,1):
                length=state['weights'][i];p=[2*a+s,*range(ne,ne+length-1),2*b+(s^fl)];ne+=length-1
                E0+=list(zip(p,p[1:]))
        a=[set() for _ in range(ne)]
        for u,v in E0:a[u].add(v);a[v].add(u)
        c={0:0};queue=[0]
        for v in queue:
            for u in a[v]:
                if u not in c:c[u]=c[v]^1;queue.append(u)
                else:assert c[u]!=c[v]
        # T itself has no square. Same-color chord candidates cannot already be T edges.
        possible=[];allowed=[]
        for col in (0,1):
            V=[v for v in range(12,ne) if c[v]==col];assert len(V)==10
            pairs={e:1<<(len(possible)+j) for j,e in enumerate(combinations(V,2))};possible.extend(pairs)
            allowed.append([sum(pairs[e] for e in mm) for mm in matchings(V) if all(not a[u]&a[v] for u,v in mm)])
        conflict={}
        for i,(u,v) in enumerate(possible[:45]):
            conflict[1<<i]=sum(1<<j for j,(t,s) in enumerate(possible[45:],45) if (t in a[u] and s in a[v]) or (s in a[u] and t in a[v]))
        valid_cuts=[]
        for sites in cuts:
            z=set(sites);cutmask=sum(1<<j for j,(u,v) in enumerate(possible) if (u in z)!=(v in z))
            boundary=sum((u in z)!=(v in z) for u,v in E0);valid_cuts.append((cutmask,boundary))
        feasible=0;fixed=0
        for A in allowed[0]:
            tmp=A;bad=0
            while tmp:
                v=tmp&-tmp;bad|=conflict[v];tmp-=v
            for B in allowed[1]:
                if bad&B:continue
                feasible+=1;M=A|B
                if all((M&b).bit_count()<=k for b,k in valid_cuts):fixed+=1
        assert fixed==0;counts.append(feasible)
    print('12 physically simple, triangle/square-free completion families; matching counts',counts)
    print('all',sum(counts),'per-case feasible matchings excluded from maximum cut by 26 literal flip-set certificates')


if __name__=='__main__':main()
