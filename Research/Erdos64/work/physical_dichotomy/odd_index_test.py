"""Four-step suppression on a concrete nonnilpotent regular dumbbell cover."""
from itertools import product
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def main():
    elements=list(product(range(7),range(3)))
    def multiply(a,b):
        return ((a[0]+pow(2,a[1],7)*b[0])%7,(a[1]+b[1])%3)
    A=[elements.index(multiply(g,(1,0))) for g in elements]
    B=[elements.index(multiply(g,(0,1))) for g in elements]
    assert all(A[B[i]]!=B[A[i]] for i in range(21))
    neighbors=[set() for _ in range(42)]
    for i in range(21):
        for u,v in ((i,A[i]),(i+21,B[i]+21),(i,i+21)):
            neighbors[u].add(v);neighbors[v].add(u)
    assert all(len(row)==3 for row in neighbors)
    def cycles(k):
        witnesses=[]
        def visit(s,P,seen):
            if len(P)==k:
                if s in neighbors[P[-1]] and P[1]<P[-1]:witnesses.append(P)
                return
            for j in sorted(neighbors[P[-1]]):
                if j>s and j not in seen:visit(s,P+[j],seen|{j})
        for v in range(42):
            visit(v,[v],{v})
        return witnesses
    counts={}
    for k in (4,8,16):
        ws=cycles(k)
        counts[k]=len(ws)
        if k<16:assert not ws
    assert ws
    witness=ws[0]
    assert len(set(witness))==16 and all(j in neighbors[i] for i,j in zip(witness,witness[1:]+witness[:1]))
    new=dict(group="C7 semidirect C3, action r -> r^2",elements=elements,
             side_permutations=[A,B],matching=[[i,21+i] for i in range(21)],
             kernel_dyadic_counts=counts,kernel_C16=witness,
             physical_shortest_dyadic=64)
    (ROOT/"odd_index_test.json").write_text(json.dumps(new,indent=1)+"\n")
    print("kernel dyadics",counts,"shortest after four-subdivision",64)


if __name__=="__main__":
    main()
