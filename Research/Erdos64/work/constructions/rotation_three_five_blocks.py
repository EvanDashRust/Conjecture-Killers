"""Complete locally obstructing K3,5 blocks by 2-factors on their degree-3 ports."""
import json,random,sys
from itertools import combinations,permutations
from collections import Counter
from fixed_rotation import solve, HERE


def generate_bad(rng):
    orders=list(permutations(range(5)))
    choices=[p for p in orders if p[0]==0 and p[1]<p[-1]]
    allpairs=list(combinations(range(3),2))
    def consecutive(row,a,b):
        return (row.index(a)-row.index(b))%5 in (1,4)
    for k in range(10000):
        # Equal central port rotations make the local obstruction more likely.
        hubs=[rng.choice(choices)for i in range(3)]
        if rng.randrange(3)==0:hubs[1]=hubs[0]
        if rng.randrange(3)==0:hubs[2]=hubs[0]
        leaves=[rng.choice(choices)for i in range(5)]
        bad=set()
        for i,j in combinations(range(5),2):
            if any(consecutive(hubs[a],i,j)and consecutive(hubs[b],i,j)and
                   consecutive(leaves[i],a,b)and consecutive(leaves[j],a,b) for a,b in allpairs):
                bad.add((i,j))
        if all(any(p in bad for p in combinations(triple,2))for triple in combinations(range(5),3)):
            return hubs,leaves
    raise RuntimeError('no local obstruction sampled')


def partitions(n,low=3):
    if n==0:yield ()
    for a in range(low,n+1):
        for p in partitions(n-a,a):yield (a,)+p


def trial(blocks,trials):
    rng=random.Random(6653+blocks)
    bank=[generate_bad(rng)for _ in range(60)]
    parts=list(partitions(5*blocks));hard=Counter();samples=Counter()
    for i in range(trials):
        layout=rng.choice(parts);active=list(range(5*blocks));rng.shuffle(active)
        ext={};start=0
        for k in layout:
            row=active[start:start+k];start+=k
            for j,v in enumerate(row):
                ext[v]=(row[(j-1)%k],row[(j+1)%k])
        def leaf_id(v):
            return 8*(v//5)+3+v%5
        rotation=[]
        for a in range(blocks):
            hubs,leaves=rng.choice(bank);offset=8*a
            for row in hubs:rotation.append([offset+3+p for p in row])
            for j,row in enumerate(leaves):
                neighbors=[offset,offset+1,offset+2,*map(leaf_id,ext[5*a+j])]
                rotation.append([neighbors[p]for p in row])
        res,k,h,_=solve(rotation,False)
        samples[layout]+=1;hard[layout]=max(hard[layout],k)
        if res!='clean':
            (HERE/f'rotation_35blocks_{blocks}_{i}.json').write_text(json.dumps(rotation))
            print('candidate',i,res,k,layout,flush=True);return
        if i%100==0:print(i,'worst',max(hard.values()),flush=True)
    print('tested',trials,'all clean',[(p,n,hard[p]) for p,n in sorted(samples.items())],flush=True)


if __name__=='__main__':trial(int(sys.argv[1]),int(sys.argv[2]))
