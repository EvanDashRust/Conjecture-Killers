"""Independent contact bound using rooted tree distances, without words."""
from itertools import product, combinations
from functools import lru_cache

WEIGHT = (0,4,5,5,4,2)
ALLOWED = {5,9,10,17,18,19,20}

def verify():
    best=0
    witness=None
    visits=0
    def step(contacts,lc,branch=True):
        nonlocal best,witness,visits
        visits+=1
        wt=sum(WEIGHT[h] for t,h in contacts)
        if wt>best:
            best=wt
            witness=contacts
        for pos in range(contacts[-1][0]+1,11):
            for depth in range(1,6):
                choices=[]
                for t,h in contacts:
                    options=[]
                    for common in range(min(h,depth)):
                        ear=h+depth-2*common
                        if ear>=3 and pos-t<=ear and pos-t+ear in ALLOWED:
                            options.append(common)
                    choices.append(options)
                for heights in product(*choices):
                    if any(sorted([heights[a],heights[b],lc[a][b]])[0]!=
                           sorted([heights[a],heights[b],lc[a][b]])[1]
                           for a,b in combinations(range(len(contacts)),2)):continue
                    # Branch count can be omitted if the same bound holds.
                    new=tuple(row+(heights[i],) for i,row in enumerate(lc))+(heights+(depth,),)
                    step(contacts+((pos,depth),),new)
    for d in range(1,6):step(((0,d),),((d,),))
    return best,witness,visits

if __name__=='__main__':print(verify())
