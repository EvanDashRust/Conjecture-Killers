"""Integer controls for the side inequalities and the finite stopping forest."""
from random import Random

rng=Random(56637)
low=0
rigid=0
for B in range(1,33):
    for outside in range(1,60):
        for f in range(1,60):
            # Sum n <= B(outside + f + sum r), 2B sum r <= sum n.
            # Tightly maximize n under these two inequalities.
            n=2*B*(outside+f)
            if n>=4*B*f:
                assert n<=4*B*outside
                low+=1
    for n in range(6*B,128*B):
        r=(n-3*B+2*B-1)//(2*B)
        assert B*(3+2*r)>=n and 4*B*r>=n
        rigid+=1

def example():
    roots=rng.randint(1,25)
    parent=[None]*roots
    children=[]
    degree=[]
    for _ in range(rng.randint(0,120)):
        j=len(children)
        r=rng.randint(2,14)
        children.append(tuple(range(len(parent), len(parent)+r)))
        degree.append(r)
        parent.extend([j]*r)
    leaves=set(range(len(children),len(parent)))
    assert len(leaves)==roots+sum(r-1 for r in degree)
    assert 2*(len(leaves)-roots)>=sum(degree)
    for j in leaves:
        while parent[j] is not None:
            j=parent[j]
            assert j not in leaves
    return len(leaves)

print("Side and rigid inequalities",low,rigid)
print("Leaves in 2000 test forests",sum(example() for _ in range(2000)))
