"""Find a dyadic cycle in the whole physical support of any zero/unit-syndrome route."""
from pathlib import Path
from collections import Counter
import runpy,sys

here=Path(__file__).resolve().parent
lib=runpy.run_path(str(here/'2026-11-29_overlap_routing.py'))

def cycles(G):
    k=4
    while k<=len(G):
        for s in G:
            xs=[s]
            def path(v,vis):
                if len(xs)==k:
                    if s in G[v] and xs[1]<v:yield tuple(xs)
                    return
                for w in G[v]:
                    if w>s and not vis>>w&1:
                        xs.append(w);yield from path(w,vis|(1<<w));xs.pop()
            yield from path(s,1<<s)
        k*=2

def whole(adj,all_routes=False):
    ctr=Counter();hasfour=any((a&b).bit_count()>=2 for i,a in enumerate(adj) for b in adj[:i])
    if hasfour:return 'square'
    for S,p,omit,K,rings in lib['routes'](adj):
        ph={}
        for x,ne in K.items():
            for y,m in ne.items():
                if x<y:
                    ph.setdefault(x,set()).add(m);ph.setdefault(y,set()).add(m)
                    ph.setdefault(m,set()).update((x,y))
        got=next(cycles(ph),None);ctr[0 if got is None else len(got)]+=1
        if got and not all_routes:return len(got)
    return ctr if all_routes else 0

if __name__=='__main__':
    for loc in sys.argv[1:]:
        path=Path(loc)
        dist=Counter(); bad=[]
        for s in path.read_text().splitlines():
            a=lib['par']['graph6'](s)
            v=whole(a,False);dist[v]+=1
            if v==0:
                bad.append((s,len(a)))
                if len(bad)==3:break
        print(loc,dist,bad,flush=True)
