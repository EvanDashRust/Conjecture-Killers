"""Construct all admissible full P4/P4 three-link blocks on 6 input/output ports."""
from itertools import combinations, permutations, product
from pathlib import Path

def patterns(k,l):
    for bonds in combinations(product(range(k+1),range(l+1)),3):
        if any(sum(i==v for i,j in bonds)>1+int(v in (0,k)) for v in range(k+1)):
            continue
        if any(sum(j==v for i,j in bonds)>1+int(v in (0,l)) for v in range(l+1)):
            continue
        if any(abs(i-a)+abs(j-b) in (1,3,7) for (i,j),(a,b) in combinations(bonds,2)):
            continue
        yield bonds

def block(bonds):
    edges=[(i,i+1) for i in range(6)]+[(7+i,8+i) for i in range(6)]
    edges.extend((2*i,7+2*j) for i,j in bonds)
    exits=[[],[]]
    for i in range(4):
        left=1+int(i in (0,3))-sum(a==i for a,b in bonds)
        right=1+int(i in (0,3))-sum(b==i for a,b in bonds)
        exits[0].extend([2*i]*left)
        exits[1].extend([7+2*i]*right)
    assert all(len(c)==3 for c in exits)
    # Inputs are subdivision sites on these two paths. Exits are ordinary sites on the same
    # path with the opposite color to its input. Hence an exit links to a corresponding-side
    # input of the next block. Boundary partners are independently permuted.
    return edges,exits

def write_catalog(path):
    pats=list(patterns(3,3))
    rows=[]
    for bonds in pats:
        es,ends=block(bonds)
        rows.append(" ".join(str(i) for edge in es for i in edge)+" "+" ".join(str(x) for p in ends for x in p))
    path.write_text(str(len(rows))+"\n"+"\n".join(rows)+"\n")
if __name__=="__main__":
    write_catalog(Path(__file__).parent/"full_bundle_catalog.txt")
