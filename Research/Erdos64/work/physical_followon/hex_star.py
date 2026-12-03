"""Local star of three ring-to-ring connectors at a tight crossing hexagon."""
from itertools import product, permutations, combinations
from collections import Counter
from pathlib import Path
import json

def routes(e,f):
    # Two noncrossing ring segments must connect endpoints of different ears.
    ends=sorted(e+f); lengths=[(ends[(i+1)%4]-ends[i])%6 for i in range(4)]
    return [lengths[i]+lengths[i+2] for i in (0,1)
            if all((ends[k] in e)!=(ends[(k+1)%4] in e) for k in (i,i+2))]

def cases():
    for branches in ((0,2,4),(0,1,3)):
        for mate in permutations(sorted(set(range(6))-set(branches))):
            es=list(zip(branches,mate))
            ds=[min((a-b)%6,(b-a)%6) for a,b in es]
            options=[[(4,6)] if d==1 else [(3,7),(5,)] if d==2 else [(4,6),(2,)]
                     for d in ds]
            for vals in product(*options):
                if vals.count((2,))>1:continue
                sizes=set()
                for i,j in combinations(range(3),2):
                    for r,s,t in product(routes(es[i],es[j]),vals[i],vals[j]):
                        sizes.add(r+s+t)
                yield branches,mate,ds,vals,sizes

if __name__=='__main__':
    rows=[];counts=Counter()
    for b,m,d,v,S in cases():
        good=sorted(S&{4,8,16})
        counts[str(good)]+=1
        if not good:rows.append([b,m,d,v,sorted(S)])
    print(dict(counts),'survivors',len(rows))
    (Path(__file__).parent/'hex_star.json').write_text(json.dumps(rows,indent=1)+'\n')
