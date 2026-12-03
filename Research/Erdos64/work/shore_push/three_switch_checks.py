"""Check the fixed 18-site input for the all-orders three-switch argument."""

from collections import Counter, defaultdict
from itertools import permutations
from nine_square_voltage import model, transpose


def label(i,mask):
    return (1,5,4)[i//3]^(3*((mask>>i)&1))


def mask_of_missing(triple):
    for m in range(1,8):
        x=0
        for i in range(3):
            if m>>i&1: x^=triple[i]
        if x==0:return None
    return next(m for m in range(1,8) if
                (triple[0] if m&1 else 0)^(triple[1] if m&2 else 0)^(triple[2] if m&4 else 0)==3)


def base_checks():
    square=((0,2,1),(1,0,2),(1,2,0),(2,1,0))
    mat=model(3,square)
    types={(label(i,153),label(j,202)) for i,r in enumerate(mat) for j in range(9) if r>>j&1}
    assert len(types)==24
    masks={}
    for edges in permutations(sorted(types),3):
        m=tuple(mask_of_missing(t) for t in zip(*edges))
        if None not in m:masks[m]=edges
    expected={(i,j) for i in (3,5,6,7) for j in (3,5,6,7)}
    assert set(masks)==expected
    for a,mask in [(mat,202),(transpose(mat),153)]:
        lines=defaultdict(list)
        for r in a:
            cols=[j for j in range(9) if r>>j&1]
            lines[tuple(sorted(label(j,mask) for j in cols))].append(cols)
        assert len(lines)==3
        for support in lines.values():
            degree=Counter(v for col in support for v in col)
            assert sorted(degree.values())==[1,1,2,2,3]
            counts=sorted((sum(degree[v]==1 for v in col),sum(degree[v]==2 for v in col)) for col in support)
            assert counts==[(0,2),(1,1),(1,1)]
    print('All 16 independent type pairs realized; all six line-support certificates verified.')


if __name__=='__main__':base_checks()
