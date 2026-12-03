"""Complete two internally obstructing degree-four blocks by a perfect matching."""
from fixed_rotation import solve,HERE
from itertools import permutations
import json,random,sys

def run(mode,limit):
    base=json.loads((HERE/'rotation_n8_0_all.json').read_text())
    n=len(base);rng=random.Random(2064)
    perms=list(permutations(range(n)));rng.shuffle(perms);perms.insert(0,tuple(range(n)))
    top=0
    for i,p in enumerate(perms[:limit]):
        left=[[w if w>=0 else n+p[v] for w in r]for v,r in enumerate(base)]
        right=[[n+w if w>=0 else p.index(v) for w in r]for v,r in enumerate(base)]
        order=left+right
        res,k,h,clauses=solve(order,mode=='dyadic');top=max(top,k)
        if res!='clean':
            print('candidate',res,p,i,k,flush=True)
            (HERE/f'rotation_doubleK44_{mode}_{i}.json').write_text(json.dumps(order))
            return
        if i%100==0:print(i,'worst',top,flush=True)
    print('tested',limit,'all clean; worst',top,flush=True)

if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]))
