"""Verify a physical edge stream and compare with a separate price recurrence."""
from pathlib import Path
from tempfile import TemporaryDirectory
from phase_tree import emit
from phase_verify import verify


def put(M,t):
    return {a+t for a in M}


def safe(A,B):
    d=4
    while d<=max(A)+max(B):
        assert all(d-a not in B for a in A)
        d*=2


def run(t):
    return set(range(t-2,t+3))


def formula(b,h):
    Q=64*h
    R=Q//4
    A={a for y in range(0,Q,b)
       for a in range(y+3*b//8,y+3*b//8+b//32+1)}
    safe(A,run(Q))
    B=A|run(Q)
    prev=forks=0
    for i in range(1,h+1):
        if i%8 or i%b>b//64:
            continue
        assert i-prev>=8
        safe(put(A,-6),run(R-2))
        D=put(A,-4)|run(R)
        safe(D,put(B,2*(i-prev)-4))
        D|=put(B,2*(i-prev)-4)
        C=[]
        for p in [Q//2,Q]:
            safe(run(p-2),put(D,2))
            C.append(run(p)|put(D,4))
        safe(*C)
        assert len(C[0]^C[1])==10
        assert all({p,p+1,p+2}<=C[j] for j,p in enumerate([Q//2,Q]))
        B=C[0]|C[1]
        assert max(B)==Q+2+2*i
        prev=i
        forks+=1
    return B,forks


def physical(b,h):
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/"edges"
        with p.open("w",encoding="ascii",newline="\n") as f:
            for x,y in emit(b,h):
                f.write(f"{x} {y}\n")
        with p.open(encoding="ascii") as f:
            code,stats,A=verify(tuple(map(int,l.split())) for l in f)
        B,d=formula(b,h)
        assert A==B and stats[3]<=2 and stats[6]==5
        print("literal",b,h,"fork levels",d,code,stats)


if __name__=="__main__":
    try:
        verify(emit(128,128,negative_control=True))
    except AssertionError as err:
        assert err.args[0][:2]==("dyadic cycle",64)
        print("negative control",err)
    else:
        raise AssertionError("bad phase survived")
    print("order, edges, degree counts, longest low chain, series, parallel, girth, circumference, count, min, max")
    for h in [128,256]:
        physical(128,h)
    for b,h in [(256,1024),(512,2048),(1024,4096)]:
        B,d=formula(b,h)
        print("menu only",b,h,d,len(B),min(B),max(B))
