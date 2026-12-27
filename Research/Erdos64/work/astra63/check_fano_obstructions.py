"""Binary projective line, matching and small obstruction checks."""
from itertools import combinations,permutations,product
from collections import Counter

SHAPES={
    2:((0,1,2),(0,3,4)),
    3:((0,1,3),(1,2,4),(0,2,5)),
    4:((1,2,3),(0,1,4),(0,2,5),(0,3,6)),
}
EXPECTED={
    (2,1,3,2,4),
    (3,0,3,4,5),(3,0,4,3,5),(3,3,4,1,5),
    (4,1,4,5,6),(4,1,5,4,6),(4,4,5,1,6),
}


def normalize(lines):
    # The seven possible nonzero labels are 1 through 7.
    points=sorted(set().union(*lines))
    goal=set(SHAPES[len(lines)])
    for perm in permutations(range(len(points))):
        rename=dict(zip(points,perm))
        if {tuple(sorted(rename[i] for i in row)) for row in lines}==goal:
            yield rename


def octagon(rows):
    for a,b,c,d in permutations(rows,4):
        pts=[a&b,b&c,c&d,d&a]
        if all(len(p)==1 for p in pts) and len(set().union(*pts))==4:
            return True
    return False


def verify():
    L=[frozenset((x,y,x^y)) for x in range(1,8) for y in range(x+1,8) if y<x^y]
    assert len(L)==7 and all(len(x&y)==1 for x,y in combinations(L,2))
    counts=Counter()
    sizes=Counter()
    for k in range(2,5):
        for rows in combinations(L,k):
            if octagon(rows):
                continue
            B=set().union(*rows)
            if len(B)>k+3:continue
            assert len(B)==k+3
            sizes[k]+=1
            maps=list(normalize(rows))
            assert maps
            for s,t in combinations(sorted(B),2):
                for u,v in combinations(sorted(B-{s,t}),2):
                    X={s,t,u,v}
                    if any(sum(x in row for row in rows)>2 for x in X):continue
                    if any({u,v}<=row for row in rows):continue
                    if any({s,t}<=row and row&{u,v} for row in rows):continue
                    if any(X<=set().union(*sub) and len(set().union(*sub))==r+3
                           for r in range(2,k) for sub in combinations(rows,r)):
                        continue
                    keys={(k,*sorted((f[s],f[t])),*sorted((f[u],f[v]))) for f in maps}
                    assert len(keys&EXPECTED)==1
                    counts[next(iter(keys&EXPECTED))]+=1
                    # Explicit test of all assignments of residual neighbors.
                    choices=[row-X for row in rows]
                    assert not any(len(set(used))==k for used in product(*choices))
                    assert all(len(row)>=1 for row in choices)
                    # A pentagon u - i - w - j - v - u on distinct sites.
                    assert any(u in x and v in y and len((x&y)-{u,v})==1
                               for x,y in permutations(rows,2))
                    # Regard the lines as actual branch vertices.
                    # Exactly five other contacts remain, at distinct labels.
                    spare=[3-int(x in X)-sum(x in row for row in rows) for x in B]
                    assert set(spare)<={0,1} and sum(spare)==5
    assert set(counts)==EXPECTED
    print("Eligible labelled line families",sorted(sizes.items()))
    for key in sorted(counts):
        print(key,"labelled tests",counts[key])
    print("All seven shapes verified")


if __name__=="__main__":
    verify()
