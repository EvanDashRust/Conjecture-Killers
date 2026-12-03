"""Try non-periodic chord-pair suppression in the Foster sextet graph."""
from f6_bases import save
from f6_mark import HERE, read_g6, short_cycles, search
from collections import Counter
import random,json,sys

def make(pairs,seed):
    a=read_g6(HERE/'n620_k3_g15.g6')
    match=lambda u: next(v for v in a[u] if (v-u)%620 not in (1,619))
    chords=[(u,match(u)) for u in range(620) if u<match(u)]
    rng=random.Random(seed);rng.shuffle(chords);removed=set();seen=set()
    for u,v in chords:
        if u in seen or v in seen:continue
        removed.update((u,v));queue={u,v}
        for depth in range(3):queue|={t for w in queue for t in a[w]}
        seen.update(queue)
        if len(removed)==2*pairs:break
    if len(removed)<2*pairs:return
    n=620-len(removed);remaining=[u for u in range(620) if u not in removed];name={v:i for i,v in enumerate(remaining)}
    new=[sorted([(i-1)%n,(i+1)%n,name[match(v)]]) for i,v in enumerate(remaining)]
    cs=short_cycles(new);print('try',seed,n,Counter(map(len,cs)),flush=True)
    if any(len(c)<11 for c in cs):return
    try:mark=search(new,cs,seed,15000)
    except ValueError as e:print(e);return
    f=f'n{n}_trim_{seed}.g6';save(f,n,[(i,j) for i,row in enumerate(new) for j in row])
    (HERE/f'f6_trim_{n}_{seed}.json').write_text(json.dumps(dict(base=f,indices=mark,order=15*n,removed=sorted(removed),seed=seed),indent=2)+'\n')
    print('WIN',seed,n,n*15,flush=True)

if __name__=='__main__':make(int(sys.argv[1]),int(sys.argv[2]))
