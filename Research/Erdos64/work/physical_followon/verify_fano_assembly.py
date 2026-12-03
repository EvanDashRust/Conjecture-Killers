"""Check selected physical path menus by adding a temporary terminal edge and taking its circuits."""
from functools import cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json

from verify_heawood_weights import graph_data,cycle_space
from verify_heawood_matching import make_patch


def has_dyadic(menu,t):
    return any(n>=4 and not n&(n-1) for n in (a+t for a in menu))


def seed(a,b,lower):
    sums = {x+y for x in a for y in b}
    for l in sums:
        h = l
        while h+2 in sums:
            h+=2
        if h-l>=4 and 2*(h-2*l)>=lower:
            return True
    return False


def main():
    home = Path(__file__).parent
    def load(name):
        return json.loads((home/name).read_text())
    kernel,_ = graph_data((0,1))
    @cache
    def menu(color,heavy,a,b):
        colors,edges = make_patch(12,kernel,color,heavy)
        last = 1<<len(edges)
        assert (a,b) not in edges and (b,a) not in edges
        return tuple(sorted({c.bit_count()-1 for c in cycle_space(len(colors),edges+[(a,b)])
                             if c&last}))
    incoming = {(r['color'],r['heavy']):{int(v):w for v,w in r['caps'].items()}
                for r in load("fano_fringe.json")}
    for name,hub in (("fano_selection.json",False),("fano_hub_selection.json",True)):
        selections=load(name)
        turns=set()
        covered=set()
        for rec in selections:
            c,h = rec['color'],rec['heavy']
            P=rec['selected']
            assert len(P)==len(set(P)) and len(P)>=4
            cap=incoming[c,h].copy()
            if not hub:
                variant={int(v):w for v,w in rec['caps'].items()}
                if (c,h)==(4064,1153):
                    adjusted=[v for v in cap if variant[v]!=cap[v]]
                    assert len(adjusted)==1 and adjusted[0] in (10,11) and variant[adjusted[0]]==2
                    covered.add((c,h,adjusted[0]))
                else:
                    assert variant==cap
                    covered.add((c,h,0))
                cap=variant
            else:
                covered.add((c,h,0))
            for a,b in combinations(P,2):
                A=menu(c,h,a,b)
                assert all((x-A[0])%2==0 for x in A) and all(y-x<=6 for x,y in zip(A,A[1:]))
                opts=(1,2) if hub else range(1,min(cap[a],cap[b])+1)
                assert all(has_dyadic(A,t) for t in opts if (A[0]+t)%2==0)
                q=4 if hub else cap[a]+cap[b]
                assert 2*(max(A)-2*min(A))>=q
                turns.add((A,q))
        expect={(c,h,0) for c,h in incoming}
        if not hub:
            expect.remove((4064,1153,0))
            expect.update(((4064,1153,10),(4064,1153,11)))
        assert covered==expect
        for (a,p),(b,q) in combinations_with_replacement(turns,2):
            assert seed(a,b,p+q-8)
        print(name,len(selections),"cap cases;",len(turns),"turn types;",
              len(turns)*(len(turns)+1)//2,"seed pairs")


if __name__=="__main__":
    main()
