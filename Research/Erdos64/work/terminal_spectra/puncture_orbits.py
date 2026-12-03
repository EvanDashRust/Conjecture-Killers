"""Point-line duality and GL(3,2) on projected puncture multisets."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from functools import cache


@cache
def actions():
    result=[]
    for a,b,c in permutations(range(1,8),3):
        if a^b==c:
            continue
        points=[((a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0)) for i in range(8)]
        lines=[]
        for n in range(1,8):
            image={points[p] for p in range(1,8) if (p&n).bit_count()%2==0}
            lines.append(next(x+7 for x in range(1,8)
                              if {p for p in range(1,8) if (p&x).bit_count()%2==0}==image))
        f=points+lines
        result.extend((f,[0]+[i+7 if i<=7 else i-7 for i in f[1:]]))
    return result


def representatives(k=3):
    return sorted({min(tuple(sorted(f[i] for i in d)) for f in actions())
                   for d in combinations_with_replacement(range(1,15),k)})


def rect_visits(data):
    counts={}
    for a,b,path in data['configurations']:
        multiplicity=Counter({v:2 for v in data['cycles'][a]+data['cycles'][b]})
        for v in path:
            multiplicity[v]=4
        assert sum(multiplicity.values())==32
        counts.setdefault((a,b),[]).append(multiplicity)
    return counts


if __name__=='__main__':
    from heawood_rectangles import configurations
    rect=rect_visits(configurations())
    for D in representatives():
        seen=[min(sum(m[v] for v in D) for m in opts) for opts in rect.values()]
        print(D,[sum(x<d for x in seen) for d in (4,5,6,7,8,9,10,11,12,13)])
