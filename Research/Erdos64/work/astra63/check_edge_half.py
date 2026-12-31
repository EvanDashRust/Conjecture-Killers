"""Finite checks for edge_half.md, binary coefficients, no packages."""
from collections import Counter
from itertools import product

E = [(0, 1), (0, 2), (1, 2)]
for a, p in ((1, 3), (2, 8)):
    q,h,k,r=p+1,p+2,p+3,p+4
    E.extend(((0,p),(0,q),(p,q),(p,h),(h,r),(q,k),(k,r),(r,a)))
edges = {tuple(sorted(e)): i for i,e in enumerate(E)}
N = 13

def rank(excluded):
    ids=list(range(N))
    r=0
    for i,(u,v) in enumerate(E):
        if i in excluded:
            continue
        if ids[u]==ids[v]:
            r+=1
        else:
            ids=[ids[v] if a==ids[u] else a for a in ids]
    return r

def check_graph():
    paths=[set() for _ in range(N)]
    for a,b in E:
        paths[a].add(b)
        paths[b].add(a)
    assert sorted(map(len,paths))==4*[2]+8*[3]+[6]
    assert rank([])==7
    cases=Counter()
    def rec(seq):
        for v in paths[seq[-1]]:
            if v==seq[0] and len(seq)>=3 and seq[1]<seq[-1]:
                c=[edges[tuple(sorted(p))] for p in zip(seq,seq[1:]+[v])]
                j=len(c)
                loss=7-rank(c)
                assert (j,loss) in [(3,3),(5,3),(6,3),(6,4),(5,4),(6,5),(7,5),
                                    (9,7),(10,7),(11,7)]
                if j>=5 and 2 in c:
                    assert loss==(7 if j>=9 else 5)
                if j>=5 and 2 not in c:
                    if 0 in c or 1 in c:
                        assert loss==4
                    else:
                        assert loss==3
                wt=len(set(c)&{2,5,10,13,18})
                if not wt:
                    assert j==6 and loss==3
                else:
                    assert 1<=wt<=j//2
                cases[j,loss]+=1
            if v>seq[0] and v not in seq:
                rec(seq+[v])
    for a in range(N):
        rec([a])
    assert sum(cases.values())==39
    E.append((5,10))  # Subdivision does not change rank on old sets.
    assert rank([])==8
    for perimeter in [{3,4,6,7,8,9}, {11,12,14,15,16,17}]:
        assert 8-rank(perimeter)==4
    E.pop()
    print("length, loss, count",sorted((a,b,k) for (a,b),k in cases.items()))

def check_local():
    J=[(1,0),(2,0),(3,0),(0,1)]
    def add(x,y):
        return ((x[0]+y[0])%4,(x[1]+y[1])%2)
    res=[]
    for a,b,c in product(range(2),repeat=3):
        I=((2*a-1)%4,b)
        for x,y,z,w in product(J,repeat=4):
            if not all(add(i,I) in J[:2] for i in (x,y)):continue
            if not all(add(i,I) in J for i in (z,w)):continue
            if not (z[0]-y[0])%2 or not (w[0]-x[0])%2:continue
            if (z[1]+w[1]-x[1]-y[1])%2:continue
            d=(z[0]+w[0]-x[0]-y[0])%4
            u=add(add(x,y),(2*a-2-2*c,0))
            if u not in J or (u[0]-1+d)%4 not in (1,2):continue
            res.append((a,b,c,x,y,z,w,u))
            assert a==b==0 and {x,y}=={(2,0),(3,0)}
    assert len(res)==2
    print("local survivors",len(res))

def mul(p,q):
    r=0
    for i in range(5):
        if q>>i&1:r^=p<<i
    return r&31

def check_end():
    t=3
    x=mul(t,t)
    y=mul(t,x)
    for eps in (0,1):
        denom=t^(eps<<4)
        inv=next(i for i in range(32) if mul(i,denom)==1)
        values=[mul(mul(a,a),inv).bit_count()%2 for a in [x,y]]
        assert values==[eps,1-eps]
        print("central bit",eps,"evaluations",values)

if __name__=="__main__":
    check_graph()
    check_local()
    check_end()
