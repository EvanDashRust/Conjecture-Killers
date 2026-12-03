"""All locally dyadic-free crossing states of the ten caps in a ring of hard blocks."""
from collections import Counter
from functools import cache
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'physical_dichotomy'
sys.path.insert(0,str(OLD/'review'))
sys.path.insert(0,str(HERE.parent/'physical_followon'))
from verify_completion import optimal_colorings
from bridge_caps import cycles

def menus(E,c,a,b,n):
    G=[[] for _ in range(n)]
    for i,j in E:
        f=int(not((c>>i^c>>j)&1))
        G[i].append((j,f));G[j].append((i,f))
    lengths=[set() for _ in range(3)]
    def dfs(v,used,m):
        if v==b:
            lengths[m].add(used.bit_count()-1)
            return
        for w,f in G[v]:
            if m+f<=2 and not used>>w&1:dfs(w,used|(1<<w),m+f)
    dfs(a,1<<a,0)
    return [sorted(x) for x in lengths]

def run():
    base=json.loads((OLD/'completion_results.json').read_text())[-1]['result']
    E=[tuple(e) for e in base['T']+base['M']]
    opt,_,cs=optimal_colorings(40,E)
    cols=list(cs);assert opt==10 and len(cols)==1121
    result=[];hist=Counter()
    for i,(a,b) in enumerate(base['M']):
        cap=[e for e in E if e!=(a,b)]
        for c in cols:
            T=[(u,v) for u,v in cap if (c>>u^c>>v)&1]
            if cycles(40,T):continue
            diff=(c>>a^c>>b)&1
            hist[diff]+=1
            result.append(dict(deleted=i,edge=[a,b],color=c,opposite=diff,
                               lengths=menus(cap,c,a,b,40)))
    print(dict(hist))
    for d in (0,1):
        for k in range(3):
            sets=[set(r['lengths'][k]) for r in result if r['opposite']==d]
            if sets:print('common',d,k,sorted(set.intersection(*sets)))
    (HERE/'hard_cap_menus.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
if __name__=='__main__':run()
