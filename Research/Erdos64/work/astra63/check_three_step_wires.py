"""Local arithmetic and physical turn orders of three_step_wires.md."""
from itertools import product
from random import Random

def test():
    rng=Random(643)
    total=0
    for _ in range(4000):
        X=[rng.randrange(6)]
        Y=[rng.randrange(6)]
        for i in range(1,16):
            X.append(X[-1]+6*rng.randint(1,32))
            Y.append(Y[-1]+6*rng.randint(1,32))
        Z=[x+y for x,y in zip(X,Y)]
        l,i,a,b,j,r=sorted(rng.sample(range(16),6))
        def rail(t,s,v):
            step=1 if v>=s else -1
            return [(t,k) for k in range(s,v+step,step)]
        residues=set()
        for left,right in product(range(2),repeat=2):
            seq=[('U',i)]
            if not left:
                seq+=rail(0,i,l)+rail(1,l,a)
            else:
                seq+=[('V',i)]+rail(1,i,l)+rail(0,l,a)+[(1,a)]
            A=(-Z[l]+4+X[i]+Y[a],-Z[l]+8+Y[i]+X[a])[left]
            seq+=rail(1,a,b)[1:]
            if not right:
                seq+=rail(1,b,r)[1:]+rail(0,r,j)
            else:
                seq+=rail(0,b,r)+rail(1,r,j)+[('V',j)]
            seq+=[('U',j)]
            assert len(set(seq))==len(seq)
            L=0
            for (t,h),(v,k) in zip(seq,seq[1:]):
                if t==v:
                    L+=abs((X,Y)[t][h]-(X,Y)[t][k])
                else:
                    assert h==k
                    if isinstance(t,int) and isinstance(v,int):
                        assert h in (l,r,a,b)
                        L+=3
                    else:L+=1
            C=(Z[r]+4-X[j]-Y[b],Z[r]+8-X[b]-Y[j])[right]
            assert L==A+C+Y[b]-Y[a]
            residues.add(L%6)
            total+=1
        assert residues=={0,2,4}
    print("ordered two-rail traces",total)
    cases=0
    for c in range(6):
        assert { (2*(c+1)+4*k)%6 for k in range(3)}=={0,2,4}
        assert any((c+j)%3 for j in (1,2))
        cases+=1
    print("wire residue classes",cases)
    for a,b in product(range(0,30,2),range(1,30,2)):
        assert {(v+j)%6 for v in (a,b) for j in (0,2,4)}==set(range(6))
    print("two parity runs",225)

if __name__=="__main__":
    assert __debug__
    test()
