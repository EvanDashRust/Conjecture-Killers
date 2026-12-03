"""Test the signed maximum-cut sufficient condition and return any odd dependency."""
from collections import Counter
from fixed_rotation import cayley,turned
from rotation_search import graphs,HERE
from itertools import permutations,product
import random,json,sys


def obstruction(order,dyadic):
    g=[set(row)for row in order]
    edges={(v,w):0 for v,row in enumerate(g)for w in row if v<w}
    edges={e:i for i,e in enumerate(edges)}
    basis={};cycles=[]
    for c in turned(order,g,dyadic):
        row=sum(1<<edges[tuple(sorted((v,c[i-1])))]for i,v in enumerate(c))
        witness=1<<len(cycles);cycles.append(c)
        while row:
            k=row.bit_length()-1
            if k not in basis:basis[k]=row,witness;break
            old,rep=basis[k];row^=old;witness^=rep
        else:
            if witness.bit_count()%2:
                bad=[cycles[i]for i in range(len(cycles))if witness>>i&1]
                count=Counter(tuple(sorted((v,c[j-1]))) for c in bad for j,v in enumerate(c))
                assert len(bad)%2 and all(z%2==0 for z in count.values())
                return bad
    return None


def hunt(spec,mode):
    g=graphs(spec) if spec.startswith(('K','c8')) else [set(r)for r in cayley(spec)]
    rng=random.Random(44085);dyadic=mode=='dyadic'
    for i in range(30000):
        orders=[rng.sample(sorted(r),5)for r in g]
        bad=obstruction(orders,dyadic)
        if bad:
            out=HERE/f'odd_turn_dependency_{spec.replace(",","_")}_{mode}.json'
            out.write_text(json.dumps(dict(orders=orders,cycles=bad)))
            print('ODD DEPENDENCY',spec,mode,i,'#cycles',len(bad),'lengths',dict(Counter(map(len,bad))),flush=True)
            return
    print('No dependency in sample',spec,mode,flush=True)


if __name__=='__main__':hunt(*sys.argv[1:3])
