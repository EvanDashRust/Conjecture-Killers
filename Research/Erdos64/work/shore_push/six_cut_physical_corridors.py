"""Physical six-cut corridors. A nonbranching continuation attaches a four-port."""
from collections import Counter
from itertools import combinations
import sys
from exceptional_open_transition import read, attachments
from width_five_exact_parts import isomorphic
from width_five_physical_banks import representatives


def run(path,limit,max_order):
    bank=[g for g in read(path) if len(g[2])==6]
    assert len(bank)==25
    all_by_order={}
    for g in bank: all_by_order.setdefault(g[0],[]).append(g)
    width4=[g for g in representatives() if len(g[2])==4]
    for n in range(1,max_order+1):
        layer=all_by_order.get(n,[])
        count=Counter()
        for a in layer:
            for b in width4:
                for g in attachments(a,b,2,limit):
                    dest=all_by_order.setdefault(g[0],[])
                    if not any(isomorphic(g,h) for h in dest):
                        dest.append(g); count[g[0]]+=1
        if layer: print('order',n,'actual distinct six-shores',len(layer),'new',dict(count),flush=True)
    beyond=sum(len(gs) for m,gs in all_by_order.items() if m>max_order)
    print('remaining above window',beyond,'total exact types',sum(map(len,all_by_order.values())),flush=True)
    return all_by_order

if __name__=='__main__':
    run(sys.argv[1],16,int(sys.argv[2]))

