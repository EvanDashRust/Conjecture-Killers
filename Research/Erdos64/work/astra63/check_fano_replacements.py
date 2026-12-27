"""Exact boundary path containment on the seven local matching obstructions.
The search concerns a replacement preserving individual path lengths.
It does not enumerate possible completions of the exterior.
"""
from itertools import combinations
from check_fano_obstructions import SHAPES,EXPECTED


def bits(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m-=b


def lengths(g,x,y):
    def extend(z,used):
        if z==y:
            yield used.bit_count()-1
            return
        for w in bits(g[z]&~used):
            yield from extend(w,used | (1<<w))
    yield from extend(x,1<<x)


def original(key):
    a,s,t,u,v=key
    b=a+3
    g=[0]*(a+b)
    for i,j in [(u,v)]+[(b+i,x) for i,row in enumerate(SHAPES[a]) for x in row]:
        g[i]|=1<<j
        g[j]|=1<<i
    sites=[i for i,x in enumerate(g) if x.bit_count()+int(i in (s,t))<3]
    assert len(sites)==5 and all(g[i].bit_count()+int(i in (s,t))==2 for i in sites)
    return g,sites


def search(n,k,low,old):
    """The first k sites are the named ports, each with one outer incidence."""
    degrees=[3-(i<k)-(i in low) for i in range(n)]
    steps=[0,0,0,0]
    def visit(g,rem):
        steps[0]+=1
        i=next((i for i,r in enumerate(rem) if r),n)
        if i==n:
            raise AssertionError((k,g,low))
        slots=[j for j in range(i+1,n) if rem[j]]
        for take in combinations(slots,rem[i]):
            # Interchangeable untouched nonports can be given their
            # first incidence in label order within a degree class.
            if any(j-1>i and j-1>=k and not g[j] and not g[j-1]
                   and rem[j]==rem[j-1] and j-1 not in take for j in take):
                continue
            b=g[:]
            d=rem[:]
            for j in take:
                if any(q in (3,7) for q in lengths(b,i,j)):
                    steps[1]+=1
                    break
                b[i]|=1<<j
                b[j]|=1<<i
                d[i]-=1
                d[j]-=1
            else:
                if any(q not in prices for (x,y),prices in old.items()
                       for q in lengths(b,x,y)):
                    steps[2]+=1
                    continue
                visit(b,d)
        if len(slots)<rem[i]:
            steps[3]+=1
    visit([0]*n,degrees)
    return steps


def check(key):
    original_graph,ports=original(key)
    tests=0
    counts=[0]*4
    for k in range(3,6):
        for active in combinations(ports,k):
            old={(x,y):set(lengths(original_graph,active[x],active[y]))
                 for x,y in combinations(range(k),2)}
            for n in range(k,len(original_graph)):
                for debt in range(k-2):
                    if (3*n-k-debt)%2:continue
                    for internal in range(min(debt,n-k)+1):
                        for chosen in combinations(range(k),debt-internal):
                            low=chosen+tuple(range(k,k+internal))
                            cnt=search(n,k,low,old)
                            tests+=1
                            counts=[x+y for x,y in zip(counts,cnt)]
    print(key,tests,counts,flush=True)


if __name__=='__main__':
    assert __debug__
    for key in sorted(EXPECTED):
        check(key)
    print("No smaller individual-path containment replacement")
