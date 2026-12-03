"""Independent bounded checks of the inversion-loss and 16-cycle calculations."""

from collections import Counter
from math import gcd
import argparse
import json
from pathlib import Path


def square_free_permutations(n):
    used=set()
    p=[]
    def visit():
        if len(p)==n:
            yield tuple(p)
            return
        for v in range(n):
            if v in used or (p and abs(p[-1]-v)==1):
                continue
            p.append(v)
            used.add(v)
            yield from visit()
            used.remove(v)
            p.pop()
    yield from visit()


def inversion_loss_gcd(p):
    g=0
    for i,a in enumerate(p):
        for j in range(i+1,len(p)):
            if a>p[j]:
                d=j-i+a-p[j]-2
                assert d>0
                g=gcd(g,d)
    return g


def verify_c16(c):
    # Generate each of the 16 actual sites in cyclic order; check edges literally.
    path=([(0,i) for i in range(0,-7,-1)]
          +[(1,i) for i in range(c-6,c-2)]
          +[(0,i) for i in range(2*c-3,2*c)]
          +[(1,i) for i in range(c-1,c+1)])
    assert len(path)==16 and len(set(path))==16
    for (r,x),(s,y) in zip(path,path[1:]+path[:1]):
        if r==s:
            assert abs(x-y)==1
        else:
            t,b=(x,y) if r==0 else (y,x)
            assert b==t+(c if t%2==0 else -c)


def report():
    enumerated={}
    for n in range(2,11):
        counts=Counter(inversion_loss_gcd(p) for p in square_free_permutations(n))
        assert set(counts)<={1,2}
        enumerated[str(n)]={str(k):v for k,v in sorted(counts.items())}
    for c in range(2,257):
        verify_c16(c)
    return {"finite_square_free_permutation_counts_by_loss_gcd":enumerated,
            "literal_alternating_translation_C16_checked_for_c":[2,256]}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",type=Path)
    args=parser.parse_args()
    result=report()
    if args.check:
        assert result==json.loads(args.check.read_text(encoding="utf8"))
        print("Verified all square-free permutations of orders 2 through 10 and "
              "255 explicit alternating-translation 16-cycles.")
    else:
        print(json.dumps(result,indent=2))
