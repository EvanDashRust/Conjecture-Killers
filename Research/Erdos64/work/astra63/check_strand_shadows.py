"""Finite coverage check for half_defect_girth.md, Python 3.10+.

Check the eleven pendant masks as an upper certificate, then use two
implementations of the 13-place endpoint calculation. The first keeps
one largest owed count per pair of masks. The second visits every valid
word separately and uses ordinary sets. Run with assertions enabled.
"""
from functools import cache
from itertools import combinations

PENDANTS=(
    (1, 1), (2, 1, 2), (1, 2, 3), (2, 2, 3, 4),
    (1, 3, 4, 5), (2, 2, 3, 4, 5), (2, 1, 4, 5, 6),
    (1, 3, 4, 5, 6), (1, 2, 5, 6, 7), (1, 3, 4, 6, 7, 8),
    (1, 2, 4, 5, 7, 8, 9),
)

def mk(ds):
    return sum(1<<x for x in set(ds))

def show(m):
    return [x-6 for x in range(20) if m&(1<<x)]

@cache
def prohibit(m):
    return mk(a-b for a in [2,6,14] for b in range(a+1) if (m>>b)&1)

SYMS=[(),(0,)]+[row[1:] for row in PENDANTS]
@cache
def choices(i):
    choices=[]
    for ds in SYMS:
        if i<=6:
            use=ds
            cost=2*bool(ds)
        elif ds:
            use=[min(set(ds)&{0,1,3,7})]
            cost=sum(-6<=a+s*i<=13 for a in use for s in [-1,1])
        else:
            use=()
            cost=0
        shadow=mk(6+a+s*i for a in use for s in [-1,1] if -6<=a+s*i<=13)
        choices.append((mk(ds),cost,shadow,ds))
    return choices

def pendant_certificate():
    weights={frozenset(row[1:]):row[0] for row in PENDANTS}
    bad={2,6,14}
    def compatible(a,b):
        return all(x+y not in bad for x in a for y in b)
    assert all(not compatible(a,a) for a in weights)
    for k in range(len(weights)+1):
        for group in combinations(weights,k):
            if not all(compatible(a,b) for a,b in combinations(group,2)):
                continue
            for base in (set(),{0}):
                if any(not compatible(base,a) for a in group):
                    continue
                spots=base.union(*group)
                w=2*len(base)-1+sum(weights[a] for a in group)
                assert w<=2
                shifted=frozenset(i+1 for i in spots if i+1<=14)
                assert w<=weights.get(shifted,0)
    print('pendant certificate valid',len(weights))

def check():
    states={(0,0):(0,())}
    for i in range(1,14):
        out={}
        for (m,s),(prev,word) in states.items():
            for a,c,y,ds in choices(i):
                if a&prohibit(m):
                    continue
                key=((m|a)<<1 & 32767,s|y)
                if prev+c>out.get(key,(-1,))[0]:
                    out[key]=(prev+c,word+(ds,))
        states=out
        print('step',i,len(states),flush=True)
    bad=0
    for (m,s),(c,word) in states.items():
        if c>s.bit_count():
            if bad<10:
                print('miss',word,c,s.bit_count(),show(s))
            bad+=1
    print('unpaid',bad)
    assert not bad

def direct():
    # Precompute only the local distance prohibitions.
    bad={(l,r,k) for l in SYMS for r in SYMS for k in range(1,13)
         if any(x+y+k in (2,6,14) for x in l for y in r)}
    counts=[0]*14
    def visit(word,images,need):
        counts[len(word)]+=1
        if len(word)==13:
            assert len(images)>=need,(word,need,images)
            return
        i=len(word)+1
        for z in SYMS:
            if any((l,z,k) in bad for k,l in enumerate(reversed(word),1)):
                continue
            if i<=6 or not z:
                use=z
            else:
                use=[min(a for a in z if a in (0,1,3,7))]
            copies=[a+s*i for s in (-1,1) for a in use if -6<=a+s*i<=13]
            owed=2*bool(z) if i<=6 else len(copies)
            visit(word+(z,),images.union(copies),need+owed)
    visit((),set(),0)
    print('word counts',counts)
    assert counts[13]==268816
    print('all endpoint words paid')

if __name__=='__main__':
    pendant_certificate()
    check()
    direct()
