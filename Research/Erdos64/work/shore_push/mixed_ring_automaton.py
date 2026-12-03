"""Decide unrestricted multiplicities for any finite catalog of charged pole spectra."""
from collections import deque
from functools import cache
from itertools import product


def subset_digits(A):
    seen={(0,0)}
    for a in A:seen|={(n+1,z+a) for n,z in seen}
    return seen


def decide(catalog):
    C=[tuple(sorted(set(A))) for A in catalog]
    if not C or any(not A or A[0]<1 for A in C):raise ValueError('positive spectra required')
    k=len(C);zero=(0,)*k
    digits=[subset_digits(A) for A in C]
    alphabet=list(product((0,1),repeat=k))

    @cache
    def advance(state,col):
        carry,c,ones=state;R=set()
        options=[[(t,z) for t,z in D if (t+b)%2==x] for D,b,x in zip(digits,carry,col)]
        for choice in product(*options):
            h=c+sum(z for t,z in choice);n=ones+(h&1)
            if n>1:continue
            v=tuple((t+b)//2 for (t,z),b in zip(choice,carry))
            R.add((v,h//2,n))
        return R

    start=frozenset([(zero,0,0)]),0,1
    reached={start:None};queue=deque([start])
    while queue:
        current=queue.popleft();states,n,weight=current
        if n>=3 and not any(v==zero and h.bit_count()+j==1 for v,h,j in states):
            cols=[];s=current
            while reached[s] is not None:
                s,col=reached[s];cols.append(col)
            counts=[sum(b[t]<<i for i,b in enumerate(reversed(cols))) for t in range(k)]
            return counts,len(reached)
        for col in alphabet:
            new=frozenset(s for u in states for s in advance(u,col))
            nxt=new,min(3,n+weight*sum(col)),min(3,2*weight)
            if nxt not in reached:reached[nxt]=current,col;queue.append(nxt)
    return None,len(reached)


if __name__=='__main__':
    import sys
    assert len(sys.argv)>1
    C=[tuple(map(int,v.split(','))) for v in sys.argv[1:]]
    counts,n=decide(C)
    print('states reached',n,'missing-ring counts',counts)
    if counts:
        all_lengths={0}
        for t,A in zip(counts,C):
            for _ in range(t):all_lengths={s+v for s in all_lengths for v in A}
        assert sum(counts)>=3 and not any(z>=4 and not z&(z-1) for z in all_lengths)
        print('independent winding sumset',sorted(all_lengths))
