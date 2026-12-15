"""Find exact physical length trades for two disjoint straight rail paths.

Indices on each rail run from 0 to n-1 in physical order. Two exterior
tails on each rail are common and are suppressed. An occupied rung toggles
use of the following gap, starting with the exterior left tail used.
"""
from itertools import permutations,combinations_with_replacement


def routes(qorder):
    n=len(qorder)
    porder=list(range(n))
    out=[]
    for mask in range(1<<n):
        if mask.bit_count()%2:
            continue
        nb=[[] for _ in range(2*n+4)]
        def join(i,j):
            nb[i].append(j)
            nb[j].append(i)
        bits=mask
        for i in range(n):
            if mask>>i&1:
                join(i,n+i)
        for o,(order,off) in enumerate([(porder,0),(qorder,n)]):
            left=2*n+2*o
            join(left,off+order[0])
            join(left+1,off+order[-1])
            active=True
            for j,i in enumerate(order[:-1]):
                if mask>>i&1:
                    active=not active
                if active:
                    join(off+i,off+order[j+1])
                    bits|=1<<(n+(n-1)*o+j)
        seen=set()
        for s in (2*n,2*n+2):
            at=s
            prev=-1
            while at not in seen:
                seen.add(at)
                nxt=[v for v in nb[at] if v!=prev]
                if not nxt:
                    break
                prev,at=at,nxt[0]
            if at!=s+1:
                break
        else:
            if all(i in seen or not row for i,row in enumerate(nb)):
                out.append((mask,bits))
    return out


def trades(qorder):
    n=len(qorder)
    rs=routes(qorder)
    packed={m:sum(1<<(2*i) for i in range(3*n-2) if v>>i&1) for m,v in rs}
    pair={}
    for (i,_),(j,_) in combinations_with_replacement(rs,2):
        pair[packed[i]+packed[j]]=(i,j)
    found={}
    for value,ij in pair.items():
        for g in range(n,3*n-2):
            if (value>>(2*g))&3==2:
                src=value-(2<<(2*g))
                if src in pair:
                    found[g]=(ij,pair[src])
    return found


if __name__=="__main__":
    for n in range(4,9):
        found=None
        for q in permutations(range(n)):
            cert=trades(q)
            if cert:
                found=q,cert
                break
        print(n,found,flush=True)
        if found:
            break
