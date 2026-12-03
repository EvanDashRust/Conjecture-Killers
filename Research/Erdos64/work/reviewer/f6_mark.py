"""Generate and verify short-cycle turn constraints for H15 replacement."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import argparse, gzip, json, random

HERE = Path(__file__).resolve().parent

def read_g6(path):
    raw = path.read_bytes().strip().removeprefix(b'>>graph6<<')
    nums = [b-63 for b in raw]
    if nums[0] == 63:
        n = (nums[1]<<12) + (nums[2]<<6) + nums[3]
        body = nums[4:]
    else:
        n, body = nums[0], nums[1:]
    adj = [[] for _ in range(n)]
    k = 0
    for j in range(n):
        for i in range(j):
            if (body[k//6] >> (5-k%6)) & 1:
                adj[i].append(j); adj[j].append(i)
            k += 1
    return adj

def short_cycles(adj, radius=8, roots=None):
    """Join two internally disjoint paths from minimum vertex to opposite vertex."""
    cycles = set()
    for v in (range(len(adj)) if roots is None else roots):
        seen = defaultdict(list)
        def grow(path):
            if len(path) > 1:
                seen[path[-1]].append(path)
            if len(path) <= radius:
                for w in adj[path[-1]]:
                    if w > v and w not in path:
                        grow(path+(w,))
        grow((v,))
        for returns in seen.values():
            for a,b in combinations(returns,2):
                if abs(len(a)-len(b))>1 or a[1] == b[1] or set(a[1:-1]).intersection(b[1:-1]):
                    continue
                if a[1] > b[1]:
                    a,b = b,a
                cycle = a+b[-2:0:-1]
                if len(cycle)>=3:
                    cycles.add(cycle)
    return sorted(cycles,key=lambda c:(len(c),c))

def omitted(adj,cycle):
    return [next(k for k,w in enumerate(adj[v]) if w not in (cycle[i-1],cycle[(i+1)%len(cycle)]))
            for i,v in enumerate(cycle)]

def search(adj,cycles,seed,limit):
    rng = random.Random(seed)
    clauses = [list(zip(c,omitted(adj,c))) for c in cycles]
    targets = [(64-4*len(c))//2+1 for c in cycles]
    incidence = [[] for _ in adj]
    for i,clause in enumerate(clauses):
        for v,a in clause:
            incidence[v].append((i,a))
    best = float('inf')
    choice = [rng.randrange(3) for _ in adj]
    hits = [sum(choice[v]==a for v,a in clause) for clause in clauses]
    bad = {i for i,h in enumerate(hits) if h<targets[i]}
    for it in range(limit+1):
        if len(bad)<best:
            best=len(bad)
            if best<5 or it==0: print('step',it,'bad',best,flush=True)
        if not bad: return choice
        c=rng.choice(sorted(bad))
        options=[]
        for v,a in clauses[c]:
            if choice[v]==a:continue
            old=choice[v]
            def gain(j,b):
                if b==a and hits[j]<targets[j]:return 1
                if b==old and hits[j]<=targets[j]:return -1
                return 0
            score=sum(gain(j,b) for j,b in incidence[v])
            options.append((score,rng.random(),v,a))
        _,_,v,a=(rng.choice(options) if rng.random()<0.12 else max(options))
        for j,b in incidence[v]:
            hits[j] += (b==a) - (b==choice[v])
            if hits[j]<targets[j]:bad.add(j)
            else:bad.discard(j)
        choice[v]=a
    raise ValueError(f'gave up, best {best}')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('base');ap.add_argument('--seed',type=int,default=12);ap.add_argument('--limit',type=int,default=500000)
    args=ap.parse_args()
    adj=read_g6(HERE/args.base)
    assert all(len(set(a))==3 for a in adj)
    cyc=short_cycles(adj);print('cycles',Counter(map(len,cyc)),flush=True)
    choice=search(adj,cyc,args.seed,args.limit)
    hist=Counter((len(c),sum(choice[v]==a for v,a in zip(c,omitted(adj,c)))) for c in cyc)
    assert all(4*s+2*k>64 for s,k in hist)
    rec=dict(base=args.base,order=15*len(adj),indices=choice,counts=[[s,k,a] for (s,k),a in sorted(hist.items())])
    (HERE/f'f6_{len(adj)}.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('certificate',rec['order'],rec['counts'],flush=True)

if __name__=='__main__':main()
