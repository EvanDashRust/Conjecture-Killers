"""Small checks of local linkage and signature geometry for repeated_vines.md."""
from itertools import product, combinations
from collections import Counter


def covers(n):
    def extend(J):
        if J and J[-1][1]==n:
            yield J
            return
        a,b = J[-1] if J else (-1,1)
        for c in range(max(a+1,J[-2][1] if len(J)>=2 else 0),b):
            for d in range(b+1,n+1):
                yield from extend(J+[(c,d)])
    return extend([])


def tests(n,J,report):
    k=len(J)
    markers=set(sum(([a,b] for a,b in J),[]))
    U=[-i-1 for i in range(k)]
    T=[]
    for parity in range(2):
        path=[0]
        for i in range(parity,k,2):
            a,b=J[i]
            path+=list(range(path[-1]+1,a+1))+[U[i],b]
        path+=list(range(path[-1]+1,n+1))
        T.append(path)
    assert set(T[0])&set(T[1])=={0,n}
    report["covers"]+=1
    if any(a==b for (_,a),(b,_) in zip(J,J[2:])):
        report["touching ears"]+=1

    def attach(x):
        for p in (0,1):
            if x in T[p]:return p,x,[x]
        for i in range(k-1):
            a,b=J[i+1][0],J[i][1]
            if a<x<b:
                return (i+1)%2,a,list(range(a,x+1))
        raise AssertionError(x)

    for x in range(1,n):
        if x in markers:continue
        px,xx,stub=attach(x)
        rail=T[px]
        left=rail[:rail.index(xx)]+stub
        # Each bypass is realized by a two-edge path.
        S=sum(b-a-2 for i,(a,b) in enumerate(J) if i%2==px and b<=x)
        assert len(left)-1+S==x
        assert len(set(left))==len(left)
        report["signed corrections"]+=1
        def disjoint(A,B,variant):
            assert len(set(A))==len(A) and len(set(B))==len(B)
            assert not set(A)&set(B)
            report[variant]+=1

        def join(pz,z0,last,variant):
            other=T[pz]
            j=other.index(z0)
            if pz==px:
                assert j<rail.index(xx)
                arc=last[::-1][:-1]+rail[j:rail.index(xx)]+stub
                disjoint(arc,T[1-px],variant+" same")
            else:
                right=last[::-1][:-1]+other[j:]
                disjoint(left,right,variant+" crossed")

        for z in range(1,x):
            pz,z0,st=attach(z)
            if z0==xx:
                # One common overlap or guard at its left endpoint.
                i=next(i for i,(a,b) in enumerate(J) if a<z<x<b)
                a,b=J[i]
                detour=list(range(z,x+1))
                through=list(range(a+1))+[U[i]]+list(range(b,n+1))
                disjoint(detour,through,"one-bypass")
            else:
                join(pz,z0,st,"ordinary guard")
        for i,(_,b) in enumerate(J):
            if b<x:
                join(i%2,U[i],[U[i]],"guard in ear")


def disjoint_ranks():
    count=0
    for n in range(3,8):
        for steps in product((0,1),repeat=n-1):
            y=[0]
            for s in steps:y.append(y[-1]+s)
            L=[]
            for a,b in product(range(-1,n),range(1,max(y)+2)):
                I=[i for i in range(n) if i>a and y[i]<b]
                if I:L.append((min(I),max(I),a,b))
            for i,j,a,b in L:
                for k,l,c,d in L:
                    if j<k:
                        assert j<=c and b<=y[k] and y[j]<y[k]
                        count+=1
    return count


if __name__=="__main__":
    report=Counter()
    for n in range(2,12):
        for J in covers(n):
            tests(n,J,report)
    print("Vine configurations",dict(report))
    print("Disjoint strict inversion ranks",disjoint_ranks())
