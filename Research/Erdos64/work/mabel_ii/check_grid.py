"""Check each learned clause by reverse unit propagation, no SAT library."""
from collections import defaultdict
from gzip import open as gzopen
from grid_formulas import CASES,Grid


class Verifier:
    def __init__(self,base):
        self.watch=defaultdict(list)
        self.units=[]
        for clause in base:
            self.add(clause)

    def add(self,row):
        c=list(dict.fromkeys(row))
        if len(c)==1:
            self.units.append(c[0])
        else:
            assert len(c)>1
            self.watch[c[0]].append(c)
            self.watch[c[1]].append(c)

    def conflict(self,clause):
        stack=self.units+[-x for x in clause]
        true=set()
        while stack:
            x=stack.pop()
            if x in true:
                continue
            if -x in true:
                return True
            true.add(x)
            w=self.watch[-x]
            i=0
            while i<len(w):
                a=w[i]
                if a[0]!=-x:
                    a[0],a[1]=a[1],a[0]
                assert a[0]==-x
                other=a[1]
                if other in true:
                    i+=1
                    continue
                for j in range(2,len(a)):
                    if -a[j] not in true:
                        a[0],a[j]=a[j],a[0]
                        self.watch[a[0]].append(a)
                        w[i]=w[-1]
                        w.pop()
                        break
                else:
                    if -other in true:
                        return True
                    stack.append(other)
                    i+=1
        return False


def controls():
    v=Verifier([[1,2],[1,-2]])
    assert v.conflict([1])
    assert not v.conflict([2]) and not v.conflict([])
    v.add([1])
    assert not v.conflict([])
    v.add([-1])
    assert v.conflict([])
    # The same unit probes with a forced third site and an inert clause.
    v=Verifier([[1,2,3],[1,-2,3],[-3],[3,4,5]])
    assert not v.conflict([])
    assert v.conflict([1])
    assert not v.conflict([4])
    for k,w,r in CASES:
        odd=3 if not r or k<=3 else 5
        m=(1<<k)*odd//2
        assert w<=m//2-1
        # All offsets. Identify reflected positions and translate by m
        # if needed so that the same consecutive positive list survives.
        for i in range(m):
            stop=(i+m-2)
            assert ((i<=1 and stop>=w) or
                    (i<=m-w and stop>=m-1) or
                    (i<=m+1 and stop>=m+w))
    print("negative controls and station windows passed")


if __name__=="__main__":
    controls()
    with gzopen("grid_proofs.drup.gz","rt",encoding="ascii") as fp:
        for case in CASES:
            g=Grid(*case)
            v=Verifier(g.cnf)
            count=0
            while True:
                row=list(map(int,next(fp).split()))
                assert row[-1]==0
                c=row[:-1]
                assert all(0<abs(x)<=len(g.ids) for x in c)
                assert v.conflict(c),(case,count,c)
                count+=1
                if not c:
                    break
                v.add(c)
            print("two-part",g.M,"period",g.mod,"stations",g.w,"variables",len(g.ids),
                  "clauses",len(g.cnf),"verified RUP steps",count)
        assert fp.read()==""
