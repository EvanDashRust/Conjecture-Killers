"""Disjoint path-sum test for two external ears at four distinct hard-block ports."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent

def check():
    d=json.loads((HERE.parent/'physical_dichotomy'/'completion_results.json').read_text())[-1]['result']
    E=d['T'];col=d['color'];N=len(col)
    G=[set() for _ in col]
    for a,b in E:G[a].add(b);G[b].add(a)
    marks=[i for i in range(N) if len(G[i])==2]
    P={}
    for a in marks:
        def visit(v,m):
            if v>a and v in marks:P.setdefault((a,v),{}).setdefault(m.bit_count()-1,set()).add(m)
            for w in G[v]:
                if not m>>w&1:visit(w,m|(1<<w))
        visit(a,1<<a)
    failures=Counter();raw=Counter();covered=Counter()
    worst={}
    for a,b,c,d in combinations(marks,4):
        pairs=[(a,b,c,d),(a,c,b,d),(a,d,b,c)]
        anysum=[]
        for i,j,k,l in pairs:
            X,Y=P[i,j],P[k,l];ss=set()
            for u,A in X.items():
                for v,B in Y.items():
                    if u+v not in ss and any(not x&y for x in A for y in B):ss.add(u+v)
            anysum.append(ss)
        for z,(i,j,k,l) in enumerate(pairs):
            live=anysum[(z+1)%3]|anysum[(z+2)%3]
            parity=(col[i]^col[j]^col[k]^col[l])
            lens=tuple(sorted(live))
            raw[lens]+=1
            for charge in range(2,65):
                if charge%2!=parity:continue
                if min(lens)+charge<4:continue
                if any(not((L+charge)&(L+charge-1)) for L in lens):covered[charge]+=1
                else:
                    failures[charge]+=1
                    if charge not in worst:worst[charge]=dict(ears=[i,j,k,l],lengths=lens)
    rows={k:[covered[k],failures[k]] for k in range(2,65)}
    print('universal charges',[k for k,(yes,no) in rows.items() if yes and not no],flush=True)
    print('small',list(rows.items())[:10])
    (HERE/'port_ears.json').write_text(json.dumps(dict(counts=rows,witnesses=worst,
                    spectra=[dict(paths=k,multiplicity=v) for k,v in sorted(raw.items())]),separators=(',',':'))+'\n')
if __name__=='__main__':check()
