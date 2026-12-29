"""Finite checks for even_scaffolds.md. No SPQR inference is mechanized."""
from itertools import combinations, product
from functools import lru_cache


def caps():
    long = set()
    count = 0
    for n in range(1,8):
        for W in product((1,2,3),repeat=n):
            if sum(W)%2 or W.count(3)>1:
                continue
            c=[2-sum(W[:i])%2 for i in range(1,n)]
            if c.count(2)+W.count(3)>1:
                continue
            if any(c[i]+W[i+1]+c[i+1]==4 for i in range(len(c)-1)):
                continue
            assert n<=2
            count+=1
            if sum(W)>=4:
                long.add((W,tuple(c)))
    assert long=={((2,2),(2,)),((1,3),(1,)),((3,1),(1,))}
    return count,sorted(long)


@lru_cache(None)
def trees(n):
    if n==1:
        return (('',),)
    return tuple(tuple('0'+s for s in x)+tuple('1'+s for s in y)
                 for i in range(1,n)
                 for x,y in product(trees(i),trees(n-i)))


def dist(a,b):
    if a==b:
        return 0
    i=next((i for i in range(min(len(a),len(b))) if a[i]!=b[i]),
           min(len(a),len(b)))
    return 2*(len(a)+len(b)-2*i)


def prefix_checks():
    n=0
    for r in range(2,10):
        for W in trees(r):
            assert sum(1/2**len(a) for a in W)==1
            assert all(not a.startswith(b) for a,b in combinations(W,2))
            assert all(dist(i,k)<dist(i,j)+dist(j,k)
                       for i,j,k in combinations(W,3))
            for cap,dl,dr in ((2,2,2),(1,1,3),(1,3,1)):
                arm=[(dl,dr)[int(a[0])]+2*(len(a)-1) for a in W]
                tests=[a+cap for a in arm]
                assert all(t>=2 and t%2==0 for t in tests)
                assert all(t!=2 or len(W[i])==1 and cap==1 for i,t in enumerate(tests))
                for i,j in combinations(range(r),2):
                    if W[i][0]!=W[j][0]:
                        assert arm[i]+arm[j]==dist(W[i],W[j])
                if cap==2:
                    assert tests==[2+2*len(a) for a in W]
                else:
                    direct=[W[i] for i,x in enumerate(tests) if x==2*len(W[i])]
                    assert len({a[0] for a in direct})==1
                    assert sum(1/2**(len(a)-1) for a in direct)==1
                n+=1
    return n


if __name__=="__main__":
    print("Valid reduced-edge options and long forms",caps())
    print("Central-cap placements on all binary trees of 2..9 leaves",prefix_checks())
