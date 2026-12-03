"""Audit small-cycle components, their port spectra and double connections."""
from pathlib import Path
import json
from itertools import combinations,product
from pole_covers import graph6,bits
from quotient_network import path_list
from rung_paths import findcycle


def run():
    home=Path(__file__).parent
    d=json.loads((home/'odd_35_8.json').read_text());assert d['status']=='exhausted'
    gs={k:[set(bits(x)) for x in graph6(k)] for k in d['examples']}
    spec={}
    forbidden={3,4,5,8,16,32}
    for k,g in gs.items():
        U=[i for i,r in enumerate(g) if len(r)==2];gm=graph6(k)
        spec[k]={p:set(map(len,path_list(gm,set(range(len(g))),*p))) for p in combinations(U,2)}
    def choices(s):
        return [(k,p) for k,D in spec.items() for p,y in D.items() if not any(x+u in forbidden for x in s for u in y)]
    med='G@PLSg';A=(0,1);B=(2,3);out=[];hist={}
    for (left,pp),(right,rr) in product(choices(spec[med][A]),choices(spec[med][B])):
        for p,r in product((pp,pp[::-1]),(rr,rr[::-1])):
            h=[s.copy() for s in gs[med]]
            for code,anchors,targets in ((left,A,p),(right,B,r)):
                off=len(h);h.extend([{v+off for v in s} for s in gs[code]])
                for i,j in zip(anchors,targets):h[i].add(j+off);h[j+off].add(i)
            hm=[sum(1<<v for v in s) for s in h]
            win=next((L for L in (4,8,16,32) if L<=len(h) and findcycle(hm,L)),0)
            hist[win]=hist.get(win,0)+1
            if not win:out.append([left,p,right,r])
    return dict(templates=list(gs),three_block_classes=hist,survivors=out)


if __name__=='__main__':
    d=run();Path(__file__).with_suffix('.json').write_text(json.dumps(d));print(d['three_block_classes'])
