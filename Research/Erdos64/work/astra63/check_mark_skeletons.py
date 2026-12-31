"""Check the rooted obstruction on suppressed skeletons of order two and three.

Enumerate actual subdivisions in the finite range proved in the companion
note. Send them to the standalone C checker built with -DLARGE. This file
does not invoke geng. Graph6 permits one byte for orders up to 62.
"""

from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from pathlib import Path
import subprocess
import sys

powers = {2,4,8,16,32,64}


def families(k):
    lengths=list(range(1,18))
    if k==2:
        for triple in combinations_with_replacement(lengths,3):
            if sum(triple)>23:
                continue
            if all(x+y not in powers for x,y in combinations(triple,2)):
                yield (triple,)
        return
    pairs=[x for x in combinations_with_replacement(lengths,2) if sum(x) not in powers]
    for count in (2,3):
        for double in combinations_with_replacement(pairs,count):
            extra = [()] if count==3 else [(x,) for x in lengths]
            for single in extra:
                groups=double if not single else double+(single,)
                edges=sum(len(g) for g in groups)
                order=3+sum(z-1 for g in groups for z in g)
                if order>4*edges+12:
                    continue
                if not any(sum(opts) in powers for opts in product(*groups)):
                    yield groups


def record(k,groups):
    ends=[(0,1)] if k==2 else [(0,1),(1,2),(0,2)]
    order=k
    edges=set()
    for (x,y),group in zip(ends,groups,strict=True):
        for length in group:
            row=[x]+list(range(order,order+length-1))+[y]
            order+=length-1
            for a,b in zip(row,row[1:]):
                pair=frozenset((a,b))
                assert len(pair)==2 and pair not in edges
                edges.add(pair)
    assert order<=36
    assert sum(sum(i in e for e in edges)>=3 for i in range(order))==k
    letters=bytearray([order+63])
    state=0
    size=0
    for x in range(1,order):
        for y in range(x):
            state=2*state+int(frozenset((x,y)) in edges)
            size+=1
            if size==6:
                letters.append(63+state)
                state=size=0
    if size:letters.append(63+(state<<(6-size)))
    letters.append(10)
    return order,bytes(letters)


def run(command):
    for k in (2,3):
        counts=Counter()
        data=bytearray()
        for groups in families(k):
            n,r=record(k,groups)
            counts[n]+=1
            data.extend(r)
        print("high sites",k,"counts by block order",dict(sorted(counts.items())),flush=True)
        result=subprocess.run([command],input=bytes(data),capture_output=True)
        print(result.stdout.decode().strip(),end="")
        print(result.stderr.decode().strip(),flush=True)
        assert result.returncode==0
        assert f"blocks {sum(counts.values())} rooted tests {2*sum(k*v for k,v in counts.items())}" in result.stderr.decode()


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())
