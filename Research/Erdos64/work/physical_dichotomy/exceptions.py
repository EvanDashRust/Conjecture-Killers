"""Every cut of the two Bondy--Locke equality graphs, in the standard
generalized Petersen representations GP(5,2) and GP(10,2). Standard library."""
import json
from collections import Counter
from blocks import HERE, cut_table, cycles_paths, dyadic


def run(k):
    es=sorted({tuple(sorted(e)) for i in range(k) for e in
               [(i,(i+1)%k),(i,i+k),(k+i,k+(i+2)%k)]})
    cs=[e for e in cycles_paths(2*k,es) if dyadic(e.bit_count())]
    opt=len(es)//5
    hist=Counter()
    number=0
    for m,c in cut_table(2*k,es):
        assert m.bit_count()>=opt
        if m.bit_count()==opt:
            number+=1
            hist[min((m & z).bit_count() for z in cs)]+=1
    print(k,opt,number,dict(hist))
    return dict(graph=f'GP({k},2)',cost=opt,cuts_mod_complement=number,minimum_dyadic_hits=hist)


if __name__=='__main__':
    (HERE/'exceptions.json').write_text(json.dumps([run(5),run(10)],indent=1)+'\n')
